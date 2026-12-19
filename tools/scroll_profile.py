"""Measure how smoothly the home page scrolls on a slowed phone, and what fills the slow frames.

    python tools/scroll_profile.py [url]      (default http://127.0.0.1:8123/, needs tools/serve.py)

Phone 390x844, CPU 4x slower. Scrolls the pinned rows and then the rest of the page in small
steps, prints frame times (median / p90 / worst) per part, and the main-thread work that
filled the long frames, from a Chrome trace.
"""
import json
import pathlib
import sys
import tempfile
from collections import Counter

from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8123/"
TRACE = pathlib.Path(tempfile.gettempdir()) / "scroll-trace.json"

SCROLL = """async (args) => {
  const [from, to] = args; const f = []; let last = performance.now(), run = true;
  (function tick(){ const n = performance.now(); f.push(n - last); last = n; if (run) requestAnimationFrame(tick); })();
  scrollTo(0, from); await new Promise(r => setTimeout(r, 300));
  for (let y = from; y < to; y += 40) { scrollTo(0, y); await new Promise(r => setTimeout(r, 16)); }
  await new Promise(r => setTimeout(r, 300)); run = false;
  f.sort((a, b) => a - b);
  return { frames: f.length, median: +f[f.length >> 1].toFixed(1), p90: +f[Math.floor(f.length * .9)].toFixed(1), worst: +f[f.length - 1].toFixed(1) };
}"""

with sync_playwright() as p:
    b = p.chromium.launch(args=["--mute-audio"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.goto(URL, wait_until="load")
    pg.wait_for_timeout(3000)
    cdp = ctx.new_cdp_session(pg)
    cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
    pick = pg.evaluate("() => { const p = document.getElementById('pick'); return [p.offsetTop, p.offsetTop + p.offsetHeight - innerHeight]; }")
    end = pg.evaluate("() => document.documentElement.scrollHeight - innerHeight")
    screens = pg.evaluate("() => (document.documentElement.scrollHeight / innerHeight).toFixed(1)")
    b.start_tracing(page=pg, path=str(TRACE), categories=["devtools.timeline", "disabled-by-default-devtools.timeline", "blink", "cc", "v8.execute"])
    rows = pg.evaluate(SCROLL, [pick[0], pick[1]])
    rest = pg.evaluate(SCROLL, [pick[1], end])
    b.stop_tracing()
    b.close()

print(f"page: {screens} phone screens")
print("pinned rows:", rows)
print("rest of page:", rest)
ev = json.load(open(TRACE, encoding="utf-8"))
ev = ev["traceEvents"] if isinstance(ev, dict) else ev
main = Counter()
long_tasks = [e for e in ev if e.get("name") in ("RunTask", "ThreadControllerImpl::RunTask") and e.get("dur", 0) > 30000]
for t in long_tasks:
    for e in ev:
        if e.get("tid") == t["tid"] and e.get("ph") == "X" and t["ts"] <= e.get("ts", 0) <= t["ts"] + t["dur"] and e is not t:
            main[e["name"]] += e.get("dur", 0)
print(f"{len(long_tasks)} main-thread tasks over 30 ms; what filled them (ms):")
for name, d in main.most_common(12):
    print(f"  {d / 1000:8.0f}  {name}")
