#!/usr/bin/env python3
"""Build a video from an image folder + a voice track + optional subtitles.

Usage:
    pip install "moviepy>=2.0"
    python template_build_video.py --images frames --audio voice.wav --out final.mp4

Each image in the folder is shown for the matching line of the .srt file when
one is given (same order), otherwise the audio length is split evenly.
Subtitles are burned in with FFmpeg at the end, so they are always visible.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

from moviepy import AudioFileClip, ImageClip, concatenate_videoclips

SRT_TIME = re.compile(
    r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})"
)


def parse_srt(path):
    """Return [(start_seconds, end_seconds), ...] in file order."""
    spans = []
    for match in SRT_TIME.finditer(Path(path).read_text(encoding="utf-8")):
        h1, m1, s1, ms1, h2, m2, s2, ms2 = (int(g) for g in match.groups())
        start = h1 * 3600 + m1 * 60 + s1 + ms1 / 1000
        end = h2 * 3600 + m2 * 60 + s2 + ms2 / 1000
        if end > start:
            spans.append((start, end))
    return spans


def build(images, audio, out, srt=None, size=(1080, 1920), fps=30):
    files = sorted(
        p for p in Path(images).iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    )
    if not files:
        sys.exit(f"no images found in {images}")

    track = AudioFileClip(str(audio))
    total = track.duration
    spans = parse_srt(srt) if srt else []

    if spans:
        # one image per subtitle line; last image holds any remaining time
        durations = [end - start for start, end in spans[: len(files)]]
        durations += [max(total - sum(durations), 0.5)] * (len(files) - len(durations))
    else:
        durations = [total / len(files)] * len(files)

    clips = []
    for path, seconds in zip(files, durations):
        clips.append(ImageClip(str(path)).with_duration(max(seconds, 0.5)).resized(size))

    video = concatenate_videoclips(clips, method="chain").with_audio(track)
    video.write_videofile(str(out), fps=fps, codec="libx264", audio_codec="aac")
    video.close()
    track.close()
    return out


def burn_subtitles(video_path, srt_path, out_path, font_size=22):
    style = f"FontName=Arial,FontSize={font_size},Outline=2,Shadow=0"
    cmd = [
        "ffmpeg", "-y", "-i", str(video_path),
        "-vf", f"subtitles={srt_path}:force_style='{style}'",
        "-c:a", "copy", str(out_path),
    ]
    subprocess.run(cmd, check=True)
    return out_path


def main():
    parser = argparse.ArgumentParser(description="Assemble a video from images and a voice track.")
    parser.add_argument("--images", required=True, help="folder of images, shown in name order")
    parser.add_argument("--audio", required=True, help="voice track (wav/mp3)")
    parser.add_argument("--out", default="final.mp4")
    parser.add_argument("--srt", help="optional subtitles file")
    parser.add_argument("--size", default="1080x1920", help="WxH, default vertical 1080x1920")
    parser.add_argument("--fps", type=int, default=30)
    args = parser.parse_args()

    width, height = (int(v) for v in args.size.lower().split("x"))
    silent = build(args.images, args.audio, args.out, args.srt, (width, height), args.fps)

    if args.srt:
        burned = Path(args.out).with_name(Path(args.out).stem + "_subbed.mp4")
        burn_subtitles(silent, Path(args.srt).resolve(), burned)
        print(f"done: {burned}")
    else:
        print(f"done: {silent}")


if __name__ == "__main__":
    main()
