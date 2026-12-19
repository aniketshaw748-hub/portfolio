# Editing your portfolio

You edit **one file: `config.js`**. Open it, change the values, save, refresh. You almost never need to touch `index.html`.

> **Golden rules:** keep the `"` quotes around text, keep the trailing commas, and don't delete the `{ }` brackets. If something breaks, it's almost always a missing quote or comma.

> **Preview locally:** from this folder run `python -m http.server 8123`, then open <http://127.0.0.1:8123/>

---

## Publish your changes (go live)
This repo auto-deploys from GitHub. After editing `config.js`:
```bash
git add -A
git commit -m "update portfolio"
git push
```
Wait ~30–60 seconds, then refresh your Vercel URL.

---

## What you can change in `config.js`

| Section | What it controls |
|---|---|
| `email`, `calendly`, `socials` | Contact email, Book-a-call (Calendly) link, and Instagram / LinkedIn / YouTube |
| `tagline`, `taglineLabel` | The hand-lettered headline ("Creative engineer.", last word red) and the small line above it |
| `bio`, `bioMeta` | About copy and the small location/language line |
| `tools` | The three craft/tool groups in the About section |
| `works` | Every film. Its `category` puts it behind one door: written in code (`animation`, `graphics`, `experiments`) or cut by hand (`ai`, `shorts`, `motion`, `narrative`). The first film of a style is that door's poster |
| `builds` | The four doors in the **Tools I built** row. `room` is the room it opens; `poster` is `assets/posters/<name>.webp` |
| `rooms` | Every tool room, in the order of the tabs across the top of an open tool. Each id is a `<section id>` in `rooms.html` |

### Add or publish a video (`works`)
- **Publish a video:** set that item's `video:` to a YouTube / Vimeo / `.mp4` URL. Empty `""` = "preview coming soon".
  A new or re-encoded `.mp4` in `assets/films/` goes live only after `python tools/publish_films.py` (films are served by the
  separate `aniket-films` Vercel project; the portfolio redirects `/assets/films/...` there and never uploads them).
- **Add a new piece:** copy a `{ … }` line and edit. Its position in the array is its position in the film index:
  - `category`: `ai` | `shorts` | `motion` | `narrative`
  - `orientation`: `landscape` (16:9) or `portrait` (9:16)
  - `poster`: image filename in `assets/posters/` **without** `.webp`
  - `title`, `foot`, `alt`
  - `process` (optional): a note retained with the film entry
- **Make a thumbnail** from a video (straight to WebP):
  ```bash
  ffmpeg -ss 5 -i "clip.mp4" -frames:v 1 -vf "scale='min(1280,iw)':-2" -q:v 80 assets/posters/my-clip.webp
  ```
- The first `ai` entry becomes the opening hero and muted desktop preview. The remaining `ai` entries become full-screen chapters in order.
- Non-AI portrait work appears in the expanding vertical wall. Non-AI landscape work appears under **The wider cuts**.
- Film-index entries and filter counts update automatically. Keep **Nuvve Kada** first and the previous music video second unless you intentionally want to change the feature order.

---

## Good to know
- **Big videos:** your `.mp4` files and private notes stay out of GitHub (via `.gitignore`). Host finished videos on **YouTube/Vimeo (unlisted)** and paste the links into `works`. Your 2.1 GB long-form *must* live there.
- **Safety net:** if `config.js` has a typo, the site falls back to its built-in content instead of breaking — just fix the typo (check quotes/commas) and refresh.
- **The home page** (`index.html`, at `/`) is the whole portfolio. Its first screen has three rows of doors: films written in
  code, tools I built, and work cut by hand. One row is big at a time; scrolling hands the big size down the rows and hovering
  a slim row opens it (`assets/js/rows.js`). A film door opens the reel; a tool door opens that tool, working, full screen.
  The old `/films` and `/labs` addresses redirect to `/` and `/#tools` (`vercel.json`).
  - Door frames are vector strokes (`PaintSkin.vframe` in `assets/js/paint-skin.js`), so they stay sharp while a row resizes.
  - Preview locally the Vercel way (clean links such as `/cv` and `/rooms?room=myna`): `python tools/serve.py`, then
    open <http://127.0.0.1:8123/>.
  - After any change run `python tools/home_check.py` (needs `tools/serve.py` running). It drives the page headless at
    desktop and phone size: the three scroll states, hover, the reel, every tool room and its tabs, Escape and Back, and the
    old links, and saves stills to `mockups/home-check/`. `python tools/home_check.py https://aniket748-portfolio.vercel.app`
    checks the live site.
- **The tool rooms** (`rooms.html`) are no longer a page of their own: the home page opens one room at a time in a frame
  (`rooms?room=myna`). Without a room it sends visitors to `/#tools`; `rooms?room=all` shows every room on one page.
  Each room is one `<section class="room r-…">` block: the problem line, the product, and a footer with facts and links.
  - Each room is a `<section class="room r-…">` block: the problem line (`<h2 class="problem">`), the product, and a footer
    row with two facts and links. The matching line in the index is an `<a class="row live">` near the top.
  - Its images, the Bricolage font and the mascot live in `assets/labs/`. The Review Room room plays
    `assets/films/second-brain.mp4`; the Sloppy Studies reels load from sloppy-studies.pages.dev.
  - After any change to a room run `python tools/rooms_check.py` (needs Python Playwright). It opens every room headless at
    desktop and phone size, really clicks through each one, prints what each did, and saves stills to `mockups/labs-check/`.
  - The separate films and labs pages (until 18 Dec 2026) are in git history.
- **Search and AI engines (SEO / AEO):** after any change to `config.js`, run `python tools/build_seo.py`. It writes,
  into `index.html`, the structured data (you as a Person, every film as a video, every tool as software, the Q&A),
  the About text, the "Every film, every tool" index and the "Questions people ask" answers, so search and AI engines
  can read them without running JavaScript; it also writes `llms-full.txt` and the sitemap dates. Never edit between the
  `<!-- seo:... -->` markers by hand. `python tools/seo_check.py [url]` shows what a crawler reads and flags problems.
  After deploying, `python tools/indexnow.py` tells Bing (and so ChatGPT search and Copilot) that the pages changed.
- **Two résumé pages**, plain HTML sharing one stylesheet (`assets/css/resume.css`); they show email only, no phone number:
  - `resume.html`: the one-page **résumé** (creative engineer: films, tools, clients, recognition). The builder résumé was folded into it on 18 Dec 2026; `/resume-coding` redirects here.
  - `cv.html`: the **full CV**, both sides, every project. The home page's Résumé link opens this one; the footer links both.
  - After editing any of them, rebuild the PDFs: `python tools/build_resumes.py` (needs Python Playwright and Chrome).
    It writes `assets/aniket-shaw-resume.pdf` and `assets/aniket-shaw-cv.pdf`
    and warns if a résumé no longer fits on one A4 page. Pass a folder to also get screenshots: `python tools/build_resumes.py shots`.
- **Link previews:** `assets/og-image.jpg` is the image shown when the site is shared on LinkedIn/WhatsApp/X. Regenerate it from any 16:9 still if you want a new one (1200×630).
- **Design drafts** (`draft-style5-editorial.html`, `mockups/`) now stay local only — they're gitignored and no longer published.
