"""The background music's rule (content/music/): every audio file belongs to a track of
tracks.json, every track has both files (Opus/WebM and AAC/M4A), a licence that is CC0 or CC BY
(3.0, 4.0; no NC, ND or SA), a source page and its credits; tracks.json names each file's hash
(v, for the cache), and CREDITS.md is written from tracks.json. No symbolic links.

    python3 scripts/check_music.py           # check (CI)
    python3 scripts/check_music.py --write   # rewrite CREDITS.md from tracks.json

Works on a checkout without the Git LFS objects (CI's): only names and the list are checked.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MUSIC = ROOT / "content" / "music"
LICENCES = {
    "CC0 1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
}
FORMATS = (".webm", ".m4a")
ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,99}$")
OWN = {"tracks.json", "CREDITS.md"}
# The one change made to every track, as the app's credits name it.
CHANGES = "transcoded and loudness-normalised"
URL = re.compile(r"^https://[a-z0-9.-]+\.[a-z]{2,}(/\S*)?$", re.I)


def version(path):
    """The first 12 hex digits of a file's SHA-256: from its Git LFS pointer without the object."""
    data = path.read_bytes()
    if data.startswith(b"version https://git-lfs"):
        m = re.search(rb"oid sha256:([0-9a-f]{64})", data)
        return m.group(1).decode()[:12] if m else None
    return hashlib.sha256(data).hexdigest()[:12]


def problems_of(tracks, names, versions=None):
    """What breaks the rule, for the parsed tracks.json and the file names of the folder (and,
    if given, the files' versions by name)."""
    out = []
    if not isinstance(tracks, dict) or not isinstance(tracks.get("tracks"), list) or not tracks["tracks"]:
        return ["tracks.json: no list of tracks"]
    ids = set()
    for i, t in enumerate(tracks["tracks"]):
        where = f"tracks.json, track {i + 1}"
        if not isinstance(t, dict) or not ID.match(str(t.get("id", ""))):
            out.append(f"{where}: no valid id")
            continue
        where = f"tracks.json, {t['id']}"
        if t["id"] in ids:
            out.append(f"{where}: id twice")
        ids.add(t["id"])
        for key in ("title", "artist", "source", "url", "license", "licenseUrl", "changes"):
            if not isinstance(t.get(key), str) or not t[key].strip():
                out.append(f"{where}: {key} missing")
        if not URL.match(str(t.get("url", ""))):
            out.append(f"{where}: the source url must be an https link to the track's own page")
        if "artistUrl" in t and not URL.match(str(t["artistUrl"])):
            out.append(f"{where}: artistUrl must be an https link")
        if t.get("changes") != CHANGES:
            out.append(f"{where}: changes must be {CHANGES!r} (what the credits say)")
        if not isinstance(t.get("basedOn", []), list) or not all(isinstance(b, dict) for b in t.get("basedOn") or []):
            out.append(f"{where}: basedOn must be a list of works")
            t = {**t, "basedOn": []}
        if not isinstance(t.get("duration"), (int, float)) or t["duration"] <= 0:
            out.append(f"{where}: duration missing")
        for item in [t] + list(t.get("basedOn") or []):
            licence = item.get("license") if isinstance(item, dict) else None
            if licence not in LICENCES:
                out.append(f"{where}: licence {licence!r} is not CC0 or CC BY (allowed: {', '.join(LICENCES)})")
            elif item.get("licenseUrl") != LICENCES[licence]:
                out.append(f"{where}: licenseUrl must be {LICENCES[licence]}")
        for item in t.get("basedOn") or []:
            if not all(isinstance(item.get(k), str) and item[k] for k in ("title", "artist", "url")) or not URL.match(item.get("url", "")):
                out.append(f"{where}: basedOn needs title, artist and an https url")
        for ext in FORMATS:
            if t["id"] + ext not in names:
                out.append(f"{where}: {t['id']}{ext} missing")
            elif versions is not None and (t.get("v") or {}).get(ext[1:]) != versions.get(t["id"] + ext):
                out.append(f"{where}: v.{ext[1:]} must be {versions.get(t['id'] + ext)} (the file's hash; --write sets it)")
    for name in sorted(names - OWN):
        stem, ext = name.rsplit(".", 1) if "." in name else (name, "")
        if "." + ext not in FORMATS or stem not in ids:
            out.append(f"{name}: not a track of tracks.json")
    return out


def credits(tracks):
    """CREDITS.md for the parsed tracks.json."""
    items = tracks["tracks"]
    total = sum(t["duration"] for t in items)
    lines = [
        "# Music credits",
        "",
        "<!-- markdownlint-disable MD013 -->",
        "",
        "The optional background music of Lernwerk (`server/music.mjs`, the music control in the app):",
        f"{len(items)} tracks, {int(total // 3600)} h {round(total % 3600 / 60):02d} min. Every track is under CC0 or a Creative Commons",
        "Attribution licence, as its own source page states; a copy of each page was kept when the track",
        "was added. Changes made for Lernwerk: transcoded (Opus in WebM, AAC in MP4), silence at the",
        "start and end trimmed, and loudness-normalised (EBU R128, -18 LUFS). This file is written from",
        "`tracks.json` by `scripts/check_music.py --write`.",
        "",
    ]
    for t in items:
        line = f"- **{t['title']}** by {t['artist']}, [{t['source']}]({t['url']}), [{t['license']}]({t['licenseUrl']})"
        for b in t.get("basedOn") or []:
            line += f"; uses [{b['title']}]({b['url']}) by {b['artist']}, [{b['license']}]({b['licenseUrl']})"
        lines.append(line)
    return "\n".join(lines) + "\n"


def main(argv):
    tracks = json.loads((MUSIC / "tracks.json").read_text(encoding="utf-8"))
    entries = list(MUSIC.iterdir())
    names = {p.name for p in entries if p.is_file() and not p.is_symlink()}
    others = [p.name for p in entries if p.is_symlink() or not p.is_file()]
    versions = {n: version(MUSIC / n) for n in names if n.endswith(FORMATS)}
    if "--write" in argv and isinstance(tracks.get("tracks"), list):
        for t in tracks["tracks"]:
            if isinstance(t, dict) and isinstance(t.get("id"), str):
                t["v"] = {ext[1:]: versions.get(t["id"] + ext) for ext in FORMATS}
        (MUSIC / "tracks.json").write_text(json.dumps(tracks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    found = problems_of(tracks, names, versions) + [f"{n}: only plain files in content/music (no folders or links)" for n in others]
    if not found:
        text = credits(tracks)
        if "--write" in argv:
            (MUSIC / "CREDITS.md").write_text(text, encoding="utf-8")
        elif not (MUSIC / "CREDITS.md").is_file() or (MUSIC / "CREDITS.md").read_text(encoding="utf-8") != text:
            found.append("CREDITS.md is not what tracks.json gives: run python3 scripts/check_music.py --write")
    for p in found:
        print(p, file=sys.stderr)
    if not found:
        print(f"music: {len(tracks['tracks'])} tracks, licences checked")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
