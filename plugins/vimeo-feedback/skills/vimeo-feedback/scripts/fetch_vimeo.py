#!/usr/bin/env python3
"""Pull a Vimeo screen recording for review: captions, transcript, frames.

Stdlib only at the top level. Everything that needs a package (yt-dlp, curl_cffi,
imageio-ffmpeg) runs inside a virtual environment created under the output root, so
nothing is installed into the system Python.

Usage:
    python fetch_vimeo.py <vimeo-url> [--out DIR] [--fps 1] [--no-frames] [--max-height 720]

Outputs, under <out>/<video-id>/:
    info.json        title, author, duration, source url, what was produced
    captions .vtt    Vimeo's auto-generated captions (raw)
    transcript.md    one line per caption cue: [mm:ss] text, duplicates collapsed
    transcript.json  the same cues as data
    video.mp4        the recording (720p or lower)
    frames/fNNNN.png one frame per second (fNNNN is about second NNNN-1)

Exit codes: 0 ok, 2 video not reachable without a Vimeo login, 3 download failed.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36")


def parse_url(url):
    """Return (video_id, hash_or_None) for the Vimeo link shapes people paste."""
    u = urllib.parse.urlparse(url)
    q = urllib.parse.parse_qs(u.query)
    parts = [p for p in u.path.split("/") if p]
    vid = h = None
    if "player.vimeo.com" in u.netloc:
        # player.vimeo.com/video/<id>?h=<hash>
        if len(parts) >= 2 and parts[0] == "video" and parts[1].isdigit():
            vid = parts[1]
    else:
        # vimeo.com/<id>, vimeo.com/<id>/<hash>, vimeo.com/channels/x/<id>, vimeo.com/<user>/review/<id>/<hash>
        for i, p in enumerate(parts):
            if p.isdigit() and len(p) >= 6:
                vid = p
                if i + 1 < len(parts) and re.fullmatch(r"[0-9a-f]{6,}", parts[i + 1]):
                    h = parts[i + 1]
                break
    if "h" in q:
        h = q["h"][0]
    if not vid:
        sys.exit(f"could not find a Vimeo video id in: {url}")
    return vid, h


def oembed(vid, h):
    """Ask Vimeo's public oEmbed endpoint about the video. Tells us title/duration and
    whether it is reachable at all before we spend time downloading."""
    target = f"https://vimeo.com/{vid}" + (f"/{h}" if h else "")
    api = "https://vimeo.com/api/oembed.json?" + urllib.parse.urlencode({"url": target})
    req = urllib.request.Request(api, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r), None
    except urllib.error.HTTPError as e:
        return None, f"oEmbed HTTP {e.code}"
    except Exception as e:  # network
        return None, f"oEmbed failed: {e}"


def venv_python(root):
    """Create (once) a venv under root/.venv with the three packages we need."""
    venv = os.path.join(root, ".venv")
    if os.name == "nt":
        py = os.path.join(venv, "Scripts", "python.exe")
    else:
        py = os.path.join(venv, "bin", "python")
    if not os.path.exists(py):
        print(f"[setup] creating venv at {venv}", flush=True)
        subprocess.run([sys.executable, "-m", "venv", venv], check=True)
    marker = os.path.join(venv, ".packages-ok")
    if not os.path.exists(marker):
        print("[setup] installing yt-dlp, curl_cffi, imageio-ffmpeg (one time)", flush=True)
        subprocess.run([py, "-m", "pip", "install", "-q", "--upgrade", "pip"], check=True)
        subprocess.run([py, "-m", "pip", "install", "-q", "yt-dlp", "curl_cffi", "imageio-ffmpeg"], check=True)
        open(marker, "w").close()
    return py


def ffmpeg_path(py):
    """imageio-ffmpeg ships the binary under a versioned name (ffmpeg-win-x86_64-v7.1.exe);
    yt-dlp only looks for `ffmpeg`, so keep a plainly named copy next to the venv's python
    and hand yt-dlp that directory. Without it the video and audio streams stay unmerged."""
    out = subprocess.run([py, "-I", "-c", "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"],
                         capture_output=True, text=True, check=True)
    src = out.stdout.strip()
    dst = os.path.join(os.path.dirname(py), "ffmpeg.exe" if os.name == "nt" else "ffmpeg")
    if not os.path.exists(dst):
        import shutil
        shutil.copy2(src, dst)
    return dst


def run_ytdlp(py, ffmpeg, player_url, outdir, max_height, impersonate=True):
    """Vimeo's web page refuses scripted clients, and the player endpoint answers 401 to
    yt-dlp's default client, so impersonate a browser. The auto-captions are a separate
    track called en-x-autogen that --write-auto-subs does not pick up; ask for that
    language code explicitly."""
    cmd = [py, "-m", "yt_dlp",
           "--referer", "https://vimeo.com/",
           "--ffmpeg-location", os.path.dirname(ffmpeg),
           "-f", f"bv*[height<={max_height}]+ba/b[height<={max_height}]/b",
           "--merge-output-format", "mp4",
           "--write-subs", "--sub-langs", "en-x-autogen,en.*", "--sub-format", "vtt",
           "--no-playlist", "-o", os.path.join(outdir, "video.%(ext)s"),
           player_url]
    if impersonate:
        cmd[3:3] = ["--impersonate", "chrome"]
    print("[yt-dlp]", " ".join(cmd[2:]), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    kept = [l for l in r.stdout.splitlines() if "[download]" not in l or "100%" in l]
    sys.stdout.write("\n".join(kept) + "\n")
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-2000:] + "\n")
    return r.returncode, r.stderr


def parse_vtt(path):
    """Collapse Vimeo's rolling captions into one cue per line of speech."""
    cues, cur_start, buf = [], None, []
    ts = re.compile(r"(\d+):(\d+):(\d+)\.(\d+) --> ")
    with open(path, encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.strip()
            m = ts.match(line)
            if m:
                if cur_start is not None and buf:
                    cues.append((cur_start, " ".join(buf)))
                h, mnt, s = int(m.group(1)), int(m.group(2)), int(m.group(3))
                cur_start, buf = h * 3600 + mnt * 60 + s, []
            elif line and not line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")) and not line.isdigit():
                text = re.sub(r"<[^>]+>", "", line).strip()
                if text and (not buf or buf[-1] != text):
                    buf.append(text)
    if cur_start is not None and buf:
        cues.append((cur_start, " ".join(buf)))
    # Vimeo repeats the previous line in the next cue; drop exact repeats.
    out, last = [], None
    for t, text in cues:
        if text != last:
            out.append({"t": t, "text": text})
            last = text
    return out


def mmss(t):
    return f"{int(t) // 60:02d}:{int(t) % 60:02d}"


def extract_frames(ffmpeg, video, frames_dir, fps):
    os.makedirs(frames_dir, exist_ok=True)
    subprocess.run([ffmpeg, "-loglevel", "error", "-y", "-i", video, "-vf", f"fps={fps}",
                    os.path.join(frames_dir, "f%04d.png")], check=True)
    return len([f for f in os.listdir(frames_dir) if f.endswith(".png")])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--out", default=os.path.join(tempfile.gettempdir(), "vimeo-feedback"),
                    help="output root; the video gets its own subfolder (default: system temp)")
    ap.add_argument("--fps", type=float, default=1.0, help="frames per second to extract (default 1)")
    ap.add_argument("--no-frames", action="store_true")
    ap.add_argument("--max-height", type=int, default=720)
    a = ap.parse_args()

    vid, h = parse_url(a.url)
    root = os.path.abspath(a.out)
    outdir = os.path.join(root, vid)
    os.makedirs(outdir, exist_ok=True)

    meta, err = oembed(vid, h)
    info = {"video_id": vid, "source_url": a.url, "output_dir": outdir}
    if meta:
        info.update({k: meta.get(k) for k in ("title", "author_name", "duration", "upload_date")})
        print(f"[vimeo] {meta.get('title')!r} by {meta.get('author_name')}, {meta.get('duration')}s", flush=True)
    else:
        print(f"[vimeo] {err}: the video is not reachable without a Vimeo login (private, or "
              f"an unlisted link missing its ?h= hash). Ask for the share link with the hash.", flush=True)
        info["error"] = err
        with open(os.path.join(outdir, "info.json"), "w") as f:
            json.dump(info, f, indent=2)
        sys.exit(2)

    py = venv_python(root)
    ffmpeg = ffmpeg_path(py)
    player = f"https://player.vimeo.com/video/{vid}?app_id=122963" + (f"&h={h}" if h else "")
    rc, stderr = run_ytdlp(py, ffmpeg, player, outdir, a.max_height, impersonate=True)
    if rc != 0 and "impersonat" in stderr.lower():
        print("[yt-dlp] impersonation unavailable, retrying without it", flush=True)
        rc, stderr = run_ytdlp(py, ffmpeg, player, outdir, a.max_height, impersonate=False)
    if rc != 0:
        info["error"] = "yt-dlp failed; see stderr above"
        with open(os.path.join(outdir, "info.json"), "w") as f:
            json.dump(info, f, indent=2)
        sys.exit(3)

    video = next((os.path.join(outdir, f) for f in os.listdir(outdir)
                  if f.startswith("video.") and f.endswith((".mp4", ".webm", ".mkv"))), None)
    vtt = next((os.path.join(outdir, f) for f in os.listdir(outdir) if f.endswith(".vtt")), None)
    info["video"] = video
    if vtt:
        cues = parse_vtt(vtt)
        with open(os.path.join(outdir, "transcript.md"), "w", encoding="utf-8") as f:
            f.write(f"# {info.get('title', vid)}\n\n")
            for c in cues:
                f.write(f"[{mmss(c['t'])}] {c['text']}\n")
        with open(os.path.join(outdir, "transcript.json"), "w", encoding="utf-8") as f:
            json.dump(cues, f, indent=1)
        info.update({"captions": vtt, "transcript": os.path.join(outdir, "transcript.md"), "cues": len(cues)})
        print(f"[captions] {len(cues)} cues -> transcript.md", flush=True)
    else:
        info["captions"] = None
        print("[captions] none available; the narration must be transcribed another way "
              "(or read the frames alone)", flush=True)

    if video and not a.no_frames:
        n = extract_frames(ffmpeg, video, os.path.join(outdir, "frames"), a.fps)
        info.update({"frames_dir": os.path.join(outdir, "frames"), "frames": n, "fps": a.fps})
        print(f"[frames] {n} frames at {a.fps}/s -> frames/ (fNNNN is about second NNNN-1)", flush=True)

    with open(os.path.join(outdir, "info.json"), "w") as f:
        json.dump(info, f, indent=2)
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
