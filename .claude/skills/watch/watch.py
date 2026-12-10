#!/usr/bin/env python3
"""Fetch a YouTube video's transcript and storyboard frames: watch.py URL OUTDIR"""
import email, re, subprocess, sys
from pathlib import Path

url, out = sys.argv[1], Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
yt = ["yt-dlp", "-q", "--no-warnings", "-P", str(out)]

# Transcript: auto captions, collapsed to "[mm:ss] text" lines without the rolling duplicates.
subprocess.run(yt + ["--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", "en",
                     "--sub-format", "vtt", "--print-to-file", "%(title)s | %(duration_string)s", "info.txt",
                     "-o", "subs", url], check=True)
lines, seen = [], set()
for vtt in sorted(out.glob("subs*.vtt"))[:1]:
    for block in vtt.read_text().split("\n\n"):
        m = re.match(r"(\d+):(\d+):(\d+)", block)
        if not m:
            continue
        for raw in block.splitlines()[1:]:
            text = re.sub(r"<[^>]+>", "", raw).strip()
            if text and text not in seen:
                seen.add(text)
                h, mi, s = map(int, m.groups())
                lines.append(f"[{h*60+mi:02d}:{s:02d}] {text}")
(out / "transcript.txt").write_text("\n".join(lines) + "\n")

# Frames: storyboard sheets (grids of small thumbnails) come from i.ytimg.com; full video needs googlevideo.com.
subprocess.run(yt + ["-f", "sb0/sb1/sb2", "-o", "storyboard.%(ext)s", url], check=False)
for mh in out.glob("storyboard*.mhtml"):
    msg = email.message_from_bytes(mh.read_bytes())
    for i, part in enumerate(p for p in msg.walk() if p.get_content_type().startswith("image/")):
        (out / f"sheet_{i:03d}.jpg").write_bytes(part.get_payload(decode=True))
print((out / "info.txt").read_text().strip(), f"| {len(lines)} transcript lines | {len(list(out.glob('sheet_*.jpg')))} sheets")
