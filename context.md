# Portfolio: context

## His goal (set 18 Dec 2026)
Get hired as a creative engineer at a company that gives him all the latest AI models, like Kevin Ngo
(creative engineer @fal, kevintngo.com), who got there by posting Claude-made films and games on X. The site serves
that goal. Ask him before anything public says he is job hunting: he is still salaried at NexGen/Hapie.

## What it is, for whom
Aniket Shaw's portfolio at https://aniket748-portfolio.vercel.app (GitHub `aniketshaw748-hub/portfolio`, auto-deploys
from `main` on Vercel). For clients and employers who hire for AI video, motion and creative-tech work. Since
18 Dec 2026 it presents him as a **creative engineer**: "I write films in code and build the tools I make them with."

## How it works
- **One home page** (`index.html`, at `/`), in the painted "dusk over a poppy field" look (Fable's art direction,
  `assets/css/films-skin.css`, `assets/js/paint-skin.js`), with the hand-lettered headline "Creative engineer."
- **First screen, three rows of doors**: Films written in code (3D & animation, Motion graphics, Experiments),
  Tools I built (Myna, Review Room, Sloppy Studies, More tools), Cut by hand (AI cinema, Shorts, AE motion, Narrative).
  - One row is big at a time, the others are slim strips. The section is 330vh tall with a pinned stage: scrolling
    hands the big size down the rows. Each row holds for a stretch of scroll, the hand-over eases in and out, and the
    heights glide to the target with no bounce (`assets/js/rows.js`). Hovering a slim row opens it (mouse only).
  - Everything on the stage, sky included, stays pinned while the rows swap.
  - Door frames are vector SVG strokes (`PaintSkin.vframe`), sharp at every size.
- **A film door** opens the reel (full-screen feed of that style's films, tabs to the other styles).
- **A tool door** opens that tool working, full screen: `rooms.html?room=<id>` in a frame, tabs to all ten rooms
  (nine tools plus "Smaller builds"). Escape, Close or Back closes it; tab switches add no history.
- Then About, Contact, footer (links to all three résumés).
- Content lives in `config.js`: `works` (films), `builds` (tool doors), `rooms` (tab order), `tagline`, `bio`, socials.
- Old addresses redirect: `/films` -> `/`, `/labs` and `/lab` -> `/#tools` (`vercel.json`). `rooms.html` is noindex.
- Résumés: one `resume.html` (one page) and `cv.html` (full CV), both titled Creative Engineer. The builder résumé was removed on 18 Dec 2026 at his request (`/resume-coding` redirects to `/resume`).
  PDFs rebuilt by `python tools/build_resumes.py`.
- `llms.txt` describes him and every tool for AI crawlers.

## Search and AI engines (SEO / AEO, 18 Dec 2026)
- `tools/build_seo.py` bakes into `index.html` (between `<!-- seo:... -->` markers): JSON-LD (Person, WebSite,
  ProfilePage, 38 VideoObjects, 9 SoftwareApplications, FAQPage), the About text, a visible "Every film, every tool"
  index and "Questions people ask". It writes `llms-full.txt` and sitemap dates. Run it after any config.js change.
- `robots.txt` names the AI crawlers as welcome; résumé pages carry ProfilePage JSON-LD for the same Person.
- `work/<slug>.html` (also from build_seo.py): one page per tool (demo, facts, links, hire) and per film style
  (every film with its player). These are the pages a chatbot can cite for a specific question.
- `tools/indexnow.py` pings Bing/IndexNow after a deploy (key file at the site root).
- Not done (needs his Google sign-in): Google Search Console verification and sitemap submission.

## Phone scrolling (19 Dec 2026)
- On touch screens the lettering holds still once it lands (no boil), door frames skip the two hover layers,
  the pinned stretch is 240vh instead of 330vh, rows use `contain:layout`, and the nav has its own layer.
  Pinned-row scrolling on a 4x-slowed phone went from ~40 ms median / 82 ms p90 to ~17 / 20 ms.
  `python tools/scroll_profile.py` measures it. (He tried a full redesign on 18 Dec, then asked to revert it
  and keep this design; the redesign is commit f2804ed in history.)

## Films hosting (19 Dec 2026)
- The films are not part of portfolio deploys. They live in the separate Vercel project `aniket-films`
  (https://aniket-films.vercel.app/films/<name>.mp4); `vercel.json` redirects `/assets/films/:file*` there and
  `.vercelignore` leaves `assets/films` out. Publish a new or changed film with `python tools/publish_films.py`.
- Why: each portfolio deploy carried ~350 MB of films and the free plan's 10 GB Deployment Storage filled up
  (Vercel email, 19 Dec). Cloudflare Pages and Workers were tried and rejected: no Range requests, so no seeking
  and no Safari playback.

## Checks
- `python tools/seo_check.py [url]`: what a crawler reads without JavaScript, structured data, head tags.
- `python tools/serve.py` serves the site locally with Vercel-style clean links (port 8123).
- `python tools/home_check.py [url]`: desktop + phone, scroll states, hover, reel, every room and tab, Escape/Back,
  old links. Stills in `mockups/home-check/` (gitignored).
- `python tools/rooms_check.py`: drives every tool room (`rooms?room=all`).

## History of this redesign (18 Dec 2026)
- He asked to revamp the portfolio around "creative engineer, not just video editor", with no separate labs page and the
  films page's design as the home page, and to see mockups first.
- Mockups A/B/C (`mockups/home/`, local only). He picked B (headline "Creative engineer", films and tools equal).
- He then asked for the accordion: all rows small, the first big, scrolling hands the big size down; hover opens a row.
- Feedback rounds: the hover border went thick for half a second and looked low quality (fixed with vector frames);
  he tried normal page scrolling and preferred the pinned version; asked for eased, less linear motion; then asked to
  remove the bounce. Shipped: pinned stage, hold + quintic ease-in-out hand-over, glide with no overshoot.

## Current state
Shipped as described above.

## Open decisions / ideas not built
- The Myna card poster is mostly the empty white dictation card; a short loop of a dictation would sell it better.
- `HOW-TO-EDIT.md`'s "Add or publish a video" bullets still describe an older layout (vertical wall, wider cuts).

## Rules that apply
- No side stripes; make it scannable; verify in a real browser before showing; videos and previews run muted.
- Text in the site: plain, first person, no claims the site cannot back (llms.txt marks his own-account lines).
