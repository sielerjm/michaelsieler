#!/usr/bin/env python3
"""Check in a real browser that the CV town opens inside the Age of Agents page.

Serves the built site with the demo copied in (run tools/build_check.py, then
`python3 tools/fetch_demo.py --repo sielerjm/AgeOfAgents-demo`) on a local
port and plays a visitor with a laptop, a small laptop and a phone: opening
each place, scrolling, following a link, filling the window and coming back.
It also reports when the demo no longer has a part that _static/js/town-frame.js
relies on.  Prints one line per check and ends with:

    TOWN CHECK: <k>/<n>

Exit status is 1 when any check fails or could not run.

--shoot retakes the carousel's pictures instead: it opens the town at each
place and saves _static/ageofagents/<place>.webp (laptop) and
<place>-phone.webp (4:3).  Look at them before committing: street and building
names should be whole, with nothing important near the edges.

Needs Playwright for Python (`pip install playwright`, then `playwright install
chromium`); --shoot also needs Pillow.  --chromium PATH (or
PAGE_WEIGHT_CHROMIUM) uses a Chromium that is already installed.  --swiper DIR
serves the carousel script from an unpacked `npm pack swiper@14` folder, for a
machine that cannot reach cdn.jsdelivr.net.

Usage: python3 tools/town_check.py [--shoot] [--site DIR] [--chromium PATH] [--swiper DIR]
"""
import argparse
import functools
import http.server
import io
import os
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = "AgeOfAgents/index.html"
PLACES = {  # data-place: the start of its street's name in the game
    "town-hall": "town square",
    "research": "research appointments",
    "publications": "publications",
    "creative-quarter": "creative quarter",
}
# The phone pictures are 4:3 cuts (left, top, width) of the 1280 x 760 ones,
# closer in, so the subject and its name still read at phone size.
PHONE_CROPS = {
    "town-hall": (290, 30, 850),
    "research": (120, 20, 980),
    "publications": (243, 140, 780),
    "creative-quarter": (125, 0, 1013),
}
LAPTOP = {"viewport": {"width": 1440, "height": 900}}
SMALL = {"viewport": {"width": 1366, "height": 768}}
PHONE = {"viewport": {"width": 390, "height": 844}, "is_mobile": True,
         "has_touch": True, "device_scale_factor": 3}
OPEN_LIMIT = 30_000

