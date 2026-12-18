"""Render the site's link-preview picture, assets/og-image.jpg (1200x630).

The chosen design is option E of tools/og-variants.html (picked 18 Dec 2026): a stack of
real stills on the left, the lettered headline in two lines on the right.

    python tools/build_og.py

Needs Python Playwright. The headline letters fly in, so the shot waits for them to land.
"""
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "og-image.jpg"

with sync_playwright() as p:
    b = p.chromium.launch(args=["--mute-audio", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    pg.goto((ROOT / "tools" / "og-variants.html").as_uri() + "?v=E", wait_until="load")
    pg.wait_for_function("window.ready === true")
    pg.wait_for_timeout(4500)
    pg.screenshot(path=str(OUT), type="jpeg", quality=88)
    b.close()
print("wrote", OUT, OUT.stat().st_size // 1024, "KB")
