"""Drive the home page in a headless browser and save stills of what it did.

    python tools/home_check.py                      # local: python tools/serve.py first
    python tools/home_check.py https://aniket748-portfolio.vercel.app

Desktop (1440x900) and phone (390x844), muted:
  - the first screen: three rows of doors, all on screen on desktop with door sizes that never change on scroll;
    on the phone, three tabs that switch the one swipe rail, and rails that really swipe sideways
  - the phone's "Email me / Book a call" bar: hidden on the first screen, shown once it has gone, never on desktop
  - "Every film, every tool": the filter and "Show all"; a question opening
  - a film door and a grid tile opening the reel (Escape closes), a story card opening its room
  - every tool door opening its room, the room tabs showing the right room, Escape and Back closing it
  - the old /#tools and /#films links landing on the right row; no page errors; no sideways scroll on the phone
  - on the phone: page length in screens, and scroll smoothness with the CPU slowed 4x (frame times while
    the page scrolls 60px every 16ms)
Stills go to mockups/home-check/.
"""
import pathlib
import statistics
import sys

from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8123").rstrip("/")
OUT = pathlib.Path(__file__).resolve().parents[1] / "mockups" / "home-check"
OUT.mkdir(parents=True, exist_ok=True)
fails = []


def check(ok, what):
    print(("  ok   " if ok else "  FAIL ") + what)
    if not ok:
        fails.append(what)


ROOM_SHOWN = """() => { const d = document.getElementById('roomFrame').contentDocument;
    return [...d.querySelectorAll('.room')].filter(s => getComputedStyle(s).display !== 'none').map(s => s.id); }"""
VISIBLE = "(el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; }"


def frame_times(pg):
    """Frame times (ms) while the page scrolls 60px every 16ms from top to bottom, CPU slowed 4x."""
    cdp = pg.context.new_cdp_session(pg)
    pg.evaluate("scrollTo(0,0)")
    pg.wait_for_timeout(600)
    cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
    times = pg.evaluate("""() => new Promise(done => {
        const out = []; let last = 0, running = true;
        function tick(t){ if (last) out.push(t - last); last = t; if (running) requestAnimationFrame(tick); }
        requestAnimationFrame(tick);
        const timer = setInterval(() => {
            scrollBy(0, 60);
            if (scrollY + innerHeight >= document.documentElement.scrollHeight - 2) {
                clearInterval(timer); running = false; setTimeout(() => done(out), 50);
            }
        }, 16);
    })""")
    cdp.send("Emulation.setCPUThrottlingRate", {"rate": 1})
    cdp.detach()
    times = sorted(times)
    return statistics.median(times), times[int(len(times) * 0.9)]


