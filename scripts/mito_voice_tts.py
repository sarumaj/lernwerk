"""Speaks Mito's lines with Kyutai's Pocket TTS, for scripts/mito_voice.mjs (which picks the lines,
encodes the WAV files and keeps content/voice/ in step). Needs the pocket-tts package at the version
voices.json names (pip install pocket-tts==4.0.1, best in a virtual environment outside the
repository; a CPU is enough) and is run with that Python:

    python3 -I scripts/mito_voice_tts.py < jobs.json

jobs.json: {"repo": voices.json's model.repo, "version": voices.json's engine.version, "seed":
voices.json's seed, "download": bool, "voices": {lang: voices.json's voice}, "jobs": [{"lang": "de",
"text": ..., "wav": <output path>}]}. Each voice's files (weights, tokenizer, the preset voice's
embedding) come from the Hugging Face cache ($HF_HOME) at their pinned revisions, fetched only with
"download" and checked against the SHA-256 sums named. The model is loaded from its language's
config in the package with the weights and tokenizer replaced by those checked files, so nothing
else is fetched (not the gated repository with voice cloning, which the package tries first). Each
language's model is loaded once; each line starts from the same seed, so the same text gives the
same audio.
"""
import hashlib
import importlib.metadata
import json
import os
import sys
import tempfile
from pathlib import Path

import huggingface_hub
import pocket_tts
import scipy.io.wavfile
import torch
import yaml
from pocket_tts import TTSModel


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch(repo, voice, download):
    """The path of each of a voice's pinned files, by name, checked against its SHA-256."""
    out = {}
    for part, f in voice["files"].items():
        path = huggingface_hub.hf_hub_download(repo, f["file"], revision=f["revision"], local_files_only=not download)
        if sha256(path) != f["sha256"]:
            sys.exit(f"{repo}/{f['file']}@{f['revision']}: SHA-256 is not the one voices.json names")
        out[part] = path
    return out


def load(language, paths):
    """The language's model with its weights and tokenizer from the checked local files."""
    config = yaml.safe_load((Path(pocket_tts.__file__).parent / "config" / f"{language}.yaml").read_text())
    config["weights_path"] = paths["weights"]
    config["weights_path_without_voice_cloning"] = None
    config["flow_lm"]["lookup_table"]["tokenizer_path"] = paths["tokenizer"]
    with tempfile.NamedTemporaryFile("w", suffix=".yaml") as f:
        yaml.safe_dump(config, f)
        f.flush()
        return TTSModel.load_model(config=f.name)


def main():
    spec = json.load(sys.stdin)
    installed = importlib.metadata.version("pocket-tts")
    if installed != spec["version"]:
        sys.exit(f"pocket-tts {installed} installed, voices.json names {spec['version']}")
    torch.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "2")))
    langs = sorted({job["lang"] for job in spec["jobs"]})
    paths = {lang: fetch(spec["repo"], spec["voices"][lang], spec["download"]) for lang in langs}
    done = 0
    for lang in langs:
        model = load(spec["voices"][lang]["language"], paths[lang])
        state = model.get_state_for_audio_prompt(paths[lang]["voice"])
        for job in (j for j in spec["jobs"] if j["lang"] == lang):
            torch.manual_seed(spec["seed"])
            audio = model.generate_audio(state, job["text"])
            pcm = (audio.clamp(-1, 1) * 32767).round().to(torch.int16).numpy()
            scipy.io.wavfile.write(job["wav"], model.sample_rate, pcm)
            done += 1
            print(f"{done}/{len(spec['jobs'])} {lang} {len(pcm) / model.sample_rate:.1f} s {job['text'][:60]}", file=sys.stderr, flush=True)
        del model, state


if __name__ == "__main__":
    main()
