"""
Publishes a tweet from the command line through the official X API (v2), using
the tweepy client. Meant for your own developer account and legitimate use —
scheduling posts, small personal tools — not spam or anything against X's
automation rules.

Install:  pip install tweepy
Before running:
  1. Spin up a project at https://developer.twitter.com and copy your keys.
  2. Hand them to the script through environment variables:
       export X_API_KEY=...          export X_API_SECRET=...
       export X_ACCESS_TOKEN=...     export X_ACCESS_SECRET=...
"""
import os
import sys

try:
    import tweepy
except ImportError:
    sys.exit("Install tweepy first:  pip install tweepy")


def get_client():
    keys = ["X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET"]
    values = [os.environ.get(k) for k in keys]
    if not all(values):
        sys.exit(f"Set these environment variables: {', '.join(keys)}")
    return tweepy.Client(
        consumer_key=values[0], consumer_secret=values[1],
        access_token=values[2], access_token_secret=values[3],
    )


def post_tweet(text):
    if len(text) > 280:
        sys.exit(f"Tweet is {len(text)} chars — max is 280.")
    response = get_client().create_tweet(text=text)
    print(f"✅ Tweet posted! ID: {response.data['id']}")


if __name__ == "__main__":
    tweet = " ".join(sys.argv[1:]) or input("What do you want to tweet? ")
    post_tweet(tweet)
