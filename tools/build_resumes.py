"""Export the three résumé pages to PDF (A4, parchment print style) and take review screenshots.

    python tools/build_resumes.py [screenshot_dir]

Serves this folder on a local port, opens each page in headless Chromium (Playwright), writes the PDFs into assets/
and, when a screenshot folder is given, saves desktop and phone screenshots there plus a PNG of every PDF page.
"""
import functools
import http.server
import pathlib
import sys
import threading

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = {  # page -> PDF it publishes, and how many A4 pages it may take
    "resume.html": ("assets/aniket-shaw-resume.pdf", 1),
    "resume-coding.html": ("assets/aniket-shaw-builder-resume.pdf", 1),
    "cv.html": ("assets/aniket-shaw-cv.pdf", 3),
}


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    handler.func.log_message = lambda *a: None  # quiet server
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main():
    shots = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
    srv = serve()
    base = f"http://127.0.0.1:{srv.server_address[1]}/"
    problems = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")  # the installed Chrome, headless
        for page_name, (pdf_rel, max_pages) in PAGES.items():
            stem = page_name.removesuffix(".html")
            if shots:
                for label, vp in (("desktop", {"width": 1440, "height": 900}), ("phone", {"width": 390, "height": 844})):
                    pg = browser.new_page(viewport=vp, device_scale_factor=1 if label == "desktop" else 2)
                    pg.goto(base + page_name, wait_until="networkidle")
                    pg.evaluate("document.fonts.ready")
                    overflow = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                    if overflow > 0:
                        problems.append(f"{page_name} {label}: page scrolls sideways by {overflow}px")
                    pg.screenshot(path=str(shots / f"{stem}-{label}.png"), full_page=True)
                    pg.close()
            pg = browser.new_page()
            pg.goto(base + page_name, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.emulate_media(media="print")
            pdf = ROOT / pdf_rel
            pg.pdf(path=str(pdf), format="A4", print_background=True, prefer_css_page_size=True)
            pg.close()
            n = pdf.read_bytes().count(b"/Type /Page") - pdf.read_bytes().count(b"/Type /Pages")
            print(f"{pdf_rel}: {n} page(s)")
            if n > max_pages:
                problems.append(f"{pdf_rel}: {n} pages, limit {max_pages}")
        browser.close()
    srv.shutdown()
    for line in problems:
        print("PROBLEM:", line)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
