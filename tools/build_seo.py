"""Bake the home page's content into its HTML, for search engines and AI answer engines.

    python tools/build_seo.py

The home page draws its doors, bio and lists with JavaScript from config.js, and most
crawlers (and every AI answer engine) read the page without running it. This script
reads config.js and writes, between marker comments in index.html:

  seo:jsonld  structured data (schema.org): the person, the site, every film as a
              VideoObject, every tool as a SoftwareApplication, and the Q&A
  seo:preload the first screen's film-door pictures
  seo:bio     the About text (the "About me" row of the questions), there before any script runs
  seo:index   "Every film, every tool": one tile per film and per tool, each linking to its
              /work/<slug> page, with its one-line description for readers and crawlers
  seo:faq     the questions accordion: every answer in first person, inside <details>

It also writes llms-full.txt (everything above as plain text for AI crawlers) and
refreshes <lastmod> in sitemap.xml. Run it after any change to config.js; it only
rewrites what is between the markers. Needs node (to read config.js) and git (for
the date each film was first published on the site).
"""
import datetime
import html
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = "https://aniket748-portfolio.vercel.app/"
PERSON = SITE + "#person"
TODAY = datetime.date.today().isoformat()

STYLES = [  # same order and labels as the home page's doors
    ("animation", "3D & animation", "code"), ("graphics", "Motion graphics", "code"), ("experiments", "Experiments", "code"),
    ("ai", "AI cinema", "hand"), ("shorts", "Shorts", "hand"), ("motion", "AE motion", "hand"), ("narrative", "Narrative", "hand"),
]


def load_config():
    js = "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.PORTFOLIO_CONFIG))"
    out = subprocess.run(["node", "-e", js, str(ROOT / "config.js")], capture_output=True, text=True, encoding="utf-8", check=True)
    return json.loads(out.stdout)


def first_published(path):
    """The date a file first entered the repo: when that film went up on the site."""
    out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cI", "--", path], cwd=ROOT,
                         capture_output=True, text=True).stdout.split()
    return out[-1] if out else TODAY + "T00:00:00+05:30"


def clean(text):
    text = re.sub(r"\s+[—–]\s+", ": ", str(text or ""))          # "News Short — Markets" -> "News Short: Markets"
    return re.sub(r"\s+", " ", text.replace("—", ", ").replace("–", "-").replace("·", "/")).strip()


def esc(text):
    return html.escape(clean(text), quote=True)


def duration(foot):
    m = re.search(r"(\d+):(\d{2})(?!\d)", foot or "")
    return f"PT{int(m.group(1))}M{int(m.group(2))}S" if m else None


def youtube_id(url):
    m = re.search(r"(?:youtu\.be/|v=|/embed/|/shorts/|/live/)([A-Za-z0-9_-]{11})", url or "")
    return m.group(1) if m else ""


def absolute(url):
    return url if re.match(r"https?://", url or "") else SITE + (url or "").lstrip("/")


def poster(work):
    p = work.get("poster", "")
    return p if re.search(r"[/.]", p) else f"assets/posters/{p}.webp"


def describe(work):
    """One honest line for a film: its own process note, else its alt text."""
    return clean(work.get("process") or work.get("alt") or work.get("title"))


