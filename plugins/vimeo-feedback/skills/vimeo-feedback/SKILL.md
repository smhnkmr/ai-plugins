---
name: vimeo-feedback
description: Turn a Vimeo screen recording of someone testing or reviewing software into a timestamped list of what they reported, with the narration transcript and a frame for each moment. Use this whenever the user shares a vimeo.com or player.vimeo.com link and wants to know what the tester, client, or reviewer said, build a todo list or bug list from it, analyze the feedback, or compare what is on screen with the app, even if they only say "here is the feedback video" or "look at this recording". Vimeo blocks ordinary fetching, so do not try WebFetch or curl on the link; run this skill's script instead.
---

# Vimeo feedback video

A tester records their screen, talks through what looks wrong, and sends a Vimeo link.
Vimeo refuses scripted access to the page, so the link cannot be fetched or watched
directly. The bundled script gets around that and leaves you with a transcript and one
frame per second, which is everything needed to write up the feedback as a worklist.

## 1. Pull the video

```
python <skill-dir>/scripts/fetch_vimeo.py "<vimeo link>" --out <scratch dir>
```

Use the session scratchpad (or a temp dir) for `--out`, never the project tree: the
download is untrusted content and the venv it builds is 100 MB+. Pass the share link
exactly as given. Unlisted videos carry a hash (`vimeo.com/<id>/<hash>` or `?h=<hash>`)
that the script needs; a link without it answers 401 and the script exits 2 with a
message to ask for the full share link. Do not ask the user for Vimeo credentials and
do not try to log in.

The script prints progress and ends with a JSON block naming what it produced under
`<out>/<video-id>/`:

| File | What it is |
| --- | --- |
| `transcript.md` | `[mm:ss] text`, one line per caption cue, repeats collapsed |
| `frames/fNNNN.png` | frame NNNN is about second NNNN-1 of the video (1 fps) |
| `info.json` | title, author, duration, paths |
| `video.mp4` | the recording, kept for re-extraction at a different fps |

First run on a machine takes a minute or two to build the venv; later runs reuse it.

How it works, in case something breaks: it probes Vimeo's public oEmbed endpoint for
the title and reachability, then runs yt-dlp against `player.vimeo.com/video/<id>` with
a vimeo.com referer and `--impersonate chrome` (the player returns 401 to yt-dlp's
default client), and requests the caption track `en-x-autogen` by name because the
generic auto-subs flag misses it. ffmpeg comes from the `imageio-ffmpeg` wheel.

## 2. Read it

Read `transcript.md` in full first. Testers narrate in order, so the transcript is the
backbone of the list. Then read frames at the moments that matter: each sentence that
reports a problem, plus the frame a few seconds later when they usually point at it.
Frame for `[mm:ss]` is `f` + zero-padded `(mm*60+ss+1)`. Read several frames in one
call. Skip frames where the narration is "that works fine" unless you need to confirm
what screen they are on.

If there are no captions (the script says so), read every third frame and reconstruct
the walkthrough from what is on screen; say in the writeup that the narration was
unavailable.

Watch for what the tester compares against. They often switch to the current or
previous version of the app to show "it should look like this"; those frames are the
reference, not the complaint. The window title, URL bar, or a different hostname in
the frame tells you which app you are looking at.

## 3. Write the list

Give the user a todo list before any investigation, so they can reorder or cut items.
One entry per distinct complaint, in video order:

```
N. **Short title** [mm:ss] — screen or dialog name.
   What the tester said (their words, briefly). What the frame shows.
   Suspected cause, if the codebase makes it obvious; otherwise "needs a look".
```

Also list, separately and briefly:

- things the tester said work fine (so nobody re-tests them),
- anything visible in the frames that the tester did not mention,
- the recording date and the version or hostname on screen, if visible. A video
  recorded before the latest deploy may show problems that are already fixed; say so.

Keep the tester's wording close. "The dollar sign shows up here instead of over here"
with a frame reference is more useful to a developer than a paraphrase, and it lets the
user send the item straight back to the tester for clarification.

When the project has a reference version to compare against (a production site, the
previous release, a second checkout), say for each item whether the behaviour differs
from it or matches it. A difference is a bug; a match is a question for the product
owner. Do not fix anything in this step; the list is the deliverable.
