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
- **Layout (18 Dec 2026, "journey" redesign)**: he chose "mobile 2, and desktop hero page from 1 and 2 for the
  rest", then asked for Direction 1's questions and Say hi on desktop. So: desktop = Direction 1's first screen, then
  Direction 2's numbers / stories / how I work / grid, then Direction 1's questions and Say hi. Phone = Direction 2
  throughout. (Mockups: `mockups/journey/dir1.html`, `dir2.html`, local only.)
- **First screen, three rows of doors**: Films written in code (3D & animation, Motion graphics, Experiments),
  Tools I built (Myna, Review Room, Sloppy Studies, More tools), Cut by hand (AI cinema, Shorts, AE motion, Narrative).
  - Desktop: big lettered CREATIVE ENGINEER., row labels with counts on the left, a static grid of doors that all fit
    on the first screen; hover lifts a door (transform only) and dims the other rows. The film door's muted preview
    plays on desktop only (mouse); phones keep the poster.
  - Phone: headline, three tabs over one horizontal scroll-snap rail of tall doors. No pinned scroll, no scroll handlers.
  - The old pinned 330vh accordion (`assets/js/rows.js`) was removed on 18 Dec 2026 (file deleted; in git history).
  - Door frames are vector SVG strokes (`PaintSkin.vframe`), sharp at every size.
- Then: **In numbers** (2.6M+, Top 250, 2 ISRO statements, 584, 3rd), **Three stories** (Halfway to Paris, Myna,
  SatQuery AI; silent loops in `assets/films/loops/`), **How I work** (3 steps), **Every film, every tool** (48 tiles,
  sticky filter, 18/6 shown, Show all), **Questions** (folded; "About me" holds the bio), **Say hi**, footer (Résumé,
  Full CV, socials). Phone: a floating "Email me / Book a call" bar once the first screen has gone.
- **A film door, story, number or tile** opens the reel (full-screen feed of that style's films, at that film, tabs to
  the other styles). **A tool door, story, number or tile** opens that tool working, full screen:
  `rooms.html?room=<id>` in a frame, tabs to all ten rooms (nine tools plus "Smaller builds"). Escape, Close or Back
  closes it; tab switches add no history. `/#films`, `/#tools`, `/#hand` open that row (phone: that tab).
- Content lives in `config.js`: `works` (films), `builds` (tool doors), `doorPoster` (door picture overrides), `rooms`
  (tab order), `tagline`, `bio`, socials. The numbers, stories and steps are written in `index.html`.
- Stills used by the page (tool rooms, Halfway to Paris frames) are in `assets/stills/`.
- Old addresses redirect: `/films` -> `/`, `/labs` and `/lab` -> `/#tools` (`vercel.json`). `rooms.html` is noindex.
- Résumés: one `resume.html` (one page) and `cv.html` (full CV), both titled Creative Engineer. The builder résumé was removed on 18 Dec 2026 at his request (`/resume-coding` redirects to `/resume`).
  PDFs rebuilt by `python tools/build_resumes.py`.
- `llms.txt` describes him and every tool for AI crawlers.

## Search and AI engines (SEO / AEO, 18 Dec 2026)
- `tools/build_seo.py` bakes into `index.html` (between `<!-- seo:... -->` markers): JSON-LD (Person, WebSite,
  ProfilePage, 38 VideoObjects, 9 SoftwareApplications, FAQPage), the first-screen preloads, the About text, the
  "Every film, every tool" tiles (name, link to /work/<slug>, one-line description for crawlers) and the questions
  accordion with full answers. It writes `llms-full.txt` and sitemap dates. Run it after any config.js change.
  About 1460 words are readable without JavaScript.
- `robots.txt` names the AI crawlers as welcome; résumé pages carry ProfilePage JSON-LD for the same Person.
- `work/<slug>.html` (also from build_seo.py): one page per tool (demo, facts, links, hire) and per film style
  (every film with its player). These are the pages a chatbot can cite for a specific question.
- `tools/indexnow.py` pings Bing/IndexNow after a deploy (key file at the site root).
- Not done (needs his Google sign-in): Google Search Console verification and sitemap submission.

## Checks
- `python tools/seo_check.py [url]`: what a crawler reads without JavaScript, structured data, head tags.
- `python tools/serve.py` serves the site locally with Vercel-style clean links (port 8123).
- `python tools/home_check.py [url]`: desktop + phone: doors, phone tabs and rails, contact bar, grid filter and Show
  all, a question, reel from door and tile, every room and tab, Escape/Back, old links, overflow; phone page length and
  scroll frame times (CPU 4x). Stills in `mockups/home-check/` (gitignored).
- `python tools/rooms_check.py`: drives every tool room (`rooms?room=all`).

## History of this redesign (18 Dec 2026)
- He asked to revamp the portfolio around "creative engineer, not just video editor", with no separate labs page and the
  films page's design as the home page, and to see mockups first.
- Mockups A/B/C (`mockups/home/`, local only). He picked B (headline "Creative engineer", films and tools equal).
- He then asked for the accordion: all rows small, the first big, scrolling hands the big size down; hover opens a row.
- Feedback rounds: the hover border went thick for half a second and looked low quality (fixed with vector frames);
  he tried normal page scrolling and preferred the pinned version; asked for eased, less linear motion; then asked to
  remove the bounce. Shipped: pinned stage, hold + quintic ease-in-out hand-over, glide with no overshoot.

- Then he asked for a better journey (the pinned page was 14.7 phone screens and janky on phones). Two directions were
  mocked (`mockups/journey/`); he picked the mix above. Built 18 Dec 2026: phone page 4.7 screens; phone scroll with CPU
  4x slower went from p90 50ms to 16.8ms per frame (median 16.7 both, same method).

## Current state
Journey redesign built in the working tree on 18 Dec 2026 (checks pass); shipping is with the parent session.

## Open decisions / ideas not built
- The Myna door uses the room still (`assets/stills/room-myna.webp`); a short loop of a dictation would sell it better.

## Rules that apply
- No side stripes; make it scannable; verify in a real browser before showing; videos and previews run muted.
- Text in the site: plain, first person, no claims the site cannot back (llms.txt marks his own-account lines).
