"""Drive the home page in a headless browser and save stills of what it did.

    python tools/home_check.py                      # local: python tools/serve.py first
    python tools/home_check.py https://aniket748-portfolio.vercel.app

Desktop (1440x900) and phone (390x844): page errors, the three scroll states,
hover on a slim row, a film door opening its reel and closing, every tool room
opening in the frame (tabs too), Escape and Back closing it, and the old
/labs and /films links landing on the right row. Stills go to mockups/home-check/.
"""
import pathlib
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


def rows_state(pg):
    return pg.evaluate("""() => [...document.querySelectorAll('#poisons .row')].map(r => ({
        open: r.classList.contains('open'), h: Math.round(r.querySelector('.poisons').getBoundingClientRect().height)}))""")


def scroll_to_row(pg, i):
    pg.evaluate("""(i) => { const p = document.getElementById('pick');
        const range = p.offsetHeight - innerHeight; scrollTo(0, p.offsetTop + range * i / 2); }""", i)
    pg.wait_for_timeout(1300)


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
    pg.wait_for_timeout(4000)
    check(pg.title().startswith("Aniket Shaw | Creative Engineer"), "title says Creative Engineer")
    check(pg.locator("#poisonsCode .poison").count() == 3, "3 film doors")
    check(pg.locator("#poisonsTools .poison").count() == 4, "4 tool doors")
    check(pg.locator("#poisonsHand .poison").count() == 4, "4 hand-cut doors")
    # 11 doors; desktop draws 3 frame layers each (rest + 2 hover), touch screens only the rest layer
    check(pg.locator(".vframe").count() == (11 if mobile else 33), "every door has a vector frame")
    check(pg.locator(".sky canvas").count() == 1, "sky painted on the stage")

    for i, label in enumerate(["films", "tools", "hand"]):
        scroll_to_row(pg, i)
        st = rows_state(pg)
        check(st[i]["open"] and st[i]["h"] > 2 * max(s["h"] for j, s in enumerate(st) if j != i),
              f"scrolled to {label}: that row is open {[s['h'] for s in st]}")
        pg.screenshot(path=str(OUT / f"{name}-{i + 1}-{label}.png"))
    # the sky does not move while the rows swap
    sky = pg.evaluate("() => document.getElementById('sky').getBoundingClientRect().top")
    check(abs(sky) < 1, "sky pinned with the stage")

    if not mobile:
        scroll_to_row(pg, 0)
        box = pg.locator("#poisonsHand .poison").first.bounding_box()
        pg.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        pg.wait_for_timeout(1300)
        st = rows_state(pg)
        check(st[2]["open"], "hover on the slim hand row opens it")
        pg.screenshot(path=str(OUT / f"{name}-4-hover-hand.png"))
        pg.mouse.move(5, 450)
        pg.wait_for_timeout(1200)
        check(rows_state(pg)[0]["open"], "pointer leaves: films row open again")

    # a film door opens the reel
    scroll_to_row(pg, 0)
    pg.locator("#poisonsCode .poison").first.click()
    pg.wait_for_timeout(1500)
    check(pg.locator("#reel.open").count() == 1, "film door opens the reel")
    pg.screenshot(path=str(OUT / f"{name}-5-reel.png"))
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(1300)
    check(pg.locator("#reel.open").count() == 0, "Escape closes the reel")

    # each tool door opens its room
    scroll_to_row(pg, 1)
    rooms = pg.evaluate("() => Object.keys(window.PORTFOLIO_CONFIG.rooms)")
    doors = pg.locator("#poisonsTools .poison")
    for k in range(doors.count()):
        door = doors.nth(k)
        room = door.get_attribute("data-tool")
        door.click()
        pg.wait_for_timeout(2200)
        frame = pg.frame_locator("#roomFrame")
        shown = pg.evaluate("""() => { const d = document.getElementById('roomFrame').contentDocument;
            return [...d.querySelectorAll('.room')].filter(s => getComputedStyle(s).display !== 'none').map(s => s.id); }""")
        check(pg.locator("#roomView.open").count() == 1 and shown == [room], f"tool door {room}: room open, shows only #{room} ({shown})")
        pg.screenshot(path=str(OUT / f"{name}-6-room-{room}.png"))
        if k == 0:
            hist = pg.evaluate("() => history.length")
            for other in rooms:
                if other == room:
                    continue
                pg.locator(f'#roomTabs [data-room="{other}"]').click()
                pg.wait_for_timeout(1500)
                shown = pg.evaluate("""() => { const d = document.getElementById('roomFrame').contentDocument;
                    return [...d.querySelectorAll('.room')].filter(s => getComputedStyle(s).display !== 'none').map(s => s.id); }""")
                check(shown == [other], f"  tab {other} shows #{other}")
                if other == "more":
                    pg.screenshot(path=str(OUT / f"{name}-6-room-more-tab.png"))
            check(pg.evaluate("() => history.length") == hist, "  switching tabs adds no history")
            frame.locator("body").press("Escape")
            pg.wait_for_timeout(900)
            check(pg.locator("#roomView.open").count() == 0, "  Escape inside the room closes it")
        else:
            pg.go_back()
            pg.wait_for_timeout(900)
            check(pg.locator("#roomView.open").count() == 0, "  Back closes the room")
        check(pg.url.rstrip("/").endswith(BASE.split("//")[1].split("/")[0]) or pg.url.startswith(BASE), "  still on the home page")

    check(not errors, f"no page errors {errors[:3]}")
    pg.close()

    # old links
    for path, row in [("/labs", 1), ("/films", 0)]:
        pg = ctx.new_page()
        target = BASE + path if not BASE.startswith("http://127.") else BASE + ("/#tools" if path == "/labs" else "/")
        pg.goto(target, wait_until="load", timeout=60000)
        pg.wait_for_timeout(2500)
        check(rows_state(pg)[row]["open"], f"{path} lands with row {row} open ({pg.url})")
        pg.close()
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch(args=["--mute-audio", "--autoplay-policy=no-user-gesture-required"])
    run(b, "desktop", {"width": 1440, "height": 900}, 1, False)
    run(b, "phone", {"width": 390, "height": 844}, 2, True)
    b.close()

print("\n" + ("ALL OK" if not fails else f"{len(fails)} FAILED:\n  " + "\n  ".join(fails)))
sys.exit(1 if fails else 0)
