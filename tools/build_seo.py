"""Bake the home page's content into its HTML, for search engines and AI answer engines.

    python tools/build_seo.py

The home page draws its doors, bio and lists with JavaScript from config.js, and most
crawlers (and every AI answer engine) read the page without running it. This script
reads config.js and writes, between marker comments in index.html:

  seo:jsonld  structured data (schema.org): the person, the site, every film as a
              VideoObject, every tool as a SoftwareApplication, and the Q&A
  seo:bio     the About text, so it is in the page before any script runs
  seo:index   "Every film, every tool": the full list, visible, with links
  seo:faq     "Questions people ask": short answers in first person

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
        ("Which software does he work with?", stack + "."),
        ("Where is he based, and does he work remotely?",
         "Kolkata, India (IST). I work remotely, in English and Hindi."),
        ("How do I hire Aniket or get in touch?",
         f"Email {cfg['email']} or book a call on {cfg['calendly']}. My résumés: {SITE}resume (films), "
         f"{SITE}resume-coding (builder) and {SITE}cv (full CV)."),
    ]


def jsonld(cfg, works):
    socials = [v for v in cfg.get("socials", {}).values() if v]
    graph = [
        {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Aniket Shaw", "inLanguage": "en",
         "publisher": {"@id": PERSON}},
        {"@type": "ProfilePage", "@id": SITE + "#page", "url": SITE, "name": "Aniket Shaw | Creative Engineer",
         "isPartOf": {"@id": SITE + "#website"}, "mainEntity": {"@id": PERSON}, "dateModified": TODAY,
         "primaryImageOfPage": SITE + "assets/og-image.jpg", "inLanguage": "en"},
        {"@type": "Person", "@id": PERSON, "name": "Aniket Shaw", "givenName": "Aniket", "familyName": "Shaw",
         "jobTitle": "Creative Engineer", "url": SITE, "email": "mailto:" + cfg["email"],
         "description": "Creative engineer in Kolkata, India: writes films in code (low-poly 3D, motion graphics, "
                        "hand-lettered kinetic type) and builds the tools he makes them with.",
         "address": {"@type": "PostalAddress", "addressLocality": "Kolkata", "addressRegion": "West Bengal", "addressCountry": "IN"},
         "affiliation": {"@type": "CollegeOrUniversity", "name": "St. Thomas' College of Engineering and Technology"},
         "knowsLanguage": ["en", "hi"],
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


def index_html(cfg, works):
    def film_items(tier):
        out = []
        for key, label, t in STYLES:
            if t != tier:
                continue
            films = [w for w in works if w["category"] == key]
            if not films:
                continue
            items = []
            for w in films:
                idx = works.index(w)
                href = w.get("video") or "#films"
                items.append(f'<li><a href="{esc(href)}" data-work="{idx}"><b>{esc(w["title"])}</b>'
                             f'<span class="meta">{esc(w.get("foot", ""))}</span></a></li>')
            out.append(f'<li class="index-style"><h4>{esc(label)}</h4><ul>' + "".join(items) + "</ul></li>")
        return "".join(out)

    tools = []
    for key, r in cfg["rooms"].items():
        link = (f' <a class="out" href="{esc(r["url"])}" target="_blank" rel="noopener">{esc(r["url"].split("//")[1].rstrip("/"))} ↗</a>'
                if r.get("url") else "")
        tools.append(f'<li><a href="#tools" data-room="{key}"><b>{esc(r["name"])}</b></a>'
                     f'<p>{esc(r["what"])}</p>'
                     + (f'<span class="meta">{esc(r["proof"])}</span>' if r.get("proof") else "") + link + "</li>")
    return ('<div class="index-grid">'
            f'<div class="index-col"><h3>Films written in code</h3><ul class="index-list">{film_items("code")}</ul></div>'
            f'<div class="index-col"><h3>Tools I built</h3><ul class="index-list tools">{"".join(tools)}</ul></div>'
            f'<div class="index-col"><h3>Cut by hand</h3><ul class="index-list">{film_items("hand")}</ul></div>'
            "</div>")


def linkify(answer, cfg):
    """On the page, addresses become short links; the structured data and llms-full.txt keep them in full."""
    labels = {cfg["calendly"]: "Calendly", SITE + "resume-coding": "builder résumé", SITE + "resume": "film résumé", SITE + "cv": "full CV"}

    def link(m):                                  # one pass, so no link is ever rewritten twice
        url = m.group(0)
        return f'<a href="{url}">{labels.get(html.unescape(url), url)}</a>'
    out = re.sub(r"https?://[^\s,]+?(?=[.,]?(\s|$))", link, esc(answer))
    out = out.replace(esc(cfg["email"]), f'<a href="mailto:{esc(cfg["email"])}">{esc(cfg["email"])}</a>')
    return out.replace(" (films)", "").replace(" (builder)", "").replace(" (full CV)", "")


def faq_html(cfg):
    return '<dl class="faq-list">' + "".join(f"<div><dt>{esc(q)}</dt><dd>{linkify(a, cfg)}</dd></div>" for q, a in faq(cfg)) + "</dl>"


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
                     + (f" {r['url']}" if r.get("url") else " Runs on the home page."))
    lines.append("")
    for tier_name, tier in [("Films written in code", "code"), ("Films cut by hand", "hand")]:
        lines += [f"## {tier_name}", ""]
        for key, label, t in STYLES:
            if t != tier:
                continue
            films = [w for w in works if w["category"] == key]
            if not films:
                continue
            lines += [f"### {label}", ""]
            for w in films:
                url = w.get("video", "")
                url = url if url.startswith("http") else absolute(url) if url else ""
                credit = f" In the style of {w['credit']}." if w.get("credit") else ""
                lines.append(f"- **{clean(w['title'])}** ({clean(w.get('foot'))}): {describe(w)}{credit} {url}".rstrip())
            lines.append("")
    lines += ["## Links", "", f"- Home: {SITE}", f"- Film résumé: {SITE}resume", f"- Builder résumé: {SITE}resume-coding",
              f"- Full CV: {SITE}cv", f"- Short version: {SITE}llms.txt", ""]
    return "\n".join(lines)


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
    # The first screen's big pictures (the open films row) are drawn by script; preload them so they paint early.
    leads = [next(w for w in works if w["category"] == key) for key, _, tier in STYLES
             if tier == "code" and any(w["category"] == key for w in works)]
    page = put(page, "preload", "\n".join(f'<link rel="preload" as="image" href="{esc(poster(w))}" fetchpriority="high" />' for w in leads))
    page = put(page, "bio", bio_html(cfg))
    page = put(page, "index", index_html(cfg, works))
    page = put(page, "faq", faq_html(cfg))
    (ROOT / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (ROOT / "llms-full.txt").write_text(llms_full(cfg, works), encoding="utf-8", newline="\n")
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    sm = re.sub(r"\s*<lastmod>[^<]*</lastmod>", "", sm)
    sm = sm.replace("</loc>", f"</loc>\n    <lastmod>{TODAY}</lastmod>")
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8", newline="\n")
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S)
    words = len(html.unescape(re.sub(r"<[^>]+>", " ", text)).split())
    print(f"index.html: {len(works)} films, {len(cfg['rooms'])} tools, {len(faq(cfg))} answers; {words} words readable without JavaScript")
    print("wrote llms-full.txt, sitemap.xml lastmod", TODAY)


if __name__ == "__main__":
    main()
