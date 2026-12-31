"""Speaks Mito's lines with Piper, for scripts/mito_voice.mjs (which picks the lines, encodes the
WAV files and keeps content/voice/ in step). Needs the piper-tts package (pip install piper-tts,
best in a virtual environment outside the repository) and is run with that Python:

    python3 scripts/mito_voice_tts.py < jobs.json

jobs.json: a list of {"model": <.onnx>, "config": <.onnx.json>, "synthesis": {...}, "text": ...,
"wav": <output path>}. Each model is loaded once. synthesis may set length_scale, noise_scale,
noise_w_scale, speaker_id and volume (Piper's SynthesisConfig).
"""
import json
import sys
import wave

from piper_tts import PiperVoice, SynthesisConfig


def main():
    jobs = json.load(sys.stdin)
    voices = {}
    for n, job in enumerate(jobs, 1):
        key = (job["model"], job["config"])
        if key not in voices:
            voices[key] = PiperVoice.load(job["model"], config_path=job["config"])
        config = SynthesisConfig(**job.get("synthesis", {}))
        with wave.open(job["wav"], "wb") as out:
            voices[key].synthesize_wav(job["text"], out, syn_config=config)
        print(f"{n}/{len(jobs)} {job['text'][:60]}", file=sys.stderr)


if __name__ == "__main__":
    main()
