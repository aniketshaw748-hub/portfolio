"""Check what search and AI engines get from the home page, without running any JavaScript.

    python tools/seo_check.py                 # the local index.html
    python tools/seo_check.py <url>           # a deployed page, fetched raw

Prints the words a no-JavaScript crawler can read, the structured data by type,
the head tags that matter, and any problem (missing tag, JSON-LD that does not
parse, a film without a date or picture). Exit code 1 if something is wrong.
"""
import html
import json
import pathlib
import re
import sys
import urllib.request
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
src = sys.argv[1] if len(sys.argv) > 1 else None
page = (urllib.request.urlopen(urllib.request.Request(src, headers={"User-Agent": "seo-check"})).read().decode("utf-8")
        if src else (ROOT / "index.html").read_text(encoding="utf-8"))
problems = []

text = re.sub(r"<(script|style|template)[^>]*>.*?</\1>", "", page, flags=re.S)
text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
words = html.unescape(re.sub(r"<[^>]+>", " ", text)).split()
print(f"readable without JavaScript: {len(words)} words")
if len(words) < 800:
    problems.append(f"only {len(words)} words readable without JavaScript")

blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
types = Counter()
for b in blocks:
    try:
        data = json.loads(b.replace("<\\/", "</"))
    except ValueError as e:
        problems.append(f"JSON-LD does not parse: {e}")
        continue
    for node in data.get("@graph", [data]):
        types[node.get("@type")] += 1
        if node.get("@type") == "VideoObject":
            for need in ("name", "description", "thumbnailUrl", "uploadDate"):
                if not node.get(need):
                    problems.append(f"film {node.get('name')}: no {need}")
            if not (node.get("contentUrl") or node.get("embedUrl")):
                problems.append(f"film {node.get('name')}: no contentUrl or embedUrl")
print("structured data:", dict(types))
for need in ("Person", "WebSite", "ProfilePage", "FAQPage", "VideoObject", "SoftwareApplication"):
    if not types.get(need):
        problems.append(f"no {need} in the structured data")

for label, pattern in [("title", r"<title>([^<]+)</title>"), ("description", r'<meta name="description" content="([^"]+)"'),
                       ("canonical", r'<link rel="canonical" href="([^"]+)"'), ("og:image", r'<meta property="og:image" content="([^"]+)"'),
                       ("twitter:card", r'<meta name="twitter:card" content="([^"]+)"'), ("lang", r'<html lang="([^"]+)"'),
                       ("h1", r"<h1[^>]*>(.*?)</h1>")]:
    m = re.search(pattern, page, re.S)
    value = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""
    print(f"{label:13} {value[:110]}")
    if not value:
        problems.append(f"no {label}")
m = re.search(r'<meta name="description" content="([^"]+)"', page)
if m and not 70 <= len(m.group(1)) <= 300:
    problems.append(f"description is {len(m.group(1))} characters")

print("\n" + ("OK" if not problems else "PROBLEMS:\n  " + "\n  ".join(problems)))
sys.exit(1 if problems else 0)
