#!/usr/bin/env python3
"""Fetch a YouTube video's transcript and storyboard frames: watch.py URL OUTDIR"""
import email, re, subprocess, sys
from pathlib import Path


def parse_vtt(text):
    """VTT -> "[mm:ss] text" lines, dropping only the rolling repeats of the previous cue."""
    lines, recent = [], []
    for block in text.split("\n\n"):
        m = re.search(r"^(?:(\d+):)?(\d+):(\d+)\.\d+ -->", block, re.M)
        if not m:
            continue
        h, mi, s = (int(g or 0) for g in m.groups())
        for raw in block[m.end():].splitlines()[1:]:
            text = re.sub(r"<[^>]+>", "", raw).strip()
            if text and text not in recent:
                lines.append(f"[{h*60+mi:02d}:{s:02d}] {text}")
                recent = (recent + [text])[-2:]
    return lines


def main(url, out):
    out.mkdir(parents=True, exist_ok=True)
    for old in [*out.glob("subs*.vtt"), *out.glob("storyboard*"), *out.glob("sheet_*.jpg"), out / "info.txt"]:
        old.unlink(missing_ok=True)  # a reused folder must not mix in the last video
    yt = ["yt-dlp", "-q", "--no-warnings", "-P", str(out)]

    # Transcript: auto captions, collapsed to "[mm:ss] text" lines without the rolling duplicates.
    subprocess.run(yt + ["--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", "en",
                         "--sub-format", "vtt", "--print-to-file", "%(title)s | %(duration_string)s", "info.txt",
                         "-o", "subs", url], check=True)
    lines = [l for vtt in sorted(out.glob("subs*.vtt"))[:1] for l in parse_vtt(vtt.read_text())]
    (out / "transcript.txt").write_text("\n".join(lines) + "\n")

    # Frames: storyboard sheets (grids of small thumbnails) come from i.ytimg.com; full video needs googlevideo.com.
    subprocess.run(yt + ["-f", "sb0/sb1/sb2", "-o", "storyboard.%(ext)s", url], check=False)
    for mh in out.glob("storyboard*.mhtml"):
        msg = email.message_from_bytes(mh.read_bytes())
        for i, part in enumerate(p for p in msg.walk() if p.get_content_type().startswith("image/")):
            (out / f"sheet_{i:03d}.jpg").write_bytes(part.get_payload(decode=True))
    print((out / "info.txt").read_text().strip(), f"| {len(lines)} transcript lines | {len(list(out.glob('sheet_*.jpg')))} sheets")


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]))
