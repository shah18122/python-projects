"""
A thin, friendly wrapper around ffmpeg for changing media formats. Python
handles the argument checking and error reporting; ffmpeg does the heavy
lifting of the actual transcoding.

You'll need ffmpeg on your PATH (https://ffmpeg.org):
  macOS:  brew install ffmpeg
  Linux:  sudo apt install ffmpeg

A few things you can do with it:
  python converter.py video.mp4 audio.mp3     # rip the audio out of a video
  python converter.py song.wav song.mp3      # re-encode audio to another codec
  python converter.py clip.mov clip.mp4      # swap one video container for another
"""
import subprocess
import sys
from pathlib import Path

SUPPORTED = {".mp4", ".mov", ".avi", ".mkv", ".webm", ".mp3", ".wav", ".aac", ".ogg", ".flac"}


def convert(source, destination):
    source, destination = Path(source), Path(destination)
    if not source.exists():
        sys.exit(f"Error: {source} does not exist")
    if destination.suffix.lower() not in SUPPORTED:
        sys.exit(f"Error: unsupported output format {destination.suffix}")

    print(f"Converting {source.name} → {destination.name} ...")
    result = subprocess.run(
        ["ffmpeg", "-y", "-i", str(source), str(destination)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        sys.exit(f"ffmpeg failed:\n{result.stderr[-800:]}")
    print(f"✅ Saved {destination} ({destination.stat().st_size / 1_048_576:.1f} MB)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])
