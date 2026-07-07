"""
A breadth-first website crawler. Starting from one URL it follows links,
recording each page's title, but only within the original domain and only up to
a page limit you set. It pauses briefly between requests so it doesn't hammer
the server.

Needs:  pip install requests beautifulsoup4
Run it:  python crawler.py https://example.com 20
"""
import sys
import time
from collections import deque
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (educational-crawler)"}
DELAY_SECONDS = 1  # pause between hits so we stay a well-behaved crawler


def crawl(start_url, max_pages=20):
    domain = urlparse(start_url).netloc
    queue = deque([start_url])
    visited = set()
    results = []

    while queue and len(visited) < max_pages:
        url = queue.popleft()
        if url in visited:
            continue
        visited.add(url)

        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            response.raise_for_status()
        except requests.RequestException as error:
            print(f"  ⚠️  skip {url}: {error}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string.strip() if soup.title and soup.title.string else "(no title)"
        results.append((url, title))
        print(f"[{len(visited):>3}] {title[:60]} — {url}")

        for link in soup.find_all("a", href=True):
            absolute = urljoin(url, link["href"]).split("#")[0]
            if urlparse(absolute).netloc == domain and absolute not in visited:
                queue.append(absolute)

        time.sleep(DELAY_SECONDS)

    return results


if __name__ == "__main__":
    start = sys.argv[1] if len(sys.argv) > 1 else input("Start URL: ").strip()
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    pages = crawl(start, limit)
    print(f"\nCrawled {len(pages)} pages on {urlparse(start).netloc}.")
