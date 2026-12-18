"""Tell Bing, Yandex and the other IndexNow engines that the site's pages changed.

    python tools/indexnow.py

Run after a deploy. ChatGPT search and Copilot answer from Bing's index, so this is the
fast way for a change to reach them. The key is in tools/.indexnow-key and is also served
at /<key>.txt, which is how the engines check the request is ours. Free, no account.
"""
import json
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
HOST = "aniket748-portfolio.vercel.app"
key = (ROOT / "tools" / ".indexnow-key").read_text(encoding="utf-8").strip()
urls = re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
urls += [f"https://{HOST}/llms.txt", f"https://{HOST}/llms-full.txt"]
body = json.dumps({"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow:", r.status, "for", len(urls), "addresses")
except urllib.error.HTTPError as e:
    print("IndexNow:", e.code, e.read().decode()[:200])