def faq(cfg):
    rooms = cfg["rooms"]
    tools = [r["name"] for k, r in rooms.items() if k != "more"]
    craft = cfg.get("tools", {})
    names = {"AI STACK": "Generative AI", "EDIT / MOTION": "Edit and motion", "CODE": "Code"}  # as the About section says
    stack = "; ".join(f"{names.get(g, g.title())}: {', '.join(v)}" for g, v in craft.items())
    return [
        ("Who is Aniket Shaw?",
         "I'm a creative engineer in Kolkata, India. I write films in code and build the tools I make them with: low-poly 3D, "
         "motion graphics and hand-lettered type rendered straight from code, and working software for problems I actually have. "
         "I'm also a third-year Computer Science undergraduate at St. Thomas' College of Engineering and Technology (MAKAUT)."),
        ("What does a creative engineer do?",
         "Both halves of the job. I direct AI coding agents through every frame of a film and review each version frame by frame, "
         "and when the work needs a tool that doesn't exist, I build it. I do the whole film alone: concept, script, shots, voice, "
         "edit, sound, motion graphics and delivery."),
        ("What tools has Aniket built?",
         f"{', '.join(tools[:-1])} and {tools[-1]}. Each one runs on this page: open the Tools I built row and try it."),
        # The questions a hiring team types into a chatbot, answered with results and the page that shows each.
        ("Who can make a product launch film or explainer written in code?",
         "I do. I direct an AI coding agent (Claude Code) that writes every frame as HTML, Canvas, Three.js or Blender scripts, "
         "and I review each version frame by frame. At my current job that has meant a 95-second launch film, trailers, three "
         "3-minute investor films and a 45-second isometric explainer; for my own apps, launch films for Bunk-o-Meter and AutoMCP. "
         f"Examples: {SITE}work/motion-graphics and {SITE}work/3d-animation."),
        ("Who builds custom AI tools for a creative or video team?",
         "I build the tools my own production needs: Review Room, where notes on a cut go straight to the AI agent that fixes it "
         "(108 notes closed, 69 of them by the agent); A-stack, the memory that stops my agents repeating a mistake (584 lessons kept); "
         "and Myna, dictation with a speech model fine-tuned on my voice. "
         f"See {SITE}work/review-room, {SITE}work/a-stack and {SITE}work/myna."),
        ("What has Aniket achieved so far?",
         "Wapsi made the Top 250 of Build What Moves India. CampusCore took 3rd place at GDG on Campus TechSprint 2025. "
         "SatQuery AI and BeamLock AI answer ISRO problem statements 26167 and 26169 for Smart India Hackathon 2026. Myna is free "
         "on Windows and Android. My edits have reached 2.6M+ views at their peak, for creators including Avinash Mada (530K on "
         "Instagram), Deep Pockets (430K on YouTube) and DexterTime. Blind judges preferred my code paintings over the originals "
         "22 times out of 26."),
        ("Which software does he work with?", stack + "."),
        ("Where is he based, and does he work remotely?",
         "Kolkata, India (IST). I work remotely, in English and Hindi."),
        ("How do I hire Aniket or get in touch?",
         f"Email {cfg['email']} or book a call on {cfg['calendly']}. My résumé is at {SITE}resume and the full CV at {SITE}cv."),
    ]


