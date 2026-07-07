"""
Uploads a photo with a caption to your own Instagram account via the instagrapi
library. It saves the login session to a file after the first sign-in, so it
won't trip Instagram's alarms by logging in fresh every time.

A word of caution: heavy automation can get an account flagged, so keep this to
posting your own content at a human pace.

Install:  pip install instagrapi
Credentials go in the environment:
  export IG_USERNAME="your_username"
  export IG_PASSWORD="your_password"
"""
import os
import sys
from pathlib import Path

try:
    from instagrapi import Client
except ImportError:
    sys.exit("Install instagrapi first:  pip install instagrapi")

SESSION_FILE = Path(__file__).parent / "ig_session.json"


def login():
    username = os.environ.get("IG_USERNAME")
    password = os.environ.get("IG_PASSWORD")
    if not username or not password:
        sys.exit("Set IG_USERNAME and IG_PASSWORD environment variables.")

    client = Client()
    if SESSION_FILE.exists():
        client.load_settings(SESSION_FILE)
    client.login(username, password)
    client.dump_settings(SESSION_FILE)  # cache the session so future runs skip the login step
    return client


def post_photo(image_path, caption):
    image_path = Path(image_path)
    if not image_path.exists():
        sys.exit(f"Image not found: {image_path}")
    client = login()
    media = client.photo_upload(image_path, caption)
    print(f"✅ Posted! View it at https://instagram.com/p/{media.code}/")


if __name__ == "__main__":
    image = input("Path to image: ").strip()
    caption = input("Caption: ").strip()
    post_photo(image, caption)