def run(b, name, viewport, scale, mobile):
    print(f"\n{name} {viewport['width']}x{viewport['height']}")
    ctx = b.new_context(viewport=viewport, device_scale_factor=scale, is_mobile=mobile, has_touch=mobile)
    pg = ctx.new_page()
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    # Broken files count; Vercel's analytics script only exists once deployed, and YouTube's own errors are not ours.
    pg.on("response", lambda r: errors.append(f"{r.status} {r.url}") if r.status >= 400 and "/_vercel/" not in r.url
          and "youtube" not in r.url and "google" not in r.url else None)
    pg.goto(BASE + "/", wait_until="load", timeout=60000)
    pg.wait_for_timeout(3000)
    check(pg.title().startswith("Aniket Shaw | Creative Engineer"), "title says Creative Engineer")
    check(pg.locator("#railCode .door").count() == 3, "3 film doors")
    check(pg.locator("#railTools .door").count() == 4, "4 tool doors")
    check(pg.locator("#railHand .door").count() == 4, "4 hand-cut doors")
    check(pg.locator(".door .vframe").count() == 33, "every door has a vector frame")
    check(pg.locator(".sky canvas").count() == 1, "sky painted behind the first screen")
    check(pg.locator("#contact > canvas").count() == 1, "meadow painted behind Say hi")
    check(pg.locator(".tile").count() >= 48, f"grid has every film and tool ({pg.locator('.tile').count()})")
    pg.screenshot(path=str(OUT / f"{name}-1-fold.png"))

    tabs_shown = pg.locator("#tabs").evaluate(VISIBLE)
    if not mobile:
        check(not tabs_shown, "no tabs on desktop")
        boxes = pg.evaluate("() => [...document.querySelectorAll('#rows .row')].map(r => r.getBoundingClientRect().bottom)")
        check(all(0 < b <= 900 for b in boxes), f"all three rows on the first screen (bottoms {[round(b) for b in boxes]})")
        before = pg.evaluate("() => [...document.querySelectorAll('.door')].map(d => d.offsetHeight)")
        pg.mouse.wheel(0, 320)
        pg.wait_for_timeout(500)
        after = pg.evaluate("() => [...document.querySelectorAll('.door')].map(d => d.offsetHeight)")
        check(before == after, f"door heights do not change on scroll ({sorted(set(before))})")
        pg.evaluate("scrollTo(0,0)")
        pg.wait_for_timeout(400)
        door = pg.locator("#railHand .door").nth(1)
        box = door.bounding_box()
        pg.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        pg.wait_for_timeout(600)
        lifted = door.evaluate("d => getComputedStyle(d).transform")
        check(lifted not in ("none", "") and door.evaluate("d => d.offsetHeight") == before[8],
              f"hover lifts a door with a transform only ({lifted})")
        pg.screenshot(path=str(OUT / f"{name}-2-hover.png"))
        pg.mouse.move(5, 5)
        pg.evaluate("scrollTo(0, document.getElementById('all').offsetTop)")
        pg.wait_for_timeout(700)
        check(not pg.locator("#dock").evaluate(VISIBLE), "no contact bar on desktop")
    else:
        check(tabs_shown, "tabs on the phone")
        shown = lambda: pg.evaluate("() => [...document.querySelectorAll('#rows .row')].map(r => r.offsetHeight > 0)")
        check(shown() == [True, False, False], "films tab open first")
        for i, (tab, row) in enumerate([("#tab-tools", "tools"), ("#tab-hand", "hand"), ("#tab-films", "films")]):
            pg.locator(tab).click()
            pg.wait_for_timeout(350)
            want = [r == row for r in ("films", "tools", "hand")]
            check(shown() == want and pg.locator(tab).get_attribute("aria-selected") == "true", f"tab {tab[5:]} shows the {row} rail only")
            if row == "tools":
                pg.screenshot(path=str(OUT / f"{name}-2-tab-tools.png"))
        for rail in ["#railCode", ".proof", ".feat"]:
            pg.locator(rail).scroll_into_view_if_needed()
            moved = pg.locator(rail).evaluate("el => { el.scrollBy({left: 300, behavior: 'instant'}); return el.scrollLeft; }")
            check(moved > 0, f"rail {rail} swipes sideways (scrollLeft {moved})")
            pg.locator(rail).evaluate("el => el.scrollLeft = 0")
        pg.evaluate("scrollTo(0,0)")
        pg.wait_for_timeout(700)
        dock_on = lambda: pg.evaluate("() => { const d = document.getElementById('dock'); const r = d.getBoundingClientRect(); return d.classList.contains('on') && r.top < innerHeight && r.bottom > 0; }")
        check(not dock_on(), "contact bar hidden on the first screen")
        pg.evaluate("scrollTo(0, document.getElementById('hero').offsetHeight + 200)")
        pg.wait_for_timeout(900)
        check(dock_on(), "contact bar shows once the first screen has gone")
        pg.screenshot(path=str(OUT / f"{name}-3-dock.png"))
        pg.evaluate("document.getElementById('contact').scrollIntoView()")
        pg.wait_for_timeout(900)
        check(not dock_on(), "contact bar steps aside over Say hi")
        overflow = pg.evaluate("() => document.documentElement.scrollWidth - innerWidth")
        check(overflow <= 0, f"no sideways scroll on the phone ({overflow}px)")

    # the grid: filter and "Show all"
    limit = 6 if mobile else 18
    vis = lambda: pg.evaluate("() => [...document.querySelectorAll('#all .tile')].filter(t => !t.hidden).map(t => t.dataset.g)")
    check(len(vis()) == limit, f"grid shows {limit} tiles at first ({len(vis())})")
    pg.locator('#all [data-filter="tools"]').click()
    pg.wait_for_timeout(200)
    v = vis()
    check(v and set(v) == {"tools"} and len(v) == min(limit, 10), f"Tools filter shows only tools ({len(v)})")
    pg.locator('#all [data-filter="code"]').click()
    pg.wait_for_timeout(200)
    check(pg.locator("#gridMore").is_visible(), "Show all offered for the 23 code films")
    pg.locator("#gridMore").click()
    pg.wait_for_timeout(200)
    v = vis()
    check(len(v) == 23 and set(v) == {"code"} and not pg.locator("#gridMore").is_visible(), f"Show all shows every code film ({len(v)})")
    pg.locator('#all [data-filter="all"]').click()
    pg.wait_for_timeout(200)
    check(len(vis()) == limit, "All folds back")

    # a question opens
    q = pg.locator("#qs details").nth(2)
    q.locator("summary").scroll_into_view_if_needed()
    q.locator("summary").click()
    pg.wait_for_timeout(300)
    check(q.evaluate("d => d.open") and q.locator(".ans").evaluate("a => a.offsetHeight") > 20, "a question opens to its answer")
    pg.screenshot(path=str(OUT / f"{name}-4-question.png"))

    # a film door opens the reel
    pg.evaluate("scrollTo(0,0)")
    pg.wait_for_timeout(500)
    if mobile:
        pg.locator("#tab-films").click()
    pg.locator("#railCode .door").first.click()
    pg.wait_for_timeout(1500)
    check(pg.locator("#reel.open").count() == 1, "film door opens the reel")
    pg.screenshot(path=str(OUT / f"{name}-5-reel.png"))
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(1300)
    check(pg.locator("#reel.open").count() == 0, "Escape closes the reel")

    # a grid tile opens the reel at that film
    tile = pg.locator('#all .tile[data-work]:not([hidden])').nth(2)
    want = tile.get_attribute("data-work")
    tile.scroll_into_view_if_needed()
    tile.click()
    pg.wait_for_timeout(1600)
    at = pg.evaluate("() => { const s = document.querySelector('#reelFeed .slide.is-on'); return s && s.dataset.work; }")
    check(pg.locator("#reel.open").count() == 1 and at == want, f"grid tile opens the reel at its film ({at} = {want})")
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(1300)
    check(pg.locator("#reel.open").count() == 0, "  Escape closes it")

    # a story card opens its room
    story = pg.locator('.story[data-room="myna"]')
    story.scroll_into_view_if_needed()
    story.click()
    pg.wait_for_timeout(2000)
    check(pg.locator("#roomView.open").count() == 1 and pg.evaluate(ROOM_SHOWN) == ["myna"], "Myna story opens the Myna room")
    pg.go_back()
    pg.wait_for_timeout(900)
    check(pg.locator("#roomView.open").count() == 0, "  Back closes it")

    # each tool door opens its room
    pg.evaluate("scrollTo(0,0)")
    pg.wait_for_timeout(500)
    if mobile:
        pg.locator("#tab-tools").click()
        pg.wait_for_timeout(300)
    rooms = pg.evaluate("() => Object.keys(window.PORTFOLIO_CONFIG.rooms)")
    doors = pg.locator("#railTools .door")
    for k in range(doors.count()):
        door = doors.nth(k)
        room = door.get_attribute("data-tool")
        door.scroll_into_view_if_needed()
        door.click()
        pg.wait_for_timeout(2200)
        shown = pg.evaluate(ROOM_SHOWN)
        check(pg.locator("#roomView.open").count() == 1 and shown == [room], f"tool door {room}: room open, shows only #{room} ({shown})")
        pg.screenshot(path=str(OUT / f"{name}-6-room-{room}.png"))
        if k == 0:
            hist = pg.evaluate("() => history.length")
            for other in rooms:
                if other == room:
                    continue
                pg.locator(f'#roomTabs [data-room="{other}"]').click()
                pg.wait_for_timeout(1500)
                check(pg.evaluate(ROOM_SHOWN) == [other], f"  tab {other} shows #{other}")
            check(pg.evaluate("() => history.length") == hist, "  switching tabs adds no history")
            pg.frame_locator("#roomFrame").locator("body").press("Escape")
            pg.wait_for_timeout(900)
            check(pg.locator("#roomView.open").count() == 0, "  Escape inside the room closes it")
        else:
            pg.go_back()
            pg.wait_for_timeout(900)
            check(pg.locator("#roomView.open").count() == 0, "  Back closes the room")
        check(pg.url.startswith(BASE), "  still on the home page")

    if mobile:
        h = pg.evaluate("document.documentElement.scrollHeight")
        print(f"  info phone page length: {h}px = {h / viewport['height']:.1f} screens")
        med, p90 = frame_times(pg)
        print(f"  info scroll with CPU 4x slower: median {med:.1f}ms, p90 {p90:.1f}ms per frame (before the redesign: 57 / 75)")
        check(med < 57, "scrolling is smoother than the old pinned rows (median frame under 57ms)")
    check(not errors, f"no page errors {errors[:3]}")
    pg.close()

    # old links: /labs lands on /#tools, /films on /
    for path, row in [("/labs", 1), ("/films", 0)]:
        pg = ctx.new_page()
        target = BASE + path if not BASE.startswith("http://127.") else BASE + ("/#tools" if path == "/labs" else "/")
        pg.goto(target, wait_until="load", timeout=60000)
        pg.wait_for_timeout(1500)
        if mobile:
            sel = pg.evaluate("() => [...document.querySelectorAll('#tabs [role=tab]')].map(t => t.getAttribute('aria-selected') === 'true')")
            top = pg.evaluate("scrollY")
            check(sel[row] and top < 5, f"{path} lands on tab {row} with the first screen in view ({pg.url})")
        else:
            r = pg.evaluate("(i) => { const b = document.querySelectorAll('#rows .row')[i].getBoundingClientRect(); return [b.top, b.bottom]; }", row)
            check(r[0] >= 0 and r[1] <= 900, f"{path} lands with row {row} on screen ({pg.url})")
        pg.close()
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch(args=["--mute-audio", "--autoplay-policy=no-user-gesture-required"])
    run(b, "desktop", {"width": 1440, "height": 900}, 1, False)
    run(b, "phone", {"width": 390, "height": 844}, 2, True)
    b.close()

print("\n" + ("ALL OK" if not fails else f"{len(fails)} FAILED:\n  " + "\n  ".join(fails)))
sys.exit(1 if fails else 0)
