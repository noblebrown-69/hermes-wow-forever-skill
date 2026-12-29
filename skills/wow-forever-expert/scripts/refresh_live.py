#!/usr/bin/env python3
"""Optional: refresh the live WoW Forever news snapshot searched by kb_search.sh.

    python3 "<skill dir>/scripts/refresh_live.py"

Downloads two public news index pages (Blizzard WoW news and Wowhead WoW
Forever news), keeps their headline-like text, and writes it under
references/live/. kb_search.sh searches that folder when it exists.
Nothing is scheduled; run it by hand or from your own scheduler.
Python 3 standard library only. Identifies itself, waits between requests,
and keeps the previous snapshot if a page cannot be fetched. Never touches
the shipped reference files.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.realpath(__file__))
LIVE = os.path.join(os.path.dirname(HERE), "references", "live")
UA = "wow-forever-expert-skill/1.0 (personal news snapshot)"
PAGES = [
    ("blizzard-news.md", "https://worldofwarcraft.blizzard.com/en-us/news",
     "Blizzard World of Warcraft news (headlines)"),
    ("wowhead-forever-news.md", "https://www.wowhead.com/forever/news",
     "Wowhead WoW Forever news (headlines)"),
]
SKIP = {"script", "style", "noscript", "svg", "head", "template"}


class TextLines(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in {"p", "div", "li", "h1", "h2", "h3", "h4", "br", "a", "article", "section", "span"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        elif tag in {"p", "div", "li", "h1", "h2", "h3", "h4", "a", "article", "section"}:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def headlines(html):
    p = TextLines()
    p.feed(html)
    out, seen = [], set()
    for raw in "".join(p.parts).splitlines():
        line = " ".join(raw.split())
        if not (20 <= len(line) <= 220) or line in seen:
            continue
        if any(tok in line for tok in ("{", "}", "();", "function", "var ", "=>")):
            continue
        seen.add(line)
        out.append(line)
        if len(out) >= 60:
            break
    return out


def embedded_titles(html):
    """Wowhead renders its news list with JavaScript; the titles are in embedded JSON."""
    out, seen = [], set()
    for m in re.finditer(r'"title":"((?:[^"\\]|\\.)*)"', html):
        try:
            title = json.loads('"' + m.group(1) + '"')
        except ValueError:
            continue
        title = " ".join(title.split())
        if 20 <= len(title) <= 220 and title not in seen:
            seen.add(title)
            out.append(title)
        if len(out) >= 40:
            break
    return out


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def main():
    try:
        os.makedirs(LIVE, exist_ok=True)
    except OSError as e:
        print(f"refresh_live.py: cannot write references/live: {e}", file=sys.stderr)
        return 1
    status = 0
    stamp = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    for i, (name, url, label) in enumerate(PAGES):
        if i:
            time.sleep(2)
        try:
            page = fetch(url)
            lines = headlines(page)
            if "wowhead.com" in url:
                lines = [t for t in embedded_titles(page) if t not in lines] or lines
        except (urllib.error.URLError, OSError, ValueError) as e:
            print(f"refresh_live.py: could not fetch {url} ({e}); kept the previous snapshot", file=sys.stderr)
            status = 1
            continue
        if not lines:
            print(f"refresh_live.py: no headline text found at {url}; kept the previous snapshot", file=sys.stderr)
            status = 1
            continue
        dest = os.path.join(LIVE, name)
        tmp = dest + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(f"# {label}\n\nFetched {stamp} from {url}\n\n")
            f.write("".join(f"- {line}\n" for line in lines))
        os.replace(tmp, dest)
        print(f"refresh_live.py: updated references/live/{name} ({len(lines)} lines)")
    return status


if __name__ == "__main__":
    sys.exit(main())
