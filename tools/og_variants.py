"""Render the link-preview picture options side by side, so one can be picked.

    python tools/og_variants.py        -> mockups/og/A.jpg ... E.jpg and mockups/og/all.jpg

Options B to E come from tools/og-variants.html?v=<letter>; E is the live one.
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "mockups" / "og"
OUT.mkdir(parents=True, exist_ok=True)
# Option A (the first try) is gone: it lived in og-card.html, replaced by E on 18 Dec 2026.
pages = {k: (ROOT / "tools" / "og-variants.html").as_uri() + f"?v={k}" for k in "BCDE"}

with sync_playwright() as p:
    b = p.chromium.launch(args=["--mute-audio", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    for k, url in pages.items():
        pg.goto(url, wait_until="load")
        pg.wait_for_function("window.ready === true")
        pg.wait_for_timeout(4500)
        pg.screenshot(path=str(OUT / f"{k}.jpg"), type="jpeg", quality=88)
    b.close()

# One sheet: two across, each labelled.
tiles = [Image.open(OUT / f"{k}.jpg").resize((600, 315)) for k in pages]
sheet = Image.new("RGB", (1220, 3 * 345), (30, 30, 34))
draw = ImageDraw.Draw(sheet)
font = ImageFont.truetype("arialbd.ttf", 22)
for i, (k, t) in enumerate(zip(pages, tiles)):
    x, y = (i % 2) * 615, (i // 2) * 345
    sheet.paste(t, (x, y + 26))
    draw.text((x + 6, y + 2), k, fill=(233, 184, 114), font=font)
sheet.save(OUT / "all.jpg", quality=88)
print("wrote", OUT / "all.jpg")
