"""
Saves a YouTube video locally, or just its audio track, powered by the
well-maintained yt-dlp library.

Install it first:  pip install yt-dlp
Please stay on the right side of things — only grab videos you actually have
permission to download, like your own uploads or Creative Commons material.
"""
import sys

try:
    import yt_dlp
except ImportError:
    sys.exit("Install yt-dlp first:  pip install yt-dlp")


def download(url, audio_only=False, output_dir="downloads"):
    options = {
        "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
        "noplaylist": True,
    }
    if audio_only:
        options["format"] = "bestaudio/best"
    else:
        options["format"] = "best[ext=mp4]/best"

    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
        print(f"\n✅ Downloaded: {info['title']}")


if __name__ == "__main__":
    url = input("Video URL: ").strip()
    mode = input("Download (v)ideo or (a)udio only? [v]: ").strip().lower()
    download(url, audio_only=(mode == "a"))