# The middle of the map's view, its zoom, and the middle of a street's buildings.
VIEW = """(street) => {
    const win = document.querySelector('.aoa-frame').contentWindow;
    const cam = win.aoa.scene.cameras.main, v = cam.worldView;
    const on = win.aoa.scene.hits.filter(h => (h.data && h.data.street || '').toLowerCase().startsWith(street));
    const inside = on.filter(h => {
        const [x, y] = win.aoa.scene.drawnToWorld(h.x, h.y);
        return x > v.x && x < v.right && y > v.y && y < v.bottom;
    });
    return {x: cam.midPoint.x, y: cam.midPoint.y, zoom: cam.zoom, on: on.length, inside: inside.length};
}"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def handle(self):
        try:
            super().handle()
        except (BrokenPipeError, ConnectionResetError):
            pass


class Visitor:
    """One browser window on the page."""

    def __init__(self, browser, base, swiper, demo=True, **options):
        self.context = browser.new_context(**options)
        self.page = self.context.new_page()
        self.demo_requests = []
        self.left_for = []
        self.page.on("request", lambda r: self.demo_requests.append(r.url)
                     if "/AgeOfAgents/demo/" in r.url else None)
        # Never leave for the live site: note where the whole window was sent.
        self.context.route("https://www.michaelsieler.com/**", self._stay)
        if swiper:
            self.context.route("https://cdn.jsdelivr.net/npm/swiper@*/**", lambda route: route.fulfill(
                path=str(swiper / route.request.url.rsplit("/", 1)[-1])))
        if not demo:
            self.context.route("**/AgeOfAgents/demo/**", lambda route: route.fulfill(
                status=404, content_type="text/html", body="<h1>Not found</h1>"))
        self.page.goto(base + PAGE, wait_until="load")
        self.page.wait_for_selector(".mySwiper.swiper-initialized", timeout=15_000)

    def _stay(self, route):
        frame = route.request.frame
        self.left_for.append((frame.parent_frame is None, route.request.url))
        route.fulfill(status=200, content_type="text/html", body="<p>the live site</p>")

    def show_slide(self, place):
        """Move the carousel to a place, as the dots do, without pressing it."""
        self.page.evaluate("""(place) => {
            const el = document.querySelector('.mySwiper');
            const slides = [...el.querySelectorAll('.swiper-slide')];
            const s = slides.find(s => s.querySelector(`[data-place="${place}"]`));
            el.swiper.slideToLoop(+(s.dataset.swiperSlideIndex ?? slides.indexOf(s)), 0);
        }""", place)
        self.page.wait_for_timeout(200)

    def press(self, place, part=".aoa-enter"):
        self.show_slide(place)
        target = self.page.locator(f'{part}[data-place="{place}"]')
        target.tap() if self.context.pages and self.touch else target.click()

    @property
    def touch(self):
        return self.page.evaluate("matchMedia('(pointer: coarse)').matches")

    def open(self, place, part=".aoa-enter"):
        self.press(place, part)
        self.page.wait_for_selector(".aoa-frame.is-shown", timeout=OPEN_LIMIT)
        self.page.wait_for_timeout(500)  # the fade, any scroll, and the map's next frame

    @property
    def town(self):
        return self.page.query_selector(".aoa-frame").content_frame()

    def box(self, selector):
        return self.page.locator(selector).first.bounding_box()

    def is_open(self):
        return self.page.locator(".aoa-frame").count() > 0

    def is_full(self):
        size = self.page.viewport_size
        box = self.box(".aoa-frame")
        return (round(box["x"]), round(box["y"]), round(box["width"]), round(box["height"])) == (
            0, 0, size["width"], size["height"])

    def view(self, place="publications"):
        return self.page.evaluate(VIEW, PLACES[place])

    def scroll_y(self):
        return self.page.evaluate("scrollY")

    def close(self):
        self.context.close()


# ---- The checks: each returns (passed, what was seen) ----------------------

def nothing_before_press(new):
    v = new(**LAPTOP)
    v.page.wait_for_timeout(1500)
    n = len(v.demo_requests)
    return n == 0, f"{n} demo files fetched before the press"


def relied_on_parts(new):
    v = new(**LAPTOP)
    v.open("town-hall")
    missing = v.town.evaluate("""() => {
        const out = [];
        for (const id of ['city-name', 'v-back', 'read-asof', 'minimap-panel'])
            if (!document.getElementById(id)) out.push('#' + id);
        for (const c of ['.v-long', '.v-short'])
            if (!document.querySelector('#v-back ' + c)) out.push('#v-back ' + c);
        if (typeof aoa.goTo !== 'function') out.push('aoa.goTo');
        if (!aoa.scene.hits.some(h => h.data && h.data.street)) out.push('data.street');
        return out;
    }""")
    return not missing, "all there" if not missing else "missing: " + ", ".join(missing)


def opens_at(place):
    def check(new):
        v = new(**LAPTOP)
        v.open(place, ".aoa-picture" if place == "research" else ".aoa-enter")
        seen = v.view(place)
        ok = seen["on"] > 0 and seen["inside"] == seen["on"] and seen["zoom"] > 0.8
        return ok, f"{seen['inside']} of {seen['on']} buildings in view, zoom {seen['zoom']:.2f}"
    return check


def same_size(new):
    v = new(**LAPTOP)
    before = v.box(".swiper-slide-active")
    foot = v.box("#how-the-game-works") if v.page.locator("#how-the-game-works").count() else None
    v.open("town-hall")
    after = v.box(".aoa-frame")
    same = all(abs(before[k] - after[k]) < 1.5 for k in ("x", "y", "width", "height"))
    moved = abs(v.box("#how-the-game-works")["y"] - foot["y"]) if foot else 0
    return same and moved < 1.5, (f"{before['width']:.0f} x {before['height']:.0f} before, "
                                  f"{after['width']:.0f} x {after['height']:.0f} after, text below moved {moved:.0f} px")


def tidy_inside(new):
    v = new(**LAPTOP)
    v.open("town-hall")
    shown = [i for i in ("city-name", "v-back", "minimap-panel") if v.town.locator("#" + i).is_visible()]
    return not shown, "repeated title, back button and mini-map hidden" if not shown else f"still shown: {shown}"


def arrow_does_not_open(new):
    v = new(**LAPTOP)
    first = v.page.locator(".swiper-slide-active .aoa-enter").get_attribute("data-place")
    v.page.locator(".swiper-button-next").click()
    v.page.wait_for_timeout(600)
    now = v.page.locator(".swiper-slide-active .aoa-enter").get_attribute("data-place")
    return first != now and not v.is_open(), f"{first} -> {now}, town {'open' if v.is_open() else 'closed'}"


def swipe_does_not_open(new):
    v = new(**PHONE)
    first = v.page.locator(".swiper-slide-active .aoa-enter").get_attribute("data-place")
    box = v.box(".swiper-slide-active .aoa-picture")
    y = box["y"] + box["height"] / 2
    cdp = v.context.new_cdp_session(v.page)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": 330, "y": y}]})
    for x in range(310, 50, -20):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": y}]})
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    v.page.wait_for_timeout(700)
    now = v.page.locator(".swiper-slide-active .aoa-enter").get_attribute("data-place")
    return first != now and not v.is_open(), f"{first} -> {now}, town {'open' if v.is_open() else 'closed'}"


def wheel_scrolls_page(new):
    v = new(**LAPTOP)
    v.open("publications")
    box = v.box(".aoa-frame")
    v.page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] * 0.7)
    y0, z0 = v.scroll_y(), v.view()["zoom"]
    v.page.mouse.wheel(0, 200)
    v.page.wait_for_timeout(500)
    y1, z1 = v.scroll_y(), v.view()["zoom"]
    return y1 > y0 and z1 == z0, f"page moved {y1 - y0:.0f} px, zoom {z0:.2f} -> {z1:.2f}"


def ctrl_wheel_zooms(new):
    v = new(**LAPTOP)
    v.open("publications")
    box = v.box(".aoa-frame")
    v.page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] * 0.7)
    y0, z0 = v.scroll_y(), v.view()["zoom"]
    v.page.keyboard.down("Control")
    v.page.mouse.wheel(0, -200)
    v.page.keyboard.up("Control")
    v.page.wait_for_timeout(500)
    y1, z1 = v.scroll_y(), v.view()["zoom"]
    return y1 == y0 and z1 > z0, f"page moved {y1 - y0:.0f} px, zoom {z0:.2f} -> {z1:.2f}"


def open_popup(v):
    """Press the 2025 paper on the map, the way a visitor would."""
    v.town.evaluate("""() => aoa.openFromMap(
        aoa.scene.hits.find(h => (h.data && h.data.street) === 'Publications' && h.data.piece === 'monument'), true)""")
    v.page.wait_for_timeout(400)


def popup_readable(new):
    v = new(**LAPTOP)
    v.open("publications")
    open_popup(v)
    seen = v.town.evaluate("""() => {
        const p = document.querySelector('#info-body p').getBoundingClientRect();
        const top = document.getElementById('bar').getBoundingClientRect().bottom;
        return {ok: p.height > 0 && p.top >= top && p.bottom <= innerHeight && p.left >= 0 && p.right <= innerWidth,
                at: `first paragraph at ${Math.round(p.top)}-${Math.round(p.bottom)} of ${innerHeight} px`};
    }""")
    return seen["ok"], seen["at"]


def site_link_leaves_frame(new):
    v = new(**LAPTOP)
    v.open("publications")
    open_popup(v)
    v.town.locator('#info-body a[href^="https://www.michaelsieler.com/"]').first.click()
    v.page.wait_for_timeout(500)
    ok = len(v.left_for) == 1 and v.left_for[0][0]
    where = "nowhere" if not v.left_for else ("whole window" if v.left_for[0][0] else "inside the frame")
    return ok, f"site link opened in: {where}"


def button_in_view(new):
    v = new(**SMALL)
    box = v.box(".swiper-slide-active .aoa-enter")
    end = box["y"] + box["height"]
    return end <= 768 and box["height"] >= 44, f"button at {box['y']:.0f}-{end:.0f} of 768 px"


def full_window(way):
    def check(new):
        v = new(**LAPTOP)
        v.open("publications")
        v.town.evaluate("window.stillHere = true")
        spot, before = v.scroll_y(), v.view()
        v.page.locator(".aoa-fill").click()
        v.page.wait_for_timeout(700)
        big = v.view()
        grew = v.is_full() and v.town.locator("#v-back").is_visible()
        name = v.town.locator("#v-back").inner_text().strip()
        kept = v.town.evaluate("window.stillHere === true") and \
            abs(big["x"] - before["x"]) < 3 and abs(big["y"] - before["y"]) < 3 and big["zoom"] > before["zoom"]
        if way == "button":
            v.town.locator("#v-back").click()
        elif way == "Escape":
            open_popup(v)
            v.page.keyboard.press("Escape")
            v.page.wait_for_timeout(300)
            if not v.is_full() or v.town.locator("#info").is_visible():
                return False, "the first Escape should close the popup only"
            v.page.keyboard.press("Escape")
        else:
            v.page.go_back()
        v.page.wait_for_timeout(700)
        after = v.view()
        back = v.is_open() and not v.is_full() and v.scroll_y() == spot and PAGE in v.page.url
        settled = way == "Escape" or (abs(after["zoom"] - before["zoom"]) < 0.01 and abs(after["x"] - before["x"]) < 3)
        same = v.town.evaluate("window.stillHere === true")
        behind = v.page.evaluate("document.querySelectorAll('[inert]').length")
        ok = grew and kept and back and settled and same and "Back to page" in name and behind == 0
        return ok, (f"filled {grew}, kept its place {kept}, button says {name!r}, back in the page {back}, "
                    f"same view {settled}, not reloaded {same}")
    return check


def phone_trip(new):
    v = new(**PHONE)
    v.page.evaluate("scrollTo(0, 120)")
    v.show_slide("creative-quarter")
    spot = v.scroll_y()
    v.page.locator('.aoa-picture[data-place="creative-quarter"]').tap()
    v.page.wait_for_selector(".aoa-frame.is-shown", timeout=OPEN_LIMIT)
    v.page.wait_for_timeout(500)
    full, seen = v.is_full(), v.view("creative-quarter")
    name = v.town.locator("#v-back").inner_text().strip()
    v.town.locator("#v-back").tap()
    v.page.wait_for_timeout(700)
    now = v.page.locator(".swiper-slide-active .aoa-enter").get_attribute("data-place")
    focus = v.page.evaluate("document.activeElement.dataset.place || ''")
    back = not v.is_open() and v.scroll_y() == spot and now == "creative-quarter" and focus == now
    ok = full and seen["inside"] == seen["on"] > 0 and back and "Page" in name
    return ok, (f"whole screen {full}, {seen['inside']} of {seen['on']} buildings in view, "
                f"button says {name!r}, back to the same picture {back}")


def second_press_wins(new):
    v = new(**LAPTOP)
    v.context.route("**/AgeOfAgents/demo/**", lambda route: (v.page.wait_for_timeout(1500), route.continue_()))
    v.press("town-hall")
    v.press("research")
    labels = {p: v.page.locator(f'.aoa-enter[data-place="{p}"] .aoa-label').inner_text()
              for p in ("town-hall", "research")}
    v.page.wait_for_selector(".aoa-frame.is-shown", timeout=OPEN_LIMIT)
    seen = v.view("research")
    ok = labels["town-hall"] == "Walk in here" and labels["research"].startswith("Loading") and \
        seen["inside"] == seen["on"] > 0
    return ok, f"buttons said {labels}, opened with {seen['inside']} of {seen['on']} research buildings in view"


def narrowed_window(new):
    v = new(**LAPTOP)
    v.open("town-hall")
    v.page.set_viewport_size({"width": 500, "height": 800})
    v.page.wait_for_timeout(500)
    town, button = v.box(".aoa-frame"), v.box(".aoa-fill")
    end = town["y"] + town["height"]
    return button["y"] >= end, f"town ends at {end:.0f} px, its caption's button starts at {button['y']:.0f}"


def behind_full_window(new):
    v = new(**LAPTOP)
    v.open("town-hall")
    v.page.locator(".aoa-fill").click()
    v.page.wait_for_timeout(500)
    reachable = v.page.evaluate("""() => [...document.querySelectorAll('a[href], button, input')]
        .filter(e => !e.closest('[inert]') && e.checkVisibility()).length""")
    v.page.evaluate("document.activeElement.blur()")
    open_popup(v)
    v.page.evaluate("document.body.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape', bubbles: true}))")
    v.page.wait_for_timeout(300)
    popup_first = v.is_full() and not v.town.locator("#info").is_visible()
    v.page.go_back()
    v.page.wait_for_timeout(500)
    closed = not v.is_full()
    v.page.go_forward()
    v.page.wait_for_timeout(500)
    ok = reachable == 0 and popup_first and closed and v.is_full()
    return ok, (f"{reachable} links or buttons reachable behind it, Escape from outside closes the popup first "
                f"{popup_first}, Back closes {closed}, Forward reopens {v.is_full()}")


def safari_pinch(new):
    v = new(**LAPTOP)
    v.open("publications")
    before = v.view()["zoom"]
    prevented = v.town.evaluate("""() => {
        const send = (type, scale) => {
            const e = new Event(type, {bubbles: true, cancelable: true});
            Object.assign(e, {scale, clientX: 395, clientY: 300});
            document.querySelector('#game canvas').dispatchEvent(e);
            return e.defaultPrevented;
        };
        return [send('gesturestart', 1), send('gesturechange', 1.1), send('gesturechange', 1.2)].every(Boolean);
    }""")
    v.page.wait_for_timeout(300)
    after = v.view()["zoom"]
    return prevented and 1.15 < after / before < 1.25, f"imitated pinch by 1.2: zoom {before:.2f} -> {after:.2f}"


def missing_demo(new):
    v = new(demo=False, **LAPTOP)
    v.press("research")
    v.page.wait_for_function("document.querySelector('.aoa-problem').textContent", timeout=OPEN_LIMIT)
    note = v.page.locator(".aoa-problem").inner_text()
    label = v.page.locator('.aoa-enter[data-place="research"] .aoa-label').inner_text()
    ok = not v.is_open() and v.page.locator(".swiper-slide-active .aoa-enter").is_visible() and label == "Walk in here"
    return ok, f"carousel back, note: {note!r}"


CHECKS = [
    ("nothing downloads before a press", nothing_before_press),
    ("the demo has the parts the page uses", relied_on_parts),
    *[(f"{place} opens at its street", opens_at(place)) for place in PLACES],
    ("opening moves nothing on the page", same_size),
    ("the town's own title and back button are hidden", tidy_inside),
    ("an arrow only turns the slide", arrow_does_not_open),
    ("a swipe only turns the slide", swipe_does_not_open),
    ("plain wheel scrolls the page", wheel_scrolls_page),
    ("Ctrl + wheel zooms the map", ctrl_wheel_zooms),
    ("a popup's first paragraph can be read", popup_readable),
    ("a site link opens in the whole window", site_link_leaves_frame),
    ("the button shows on a small laptop", button_in_view),
    ("full window, back by its button", full_window("button")),
    ("full window, back by Escape", full_window("Escape")),
    ("full window, back by the browser", full_window("browser")),
    ("phone: whole screen and back", phone_trip),
    ("a second press while loading wins", second_press_wins),
    ("narrowing the window keeps the caption clear", narrowed_window),
    ("nothing behind the full window", behind_full_window),
    ("a Safari pinch zooms the map", safari_pinch),
    ("a missing demo brings the carousel back", missing_demo),
]


def run_checks(new_visitor):
    passed = 0
    for name, check in CHECKS:
        opened = []

        def new(**options):
            opened.append(new_visitor(**options))
            return opened[-1]

        try:
            ok, seen = check(new)
        except Exception as exc:  # a check that cannot run has not passed
            ok, seen = False, f"could not run: {str(exc).splitlines()[0]}"
        for v in opened:
            v.close()
        passed += ok
        print(f"{'ok  ' if ok else 'FAIL'}  {name}: {seen}", flush=True)
    print(f"TOWN CHECK: {passed}/{len(CHECKS)}")
    return 0 if passed == len(CHECKS) else 1


def shoot(new_visitor):
    from PIL import Image

    # The town draws at one pixel per CSS pixel, so it is opened in a frame
    # larger than the page's and shown smaller: sharp, with names still legible.
    out = ROOT / "_static" / "ageofagents"
    out.mkdir(parents=True, exist_ok=True)
    width, height, bar = 1280, 760, 72  # bar: the demo's top bar, cut off
    for place in PLACES:
        v = new_visitor(viewport={"width": 1440, "height": 1000}, reduced_motion="reduce")
        v.page.add_style_tag(content=".aoa-town.swiper { z-index: 3000; } .aoa-frame { position: fixed; "
                                     f"width: {width}px; height: {height + bar}px; }}")
        v.open(place)
        v.page.wait_for_timeout(1000)  # let the names settle
        top = v.town.evaluate("document.querySelector('#game canvas').getBoundingClientRect().top")
        if top != bar:
            sys.exit(f"The demo's top bar is now {top} px tall; set `bar` in shoot() to match.")
        picture = Image.open(io.BytesIO(v.page.screenshot(
            clip={"x": 0, "y": bar, "width": width, "height": height}))).convert("RGB")
        v.close()
        x, y, w = PHONE_CROPS[place]
        for suffix, image in (("", picture), ("-phone", picture.crop((x, y, x + w, y + w * 3 // 4)))):
            path = out / f"{place}{suffix}.webp"
            image.save(path, "WEBP", quality=90, method=6)
            print(f"{path.relative_to(ROOT)}: {image.width} x {image.height}, {path.stat().st_size // 1024} KB")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", default=str(ROOT / "_build" / "html"), help="built site folder (default _build/html)")
    ap.add_argument("--chromium", default=os.environ.get("PAGE_WEIGHT_CHROMIUM"), help="path to a Chromium binary")
    ap.add_argument("--swiper", type=Path, help="unpacked swiper package to serve instead of the CDN")
    ap.add_argument("--shoot", action="store_true", help="retake the carousel's pictures")
    args = ap.parse_args()

    site = Path(args.site).resolve()
    if not (site / PAGE).is_file():
        sys.exit(f"No built site at {site}; run python3 tools/build_check.py first.")
    if not (site / "AgeOfAgents" / "demo" / "index.html").is_file():
        sys.exit("No demo in the built site; run python3 tools/fetch_demo.py --repo sielerjm/AgeOfAgents-demo first.")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Needs Playwright: pip install playwright && playwright install chromium")

    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(site)))
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}/"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(**({"executable_path": args.chromium} if args.chromium else {}))
            new_visitor = functools.partial(Visitor, browser, base, args.swiper)
            code = shoot(new_visitor) if args.shoot else run_checks(new_visitor)
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    return code


if __name__ == "__main__":
    sys.exit(main())