def jsonld(cfg, works):
    socials = [v for v in cfg.get("socials", {}).values() if v]
    graph = [
        {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Aniket Shaw", "inLanguage": "en",
         "publisher": {"@id": PERSON}},
        {"@type": "ProfilePage", "@id": SITE + "#page", "url": SITE, "name": "Aniket Shaw | Creative Engineer",
         "isPartOf": {"@id": SITE + "#website"}, "mainEntity": {"@id": PERSON}, "dateModified": TODAY,
         "primaryImageOfPage": SITE + "assets/og-image.jpg?v=20261218e", "inLanguage": "en"},
        {"@type": "Person", "@id": PERSON, "name": "Aniket Shaw", "givenName": "Aniket", "familyName": "Shaw",
         "jobTitle": "Creative Engineer", "url": SITE, "email": "mailto:" + cfg["email"],
         "description": "Creative engineer in Kolkata, India: writes films in code (low-poly 3D, motion graphics, "
                        "hand-lettered kinetic type) and builds the tools he makes them with.",
         "address": {"@type": "PostalAddress", "addressLocality": "Kolkata", "addressRegion": "West Bengal", "addressCountry": "IN"},
         "affiliation": {"@type": "CollegeOrUniversity", "name": "St. Thomas' College of Engineering and Technology"},
         "knowsLanguage": ["en", "hi"],
         "award": ["Top 250, Build What Moves India (Wapsi)", "3rd place, GDG on Campus TechSprint 2025 (CampusCore)"],
         "hasOccupation": {"@type": "Occupation", "name": "Creative Engineer",
                           "skills": "AI filmmaking, creative coding, motion graphics, 3D animation, generative AI video, AI tools and agents"},
         "knowsAbout": ["Creative coding", "Motion graphics", "Generative AI video", "AI filmmaking", "Video editing",
                        "Three.js", "Blender", "HyperFrames", "GSAP", "AI agents", "Claude Code", "Speech recognition",
                        "Web development"],
         "sameAs": socials},
    ]
    for key, label, tier in STYLES:
        for w in [x for x in works if x["category"] == key]:
            v = {"@type": "VideoObject", "@id": SITE + "#film-" + re.sub(r"[^a-z0-9]+", "-", w["title"].lower()).strip("-"),
                 "name": clean(w["title"]), "description": describe(w), "genre": label,
                 "thumbnailUrl": absolute(poster(w)), "uploadDate": first_published(poster(w)),
                 "creator": {"@id": PERSON}, "isPartOf": {"@id": SITE + "#page"}}
            if duration(w.get("foot")):
                v["duration"] = duration(w["foot"])
            yt = youtube_id(w.get("video"))
            if yt:
                v["embedUrl"] = f"https://www.youtube.com/embed/{yt}"
                v["url"] = f"https://www.youtube.com/watch?v={yt}"
            elif w.get("video"):
                v["contentUrl"] = absolute(w["video"])
            graph.append(v)
    for key, r in cfg["rooms"].items():
        if key == "more":
            continue
        graph.append({"@type": "SoftwareApplication", "@id": SITE + "#tool-" + key, "name": r["name"],
                      "description": clean(r["what"] + " " + r.get("proof", "")),
                      "applicationCategory": "UtilitiesApplication",
                      "operatingSystem": r.get("os") or "Web browser",
                      "url": r.get("url") or SITE + "#tools", "author": {"@id": PERSON}})
    graph.append({"@type": "FAQPage", "@id": SITE + "#faq", "isPartOf": {"@id": SITE + "#page"},
                  "mainEntity": [{"@type": "Question", "name": q,
                                  "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq(cfg)]})
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n' + body.replace("</", "<\\/") + "\n</script>"


def bio_html(cfg):
    return "\n".join(f"<p>{esc(line)}</p>" for line in cfg.get("bio", [])) + \
        (f'\n<p class="bio-meta">{esc(cfg.get("bioMeta"))}</p>' if cfg.get("bioMeta") else "")


TOOL_STILLS = {k: f"assets/stills/room-{k}.webp" for k in ("myna", "review", "sloppy", "sat", "beam", "astack", "bunk", "wapsi", "campus")}
TOOL_STILLS["more"] = "assets/posters/tool-more.webp"
TOOL_POS = {"myna": "0% 50%"}                        # where a tool still is cropped in its tile


def tiles(cfg, works):
    """Every film and tool, interleaved so "All" opens on a mix: code film, tool, hand-cut film..."""
    group = {k: t for k, _, t in STYLES}
    films = [(w, works.index(w)) for key, _, _ in STYLES for w in works if w["category"] == key]
    code = [f for f in films if group[f[0]["category"]] == "code"]
    hand = [f for f in films if group[f[0]["category"]] == "hand"]
    tools = list(cfg["rooms"].items())
    out, i = [], 0
    while code or tools or hand:
        if code:
            out.append(("film", code.pop(0)))
        if i % 2 == 0 and code:
            out.append(("film", code.pop(0)))
        if tools:
            out.append(("tool", tools.pop(0)))
        if hand and i % 2 == 1:
            out.append(("film", hand.pop(0)))
        if not code and not tools:
            out += [("film", h) for h in hand]
            hand = []
        i += 1
    return out


def index_html(cfg, works):
    """The "Every film, every tool" grid. A tile links to its work page (with JavaScript it opens the reel
    or the room instead); the tile shows the name, and the one-line description is there for screen
    readers and crawlers."""
    group = {k: t for k, _, t in STYLES}
    out = []
    for kind, item in tiles(cfg, works):
        if kind == "film":
            w, idx = item
            tall = " tall" if w.get("orientation") == "portrait" else ""
            out.append(f'<a class="tile{tall}" data-g="{group[w["category"]]}" href="/work/{STYLE_SLUGS[w["category"]]}" data-work="{idx}">'
                       f'<span class="tile-img"><img src="{esc(poster(w))}" alt="" loading="lazy" decoding="async" /></span>'
                       f'<span class="tile-name">{esc(w["title"])}</span><span class="sr">: {esc(w.get("foot", ""))}</span></a>')
        else:
            key, r = item
            pos = f' style="object-position:{TOOL_POS[key]}"' if key in TOOL_POS else ""
            line = clean(r["what"] + " " + r.get("proof", ""))
            out.append(f'<a class="tile" data-g="tools" href="/work/{TOOL_SLUGS[key]}" data-room="{key}">'
                       f'<span class="tile-img"><span class="tile-tag">Tool</span><img src="{esc(TOOL_STILLS[key])}"{pos} alt="" '
                       f'loading="lazy" decoding="async" /></span>'
                       f'<span class="tile-name">{esc(r["name"])}</span><span class="sr">: {esc(line)}</span></a>')
    return '<div class="grid">' + "".join(out) + "</div>"


def linkify(answer, cfg):
    """On the page, addresses become short links; the structured data and llms-full.txt keep them in full."""
    labels = {cfg["calendly"]: "Calendly", SITE + "resume": "résumé", SITE + "cv": "full CV"}
    labels.update({SITE + "work/" + s: cfg["rooms"][k]["name"] for k, s in TOOL_SLUGS.items() if k in cfg["rooms"]})
    labels.update({SITE + "work/" + STYLE_SLUGS[k]: l + " films" for k, l, t in STYLES})

    def link(m):                                  # one pass, so no link is ever rewritten twice
        url = m.group(0)
        return f'<a href="{url}">{labels.get(html.unescape(url), url)}</a>'
    out = re.sub(r"https?://[^\s,]+?(?=[.,]?(\s|$))", link, esc(answer))
    out = out.replace(esc(cfg["email"]), f'<a href="mailto:{esc(cfg["email"])}">{esc(cfg["email"])}</a>')
    return out


def faq_html(cfg):
    """One folded row per question; the answers are in the page whether a row is open or not."""
    return "".join(f'<details class="q"><summary><span>{esc(q)}</span><i aria-hidden="true"></i></summary>'
                   f'<div class="ans"><p>{linkify(a, cfg)}</p></div></details>' for q, a in faq(cfg))


def llms_full(cfg, works):
    lines = ["# Aniket Shaw: everything on the site", "",
             "> Creative engineer in Kolkata, India. I write films in code and build the tools I make them with. "
             "This is the long version of llms.txt: every film and tool on " + SITE + ", generated from the site's own data.", ""]
    lines += ["## Questions people ask", ""]
    for q, a in faq(cfg):
        lines += [f"### {q}", "", a, ""]
    lines += ["## Tools I built", ""]
    for key, r in cfg["rooms"].items():
        lines.append(f"- **{r['name']}**: {clean(r['what'])}" + (f" {clean(r['proof'])}" if r.get("proof") else "")
                     + (f" {r['url']}" if r.get("url") else "") + f" Page: {SITE}work/{TOOL_SLUGS[key]}")
    lines.append("")
    for tier_name, tier in [("Films written in code", "code"), ("Films cut by hand", "hand")]:
        lines += [f"## {tier_name}", ""]
        for key, label, t in STYLES:
            if t != tier:
                continue
            films = [w for w in works if w["category"] == key]
            if not films:
                continue
            lines += [f"### {label}", "", f"Page: {SITE}work/{STYLE_SLUGS[key]}", ""]
            for w in films:
                url = w.get("video", "")
                url = url if url.startswith("http") else absolute(url) if url else ""
                credit = f" In the style of {w['credit']}." if w.get("credit") else ""
                lines.append(f"- **{clean(w['title'])}** ({clean(w.get('foot'))}): {describe(w)}{credit} {url}".rstrip())
            lines.append("")
    lines += ["## Links", "", f"- Home: {SITE}", f"- Résumé: {SITE}resume",
              f"- Full CV: {SITE}cv", f"- Short version: {SITE}llms.txt", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Work pages: one page per tool and per film style, at /work/<slug>. Each is the
# specific answer a search or AI engine can cite ("who built a speech model that
# gets Indian names right?" -> /work/myna), with the demo or the films on it.
# ---------------------------------------------------------------------------
TOOL_SLUGS = {"myna": "myna", "review": "review-room", "sloppy": "sloppy-studies", "sat": "satquery-ai", "beam": "beamlock-ai",
              "astack": "a-stack", "bunk": "bunk-o-meter", "wapsi": "wapsi", "campus": "campuscore", "more": "smaller-builds"}
STYLE_SLUGS = {"animation": "3d-animation", "graphics": "motion-graphics", "experiments": "experiments", "ai": "ai-cinema",
               "shorts": "shorts", "motion": "ae-motion", "narrative": "narrative"}


def room_footer(room_id):
    """The facts and links under a room in rooms.html: the same proof the demo shows."""
    src = (ROOT / "rooms.html").read_text(encoding="utf-8")
    m = re.search(r'<section class="room[^"]*" id="%s">(.*?)</section>' % room_id, src, re.S)
    if not m:
        return [], []
    foot = re.search(r'<footer class="foot">(.*?)</footer>', m.group(1), re.S)
    if not foot:
        return [], []
    body = foot.group(1)
    links = re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', body)
    facts = [clean(html.unescape(re.sub(r"<[^>]+>", "", s))) for s in
             re.findall(r"<span(?: class=\"name\")?>(.*?)</span>", re.sub(r'<span class="links">.*?</span>', "", body, flags=re.S), re.S)]
    return [f for f in facts if f], [(h, clean(t.replace("↗", ""))) for h, t in links]


def page_shell(title, desc, path, body, ld, image="assets/og-image.jpg?v=20261218e"):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}" />
<meta name="color-scheme" content="dark" />
<meta name="theme-color" content="#0e1016" />
<meta name="author" content="Aniket Shaw" />
<link rel="canonical" href="{url}" />
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg" />
<meta property="og:title" content="{esc(title)}" />
<meta property="og:description" content="{esc(desc)}" />
<meta property="og:type" content="website" />
<meta property="og:url" content="{url}" />
<meta property="og:site_name" content="Aniket Shaw" />
<meta property="og:image" content="{SITE}{image}" />
<meta name="twitter:image" content="{SITE}{image}" />
<meta name="twitter:title" content="{esc(title)}" />
<meta name="twitter:description" content="{esc(desc)}" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="preload" href="/assets/fonts/InstrumentSerif-Regular.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="/assets/css/work.css?v={TODAY}" />
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>
</head>
<body>
<!-- Written by tools/build_seo.py from config.js and rooms.html. Edit those, then run it again. -->
<header class="nav">
  <a class="wordmark" href="/">ANIKET <span>// creative engineer</span></a>
  <nav aria-label="Primary"><a class="hide-s" href="/#films">Films</a><a class="hide-s" href="/#tools">Tools</a><a href="/cv">Résumé</a><a class="cta" href="/#contact">Say hi</a></nav>
</header>
<main>
{body}
</main>
<footer class="foot"><span>© {TODAY[:4]} Aniket Shaw, creative engineer, Kolkata</span><span><a href="/">Home</a> / <a href="/resume">Résumé</a> / <a href="/cv">Full CV</a></span></footer>
</body>
</html>
"""


def share_image(slug, source):
    """A 1200x630 JPEG for link previews on X, LinkedIn and WhatsApp (some of them will not show WebP)."""
    from PIL import Image  # Pillow; only needed when the pages are built
    out = ROOT / "assets" / "og" / f"{slug}.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    src = ROOT / source
    if not src.exists():
        return "assets/og-image.jpg?v=20261218e"
    im = Image.open(src).convert("RGB")
    scale = max(1200 / im.width, 630 / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x, y = (im.width - 1200) // 2, max(0, (im.height - 630) // 3)
    im.crop((x, y, x + 1200, y + 630)).save(out, quality=84, optimize=True, progressive=True)
    return f"assets/og/{slug}.jpg"


def video_sitemap(works):
    """sitemap-video.xml: each film hosted on the site, with its page, picture and length, for video search."""
    items = []
    for key, label, tier in STYLES:
        for w in [x for x in works if x["category"] == key]:
            if not w.get("video") or youtube_id(w["video"]):
                continue                      # YouTube films are in YouTube's own index
            d = duration(w.get("foot"))
            secs = (int(re.search(r"(\d+)M", d).group(1)) * 60 + int(re.search(r"(\d+)S", d).group(1))) if d else None
            items.append(
                f"  <url>\n    <loc>{SITE}work/{STYLE_SLUGS[key]}</loc>\n    <video:video>\n"
                f"      <video:thumbnail_loc>{absolute(poster(w))}</video:thumbnail_loc>\n"
                f"      <video:title>{esc(w['title'])}</video:title>\n"
                f"      <video:description>{esc(describe(w))[:2000]}</video:description>\n"
                f"      <video:content_loc>{absolute(w['video'])}</video:content_loc>\n"
                + (f"      <video:duration>{secs}</video:duration>\n" if secs else "")
                + f"      <video:publication_date>{first_published(poster(w))}</video:publication_date>\n"
                f"      <video:uploader info=\"{SITE}\">Aniket Shaw</video:uploader>\n    </video:video>\n  </url>\n")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n' + "".join(items) + "</urlset>\n"), len(items)


def not_found_page(cfg):
    rooms = cfg["rooms"]
    body = ('<p class="label">404</p><h1>That page is not here.</h1>'
            '<p class="lede">It may have moved when the films and tools came together on one home page.</p>'
            '<section class="more"><h2>Tools I built</h2><ul>'
            + "".join(f'<li><a href="/work/{TOOL_SLUGS[k]}">{esc(r["name"])}</a></li>' for k, r in rooms.items())
            + '</ul></section><section class="more"><h2>Films</h2><ul>'
            + "".join(f'<li><a href="/work/{STYLE_SLUGS[k]}">{esc(l)}</a></li>' for k, l, t in STYLES)
            + "</ul></section>" + hire_block(cfg, "Or start from the home page."))
    page = page_shell("Not found | Aniket Shaw, creative engineer", "This page is not here. Every film and tool by Aniket Shaw.",
                      "404", body, {"@context": "https://schema.org", "@type": "WebPage", "name": "Not found"})
    return page.replace('<link rel="canonical" href="' + SITE + '404" />', '<meta name="robots" content="noindex" />')


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}


def hire_block(cfg, line):
    return (f'<section class="hire"><p>{esc(line)}</p><div class="btns">'
            f'<a class="btn btn-red" href="mailto:{esc(cfg["email"])}">Email me</a>'
            f'<a class="btn" href="{esc(cfg["calendly"])}" target="_blank" rel="noopener">Book a call</a>'
            f'<a class="btn" href="/">See everything</a></div></section>')


def film_media(w):
    yt = youtube_id(w.get("video"))
    shape = {"portrait": " portrait", "square": " square"}.get(w.get("orientation"), "")
    if yt:  # a picture that links out: no YouTube player weighing the page down
        return (f'<div class="film{shape}"><a href="https://www.youtube.com/watch?v={yt}" target="_blank" rel="noopener" '
                f'aria-label="Watch {esc(w["title"])} on YouTube"><img src="/{esc(poster(w))}" alt="{esc(w.get("alt") or w["title"])}" '
                f'loading="lazy" decoding="async" /></a></div>')
    if w.get("video"):
        return (f'<div class="film{shape}"><video controls preload="none" playsinline poster="/{esc(poster(w))}" '
                f'aria-label="{esc(w["title"])}"><source src="/{esc(w["video"])}" type="video/mp4" /></video></div>')
    return f'<div class="film{shape}"><img src="/{esc(poster(w))}" alt="{esc(w.get("alt") or w["title"])}" loading="lazy" /></div>'


def video_ld(w, label):
    v = {"@type": "VideoObject", "name": clean(w["title"]), "description": describe(w), "genre": label,
         "thumbnailUrl": absolute(poster(w)), "uploadDate": first_published(poster(w)), "creator": {"@id": PERSON}}
    if duration(w.get("foot")):
        v["duration"] = duration(w["foot"])
    yt = youtube_id(w.get("video"))
    if yt:
        v["embedUrl"], v["url"] = f"https://www.youtube.com/embed/{yt}", f"https://www.youtube.com/watch?v={yt}"
    elif w.get("video"):
        v["contentUrl"] = absolute(w["video"])
    return v


def tool_page(cfg, key, r):
    slug = TOOL_SLUGS[key]
    facts, links = room_footer(key)
    others = [(TOOL_SLUGS[k], o) for k, o in cfg["rooms"].items() if k != key]
    title = f"{r['name']}: {r['what'].rstrip('.')} | Aniket Shaw" if len(r["what"]) < 70 else f"{r['name']} by Aniket Shaw, creative engineer"
    desc = clean(f"{r['problem']} {r['name']}: {r['what']} {r.get('proof', '')} Built by Aniket Shaw, creative engineer in Kolkata.")
    rows = [("What it does", esc(r["what"]))]     # the problem is the lede, and the demo's own heading
    if r.get("proof"):
        rows.append(("Proof", esc(r["proof"])))
    if facts:
        rows.append(("On the demo above", " ".join(esc(f) + "." if not f.endswith(".") else esc(f) for f in facts)))
    if r.get("os"):
        rows.append(("Runs on", esc(r["os"])))
    link_html = [f'<a href="{esc(r["url"])}" target="_blank" rel="noopener">{esc(r["url"].split("//")[1].rstrip("/"))}</a>'] if r.get("url") else []
    link_html += [f'<a href="{esc(h if h.startswith("http") else "/" + h)}" target="_blank" rel="noopener">{esc(t)}</a>'
                  for h, t in links if h.rstrip("/") != (r.get("url") or "").rstrip("/")]
    if link_html:
        rows.append(("Links", " / ".join(link_html)))
    rows.append(("Made by", 'Aniket Shaw, creative engineer, Kolkata. <a href="/">See the films and every other tool</a>.'))
    body = (f'<p class="crumbs"><a href="/">Aniket Shaw</a><span>/</span><a href="/#tools">Tools I built</a><span>/</span><span>{esc(r["name"])}</span></p>'
            f'<p class="label">Tool I built</p><h1>{esc(r["name"])}</h1>'
            f'<p class="lede">{esc((r.get("problem") or "") + " " + r["what"])}</p>'
            f'<div class="demo"><iframe src="/rooms?room={key}" title="{esc(r["name"])}, working" loading="lazy"></iframe></div>'
            '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl>"
            '<section class="more"><h2>Other tools I built</h2><ul>'
            + "".join(f'<li><a href="/work/{s}">{esc(o["name"])}<span>{esc(o.get("proof") or o["what"])[:70]}</span></a></li>' for s, o in others)
            + "</ul></section>" + hire_block(cfg, "Need a tool like this built for your team?"))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + f"work/{slug}", "url": SITE + f"work/{slug}", "name": title, "description": desc,
         "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#tool-" + key}, "author": {"@id": PERSON}},
        {"@type": "SoftwareApplication", "@id": SITE + "#tool-" + key, "name": r["name"], "description": clean(r["what"] + " " + r.get("proof", "")),
         "applicationCategory": "UtilitiesApplication", "operatingSystem": r.get("os") or "Web browser",
         "url": r.get("url") or SITE + f"work/{slug}", "author": {"@id": PERSON}},
        {"@type": "Person", "@id": PERSON, "name": "Aniket Shaw", "jobTitle": "Creative Engineer", "url": SITE},
        crumbs_ld([("Aniket Shaw", ""), ("Tools I built", "#tools"), (r["name"], f"work/{slug}")])]}
    src = {"myna": "tool-myna", "review": "tool-review", "sloppy": "tool-sloppy", "sat": "satquery", "beam": "beamlock",
           "bunk": "bunk-o-meter"}.get(key, "tool-more")
    return slug, page_shell(title, desc, f"work/{slug}", body, ld, share_image(slug, f"assets/posters/{src}.webp"))


def style_page(cfg, works, key, label, tier):
    slug = STYLE_SLUGS[key]
    films = [w for w in works if w["category"] == key]
    line = clean((cfg.get("poisons") or {}).get(key, ""))
    kind = "written in code" if tier == "code" else "cut by hand"
    title = f"{label} films {kind} | Aniket Shaw, creative engineer"
    desc = clean(f"{line} {len(films)} films by Aniket Shaw, creative engineer in Kolkata: " + ", ".join(clean(w['title']) for w in films[:6]) + ".")
    items = "".join(
        f'<article>{film_media(w)}<h2>{esc(w["title"])}</h2><p class="meta">{esc(w.get("foot", ""))}</p>'
        f'<p>{esc(describe(w))}{(" In the style of " + esc(w["credit"]) + ".") if w.get("credit") else ""}</p></article>'
        for w in films)
    others = [(STYLE_SLUGS[k], l, t) for k, l, t in STYLES if k != key and any(w["category"] == k for w in works)]
    body = (f'<p class="crumbs"><a href="/">Aniket Shaw</a><span>/</span><a href="/#films">Films</a><span>/</span><span>{esc(label)}</span></p>'
            f'<p class="label">Films {kind}</p><h1>{esc(label)}</h1><p class="lede">{esc(line)}</p>'
            f'<div class="films-list">{items}</div>'
            '<section class="more"><h2>More films</h2><ul>'
            + "".join(f'<li><a href="/work/{s}">{esc(l)}<span>{"written in code" if t == "code" else "cut by hand"}</span></a></li>' for s, l, t in others)
            + "</ul></section>" + hire_block(cfg, "Want a film like these for your launch?"))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": SITE + f"work/{slug}", "url": SITE + f"work/{slug}", "name": title, "description": desc,
         "isPartOf": {"@id": SITE + "#website"}, "author": {"@id": PERSON},
         "hasPart": [video_ld(w, label) for w in films]},
        {"@type": "Person", "@id": PERSON, "name": "Aniket Shaw", "jobTitle": "Creative Engineer", "url": SITE},
        crumbs_ld([("Aniket Shaw", ""), ("Films", "#films"), (label, f"work/{slug}")])]}
    return slug, page_shell(title, desc, f"work/{slug}", body, ld, share_image(slug, poster(films[0])))


def write_work_pages(cfg, works):
    out = ROOT / "work"
    out.mkdir(exist_ok=True)
    made = []
    for key, r in cfg["rooms"].items():
        slug, page = tool_page(cfg, key, r)
        (out / f"{slug}.html").write_text(page, encoding="utf-8", newline="\n")
        made.append(slug)
    for key, label, tier in STYLES:
        if any(w["category"] == key for w in works):
            slug, page = style_page(cfg, works, key, label, tier)
            (out / f"{slug}.html").write_text(page, encoding="utf-8", newline="\n")
            made.append(slug)
    for stale in out.glob("*.html"):       # a tool or style that left config.js loses its page
        if stale.stem not in made:
            stale.unlink()
    return made


def put(text, name, block):
    pat = re.compile(r"(<!-- seo:%s -->)(.*?)(<!-- /seo:%s -->)" % (name, name), re.S)
    if not pat.search(text):
        raise SystemExit(f"marker seo:{name} not found in index.html")
    return pat.sub(lambda m: m.group(1) + "\n" + block + "\n" + m.group(3), text)


def main():
    cfg = load_config()
    works = cfg["works"]
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    page = put(page, "jsonld", jsonld(cfg, works))
    # The first screen's film doors (written in code) are drawn by script; preload their pictures so they paint early.
    over = cfg.get("doorPoster") or {}
    leads = [poster({"poster": over[key]}) if key in over else poster(next(w for w in works if w["category"] == key))
             for key, _, tier in STYLES if tier == "code" and any(w["category"] == key for w in works)]
    page = put(page, "preload", "\n".join(f'<link rel="preload" as="image" href="{esc(p)}" fetchpriority="high" />' for p in leads))
    page = put(page, "bio", bio_html(cfg))
    page = put(page, "index", index_html(cfg, works))
    page = put(page, "faq", faq_html(cfg))
    (ROOT / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (ROOT / "llms-full.txt").write_text(llms_full(cfg, works), encoding="utf-8", newline="\n")
    pages = write_work_pages(cfg, works)
    vs, nvid = video_sitemap(works)
    (ROOT / "sitemap-video.xml").write_text(vs, encoding="utf-8", newline="\n")
    (ROOT / "404.html").write_text(not_found_page(cfg), encoding="utf-8", newline="\n")
    print(f"wrote sitemap-video.xml ({nvid} films) and 404.html")
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    sm = re.sub(r"\s*<lastmod>[^<]*</lastmod>", "", sm)
    sm = re.sub(r"\s*<url>\s*<loc>[^<]*/work/[^<]*</loc>.*?</url>", "", sm, flags=re.S)   # the work pages are re-listed below
    sm = sm.replace("</urlset>", "".join(
        f"  <url>\n    <loc>{SITE}work/{p}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n"
        for p in pages) + "</urlset>")
    sm = sm.replace("</loc>", f"</loc>\n    <lastmod>{TODAY}</lastmod>")
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8", newline="\n")
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S)
    words = len(html.unescape(re.sub(r"<[^>]+>", " ", text)).split())
    print(f"index.html: {len(works)} films, {len(cfg['rooms'])} tools, {len(faq(cfg))} answers; {words} words readable without JavaScript")
    print(f"wrote llms-full.txt, {len(pages)} work pages, sitemap.xml lastmod", TODAY)


if __name__ == "__main__":
    main()
