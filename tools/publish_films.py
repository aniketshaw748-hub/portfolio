"""Publish the portfolio films to their own Vercel project, so portfolio deploys stay small.

    python tools/publish_films.py

Why: every portfolio deploy used to carry all of assets/films (~350 MB), and the free plan
holds only 10 GB of deployments (deleted ones still count for 30 days). The films now live in
the separate Vercel project "aniket-films" (https://aniket-films.vercel.app/films/<name>.mp4),
which redeploys only when you run this. vercel.json redirects /assets/films/<name>.mp4 there,
so config.js and every page keep their old links, and .vercelignore leaves the films out of
portfolio deploys.

Run this after adding or re-encoding a film, before pushing the page that uses it.
(Cloudflare Pages and Workers were tried first on 19 Dec 2026: they don't answer Range
requests, so seeking breaks and Safari won't play the films.)
"""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
FILMS = ROOT / "assets" / "films"
PROJECT = "aniket-films"

CONFIG = {
    "headers": [
        {"source": "/films/(.*)", "headers": [
            {"key": "Access-Control-Allow-Origin", "value": "*"},
            {"key": "Cache-Control", "value": "public, max-age=86400"},
        ]},
        {"source": "/films/iso-v(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]},
    ]
}

films = sorted(FILMS.glob("*.mp4"))
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    out = pathlib.Path(tmp)
    (out / "films").mkdir()
    for f in films:
        shutil.copy2(f, out / "films" / f.name)
    (out / "index.html").write_text(
        '<!doctype html><meta http-equiv="refresh" content="0;url=https://aniket748-portfolio.vercel.app/">',
        encoding="utf-8")
    (out / "vercel.json").write_text(json.dumps(CONFIG, indent=2), encoding="utf-8")
    print(f"Publishing {len(films)} films ({sum(f.stat().st_size for f in films) / 1e6:.0f} MB) to {PROJECT}")
    win = sys.platform == "win32"
    subprocess.check_call(["vercel", "link", "--yes", "--project", PROJECT], cwd=out, shell=win)
    sys.exit(subprocess.call(["vercel", "deploy", "--prod", "--yes"], cwd=out, shell=win))
