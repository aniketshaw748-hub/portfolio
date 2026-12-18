"""Drive the Labs page with real input (headless) and save stills, so a change can be checked before it ships.
Usage: python tools/rooms_check.py           -> serves this folder locally and drives rooms.html?room=all
       python tools/rooms_check.py <url>     -> drives that URL (for example https://aniket748-portfolio.vercel.app/rooms?room=all)
Stills go to mockups/labs-check/ (not published). Prints what each room did and any console errors.
"""
import asyncio
import functools
import http.server
import sys
import threading
from pathlib import Path
from playwright.async_api import async_playwright

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "mockups" / "labs-check"
OUT.mkdir(parents=True, exist_ok=True)
URL = sys.argv[1] if len(sys.argv) > 1 else None


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    handler.log_message = lambda *a, **k: None
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    httpd.handle_error = lambda *a, **k: None  # a browser closing a video mid-stream is not an error
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


async def run(p, w, h, scale, touch):
    b = await p.chromium.launch(headless=True)
    ctx = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale, has_touch=touch, is_mobile=touch)
    page = await ctx.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    await page.goto(URL, wait_until="networkidle")
    await page.evaluate("document.fonts.ready")
    await page.wait_for_timeout(2600)  # the ghost run over the rows ends

    async def shot(name):
        await page.wait_for_timeout(350)
        await page.screenshot(path=str(OUT / f"{w}-{name}.png"))

    async def goto(room):
        await page.evaluate(f"document.getElementById('{room}').scrollIntoView({{behavior:'instant'}})")
        await page.wait_for_timeout(500)

    await shot("0-index")
    if not touch:
        await page.hover(".row.live >> nth=2")
        await shot("0-index-hover")

    # Myna: hold, release, read what it wrote
    await goto("myna")
    await shot("1-myna-idle")
    if touch:
        box = await page.locator("#talk").bounding_box()
        await page.mouse.move(box["x"] + 30, box["y"] + 30)
        await page.mouse.down(); await page.wait_for_timeout(1300)
        await shot("1-myna-holding")
        await page.wait_for_timeout(1500); await page.mouse.up()
    else:
        await page.keyboard.down("Space"); await page.wait_for_timeout(1300)
        await shot("1-myna-holding")
        await page.wait_for_timeout(1500); await page.keyboard.up("Space")
    await page.wait_for_timeout(1200)
    said = await page.inner_text("#said")
    pill = await page.inner_text("#pillText")
    print(w, "myna:", repr(said), "|", pill)
    await shot("1-myna-done")

    # Bunk: press the stamps, check the sum against the formula by hand
    await goto("bunk")
    await shot("2-bunk-start")
    for _ in range(3):
        await page.click("#bkA")
    print(w, "bunk after 3 bunks (12 present, 4 bunked -> 75.0%, 0 left):", await page.inner_text("#bk"), await page.inner_text("#bkPct"))
    await page.click("#bkA")
    print(w, "bunk after 4th bunk (12/17 = 70.6%, needs 3):", await page.inner_text("#bk"), "|", (await page.inner_text("#bkLabel")).replace("\n", " "))
    await shot("2-bunk-below")
    await page.click("#bkP"); await page.click("#bkP"); await page.click("#bkP")
    print(w, "bunk after 3 present (15/20 = 75.0%):", await page.inner_text("#bk"), await page.inner_text("#bkPct"))

    # Wapsi: yes, then start over, not quite, move the salary
    await goto("wapsi")
    await shot("3-wapsi-ask")
    await page.click("#wYes")
    await shot("3-wapsi-found")
    await page.click("#wTry")
    await page.fill("#wRange", "1500000") if False else await page.evaluate("var r=document.getElementById('wRange'); r.value=1500000; r.dispatchEvent(new Event('input'))")
    print(w, "wapsi 15L:", (await page.inner_text("#wBubble")), "|", (await page.inner_text("#wCalc")).replace("\n", " / "))
    await shot("3-wapsi-salary")
    await page.evaluate("var r=document.getElementById('wRange'); r.value=1275000; r.dispatchEvent(new Event('input'))")
    print(w, "wapsi 12.75L:", (await page.inner_text("#wBubble")))
    await page.evaluate("var r=document.getElementById('wRange'); r.value=1280000; r.dispatchEvent(new Event('input'))")
    print(w, "wapsi 12.80L (marginal relief: 5,000 + 4% = 5,200):", (await page.inner_text("#wBubble")), "|", (await page.inner_text("#wCalc")).replace("\n", " / "))
    lines = await page.evaluate("[...document.querySelectorAll('.problem')].map(h => Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight)))")
    print(w, "lines per room title:", lines)

    # SatQuery: ask, wait for the mask and the receipt
    await goto("sat")
    await shot("4-sat-before")
    await page.click("#sAsk")
    await page.wait_for_timeout(1900)
    print(w, "sat:", (await page.inner_text("#sAnswer")).replace("\n", " "), "|", (await page.inner_text("#sReceipt")).replace("\n", " "))
    await shot("4-sat-after")

    # BeamLock: move the beacon, block the beam, let it come back
    await goto("beam")
    box = await page.locator("#bCv").bounding_box()
    for i in range(30):
        await page.mouse.move(box["x"] + box["width"] * (0.2 + 0.02 * i), box["y"] + box["height"] * (0.3 + 0.012 * i))
        await page.wait_for_timeout(33)
    await page.wait_for_timeout(500)
    print(w, "beam tracking:", await page.evaluate("__beam.state()"), "err px", round(await page.evaluate("__beam.err()"), 1))
    await shot("5-beam-track")
    bb = await page.locator("#bBlock").bounding_box()
    await page.mouse.move(bb["x"] + 40, bb["y"] + 20); await page.mouse.down()
    await page.wait_for_timeout(700)
    print(w, "beam blocked 0.7 s:", await page.evaluate("__beam.state()"))
    await shot("5-beam-coast")
    await page.wait_for_timeout(1300)
    print(w, "beam blocked 2 s (45 frames = 1.5 s):", await page.evaluate("__beam.state()"))
    await page.mouse.up(); await page.wait_for_timeout(600)
    print(w, "beam released:", await page.evaluate("__beam.state()"))

    # Review Room: play, draw on the frame, write a note, send
    await goto("review")
    await page.click("#rPlay"); await page.wait_for_timeout(2600)
    fb = await page.locator("#rCv").bounding_box()
    cx, cy = fb["x"] + fb["width"] * 0.55, fb["y"] + fb["height"] * 0.45
    await page.mouse.move(cx, cy); await page.mouse.down()
    for a in range(0, 380, 20):
        import math
        await page.mouse.move(cx + math.cos(math.radians(a)) * 70, cy + math.sin(math.radians(a)) * 46)
    await page.mouse.up()
    paused = await page.evaluate("document.getElementById('rVid').paused")
    t = await page.evaluate("document.getElementById('rVid').currentTime")
    await page.click("#rIn"); await page.keyboard.type("This word lands a beat late."); await page.keyboard.press("Enter")
    print(w, "review: paused on draw", paused, "| t", round(t, 2), "| count", await page.inner_text("#rCount"), "|", await page.inner_text("#rSend"), "|", (await page.inner_text("#rList")).replace("\n", " / "))
    await shot("6-review-note")
    await page.click("#rSend")
    print(w, "review sent:", await page.inner_text("#rSend"), "|", (await page.inner_text("#rList")).replace("\n", " / ")[-110:])

    # A-stack: one correction through the chain
    await goto("astack")
    await page.click("#aIn"); await page.keyboard.type("Open the screenshot before you use it."); await page.keyboard.press("Enter")
    await page.wait_for_timeout(4200)
    print(w, "astack:", await page.inner_text("#aLine"), "| kept", await page.inner_text("#aCount"), "|", (await page.inner_text("#aP3 .agents")).replace("\n", " / "))
    await shot("7-astack-done")

    # Sloppy Studies: another subject, then the real reel from the live site
    await goto("sloppy")
    await page.click(".sub[data-id='ai']")
    src = await page.get_attribute("#sPoster", "src")
    await shot("8-sloppy-subject")
    await page.click("#sGo"); await page.wait_for_timeout(5000)
    print(w, "sloppy poster", src[-13:], "| reel time after 5 s:", round(await page.evaluate("(document.querySelector('#sReel video')||{}).currentTime||0"), 1))
    await shot("8-sloppy-playing")
    await page.evaluate("var v=document.querySelector('#sReel video'); if(v) v.pause()")

    # CampusCore: the Exam Mode switch
    await goto("campus")
    await shot("9-campus-normal")
    await page.click("#cSwitch")
    print(w, "campus exam:", await page.evaluate("document.getElementById('campus').classList.contains('exam')"), "|", (await page.inner_text("#cExam .banner")).replace("\n", " / "))
    await shot("9-campus-exam")

    await goto("more")
    await shot("10-more")
    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)"); await shot("10-more-end")
    dead = await page.evaluate("[...document.querySelectorAll('a[href]')].filter(a => !a.getAttribute('href')).length")
    print(w, "links:", await page.evaluate("document.querySelectorAll('a[href]').length"), "| empty hrefs:", dead)

    if touch:
        small = await page.evaluate("[...document.querySelectorAll('a[href], button')].map(e => [e.textContent.trim().slice(0, 22), Math.round(e.getBoundingClientRect().height)]).filter(x => x[1] > 0 && x[1] < 44)")
        print(w, "tap targets under 44 px tall:", small)

    # nothing should scroll sideways
    over = await page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    print(w, "horizontal overflow px:", over, "| errors:", errors)
    await b.close()


async def main():
    global URL
    httpd = None
    if URL is None:
        httpd = serve()
        URL = "http://127.0.0.1:%d/rooms.html?room=all" % httpd.server_address[1]
    print("driving", URL)
    async with async_playwright() as p:
        await run(p, 1440, 900, 1, False)
        await run(p, 390, 844, 2, True)
        # other widths: nothing may run off the side or be clipped
        b = await p.chromium.launch(headless=True)
        for w in (320, 768, 1024, 1280):
            page = await b.new_page(viewport={"width": w, "height": 800})
            await page.goto(URL, wait_until="networkidle")
            res = await page.evaluate("""() => {
              const over = document.documentElement.scrollWidth - document.documentElement.clientWidth;
              const clipped = [...document.querySelectorAll('.row .p, .row .q, .problem, .what, .foot span, .switch')]
                .filter(e => e.scrollWidth > e.clientWidth + 1 || e.getBoundingClientRect().right > innerWidth + 1)
                .map(e => e.textContent.trim().slice(0, 30));
              return [over, clipped];
            }""")
            print(w, "px wide: sideways overflow", res[0], "| clipped:", res[1])
            await page.close()
        await b.close()
    if httpd:
        httpd.shutdown()


asyncio.run(main())
