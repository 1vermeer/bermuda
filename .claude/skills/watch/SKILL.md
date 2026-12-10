---
name: watch
description: Watch a YouTube video: fetch its timestamped transcript and storyboard frames, then answer about it (summary, outline, hooks, tutorial steps, clip ideas, critique). Use for /watch <url> or when the user shares a YouTube link and asks about the video's content.
---

# Watch a YouTube video

1. `pip install -q yt-dlp` if `yt-dlp` is missing (ffmpeg is not needed).
2. Run `python3 -I .claude/skills/watch/watch.py <url> <scratch-dir>/watch`. It writes:
   - `info.txt`: title and duration
   - `transcript.txt`: `[mm:ss] text` lines from YouTube's captions
   - `sheet_NNN.jpg`: storyboard sheets, each a grid of small frames in reading order (left to right, top to bottom), evenly spaced over the video
3. Read the transcript. Then Read the sheets with the Read tool to see what is on screen. To timestamp a frame: interval ≈ duration ÷ total frames across all sheets (count rows × columns on a sheet).
4. Answer what the user asked. With no instructions, give a one-paragraph summary, a timestamped outline, and the key visual moments. Say what you couldn't see: frames are small and sparse, so small on-screen text may be unreadable, and a video with no captions has no transcript.

Limits: full-resolution video comes from googlevideo.com, which this environment's network doesn't allow, so there's no audio transcription and no frame-exact grabs. Only YouTube works here; Instagram and other sites need their hosts allowed.
