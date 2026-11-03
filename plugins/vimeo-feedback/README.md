# vimeo-feedback

A skill. Give Claude a Vimeo link to a screen recording of someone testing your app and
it comes back with a timestamped list of what they reported, in their words, with a
frame for each item.

Vimeo refuses scripted access to its pages, so pasting the link into a normal session
gets "the web client only works when logged-in". This skill's script goes through the
embed player with a browser-like client, pulls Vimeo's auto-generated captions as the
transcript, and extracts one frame per second with a bundled ffmpeg. Nothing is
installed into the system Python; a virtual environment is created in the output folder.

## Install

```
/plugin install vimeo-feedback --marketplace smhnkmr/ai-plugins
```

Needs Python 3.9+ on the machine. Everything else is fetched on first use.

## Use

Paste the share link and say what you want:

```
https://vimeo.com/1234567890/abcdef1234 here is the tester's feedback, give me a todo list first
```

Claude runs the script, reads the transcript and the frames where the tester reports a
problem, and answers with one entry per complaint: title, timestamp, screen, what was
said, what the frame shows, suspected cause. Things the tester said work fine are listed
separately so nobody re-tests them.

Unlisted videos need the share link with its hash (`vimeo.com/<id>/<hash>`). Private
videos that need a Vimeo login are refused; the skill never asks for credentials.

## Script

`skills/vimeo-feedback/scripts/fetch_vimeo.py <url> [--out DIR] [--fps 1] [--no-frames]`

Writes `transcript.md`, `transcript.json`, `frames/`, `video.mp4` and `info.json` under
`<out>/<video-id>/`. Exit 2 means the video is not reachable without a login; exit 3
means the download failed (stderr has yt-dlp's reason).
