/**
 * town-frame.js
 *
 * Age of Agents page only: the carousel of places in the CV town (.aoa-town)
 * opens the playable town (AgeOfAgents/demo/, copied in at deploy) in the same
 * spot, at the place that was pressed. Pages without .aoa-town are untouched,
 * and without this script each button is a plain link to demo/.
 *
 * - A mouse or trackpad opens the town inside the page; "Fill the window"
 *   grows the same frame, so nothing reloads. Touch screens and narrow windows
 *   go straight to the full window, because a swipe over the map moves the
 *   map and would trap the page.
 * - The demo belongs to the game's own repository, so nothing in it is edited.
 *   This script reaches into the frame (same address) and relies on: aoa.ready,
 *   aoa.goTo({bounds}), aoa.scene.hits with data.street, the scene's main
 *   camera, and the ids #city-name, #v-back, #read-asof and #minimap-panel.
 *   If one of them is renamed the town still opens; tools/town_check.py says
 *   what went missing.
 */
(function () {
    "use strict";

    // Where the town opens: every building on the street (its name in the
    // game, lowercase, up to the end of `street`), plus room around it in map
    // units (left, top, right, bottom) for the street's name and neighbors.
    var PLACES = {
        "town-hall": { street: "town square", pad: [3, 8, 6, 1] },
        "research": { street: "research appointments", pad: [3, 3, 9, 4] },
        "publications": { street: "publications", pad: [6, 4, 3, 3] },
        "creative-quarter": { street: "creative quarter", pad: [7, 5, 4, 4] }
    };
    // The same test as the caption's in custom.css.
    var FULL_ONLY = "(pointer: coarse), (max-width: 600px)";
    var LOAD_LIMIT = 120000;  // the whole download, on a slow phone
    var READY_LIMIT = 20000;  // after the download, until the map is drawn
    var INLINE_STYLE =
        "html.aoa-inline #city-name, html.aoa-inline #v-back, html.aoa-inline #minimap-panel" +
        " { display: none !important; }" +
        "html.aoa-inline #read-asof::before { content: none !important; }";

    function matches(query) {
        return !!window.matchMedia && window.matchMedia(query).matches;
    }

    function setUp(town) {
        var foot = town.querySelector(".aoa-foot");
        var closedNote = town.querySelector(".aoa-closed-note");
        var openNote = town.querySelector(".aoa-open-note");
        var fill = town.querySelector(".aoa-fill");
        var problem = town.querySelector(".aoa-problem");
        var frame = null;      // the open (or loading) town
        var opener = null;     // the button that opened it
        var place = "";        // where it opens
        var words = "";        // that button's own words, back when it is done
        var inline = false;    // opened inside the page, not straight to full
        var full = false;
        var grown = 1;         // how much "Fill the window" enlarged the map
        var hushed = [];       // what is inert behind the full window

        // ---- Opening ------------------------------------------------------

        function open(link) {
            if (frame) {
                if (!frame.classList.contains("is-shown")) {
                    settle();
                    claim(link);  // another place, pressed while it loads
                }
                return;
            }
            var started = Date.now();
            var loadedAt = 0;
            var mine = document.createElement("iframe");

            claim(link);
            frame = mine;
            inline = !matches(FULL_ONLY);
            problem.textContent = "";
            mine.className = "aoa-frame" + (inline ? "" : " is-full");
            mine.title = "My CV as a town";
            mine.src = link.href;
            mine.addEventListener("load", function () {
                loadedAt = loadedAt || Date.now();
            });
            town.appendChild(mine);

            (function wait() {
                var now = Date.now();
                if (ready(mine)) {
                    settle();
                    show();
                } else if (loadedAt ? !isTown(mine) || now - loadedAt > READY_LIMIT
                                    : now - started > LOAD_LIMIT) {
                    settle();
                    drop();
                    problem.textContent = "The town did not load. Please try again in a moment.";
                } else {
                    setTimeout(wait, 100);
                }
            })();
        }

        function claim(link) {
            place = link.getAttribute("data-place");
            opener = town.querySelector('.aoa-enter[data-place="' + place + '"]') || link;
            var label = opener.querySelector(".aoa-label");
            words = label.textContent;
            label.textContent = "Loading the town\u2026";
            opener.setAttribute("aria-busy", "true");
        }

        function settle() {
            opener.querySelector(".aoa-label").textContent = words;
            opener.removeAttribute("aria-busy");
        }

        // A missing demo answers with the site's "not found" page, which has no aoa.
        function isTown(f) {
            try {
                return !!f.contentWindow.aoa;
            } catch (e) {
                return false;
            }
        }

        function ready(f) {
            return isTown(f) && !!f.contentWindow.aoa.ready;
        }

        function show() {
            var win = frame.contentWindow;
            var doc = win.document;
            var style = doc.createElement("style");
            style.textContent = INLINE_STYLE;
            doc.head.appendChild(style);
            doc.documentElement.classList.toggle("aoa-inline", inline);
            win.addEventListener("wheel", onWheel, { capture: true, passive: true });
            win.addEventListener("click", onClick, true);
            if (!matches("(pointer: coarse)")) {
                pinchInSafari(win);
            }
            win.addEventListener("keydown", onKey, true);
            nameWayBack(doc);
            goTo(win);
            var here = stillHere();

            town.classList.add("is-open");
            closedNote.hidden = true;
            openNote.hidden = !inline;
            frame.classList.add("is-shown");
            if (!inline) {
                enterFull();
            } else if (here) {
                bringIntoView();
                win.focus();
            }
        }

        // False if they moved on down the page while it loaded.
        function stillHere() {
            var at = document.activeElement;
            var box = town.getBoundingClientRect();
            return (!at || at === document.body || town.contains(at)) &&
                box.bottom > 0 && box.top < window.innerHeight;
        }

        function goTo(win) {
            var spot = PLACES[place];
            try {
                var on = win.aoa.scene.hits.filter(function (hit) {
                    var street = hit.data && hit.data.street;
                    return typeof street === "string" &&
                        street.toLowerCase().indexOf(spot.street) === 0;
                });
                if (!on.length) {
                    return;
                }
                var xs = on.map(function (hit) { return hit.x; });
                var ys = on.map(function (hit) { return hit.y; });
                win.aoa.goTo({
                    bounds: {
                        x0: Math.min.apply(null, xs) - spot.pad[0],
                        y0: Math.min.apply(null, ys) - spot.pad[1],
                        x1: Math.max.apply(null, xs) + spot.pad[2],
                        y1: Math.max.apply(null, ys) + spot.pad[3]
                    }
                });
            } catch (e) {
                // The game changed: the town opens on its usual view instead.
            }
        }

        // Scroll only when part of the town or its caption is out of view.
        function bringIntoView() {
            var header = document.querySelector(".bd-header-article");
            var top = header ? header.getBoundingClientRect().bottom : 0;
            if (town.getBoundingClientRect().top < top ||
                foot.getBoundingClientRect().bottom > window.innerHeight) {
                town.scrollIntoView({
                    block: "start",
                    behavior: matches("(prefers-reduced-motion: reduce)") ? "auto" : "smooth"
                });
            }
        }

        // ---- Inside the frame ---------------------------------------------

        // In the page a plain wheel scrolls the page; with Ctrl or Command, or
        // a trackpad pinch (which most browsers send as Ctrl + wheel), it zooms.
        function onWheel(event) {
            if (!full && !event.ctrlKey && !event.metaKey) {
                event.stopPropagation();
            }
        }

        // Safari on a Mac sends a pinch as its own gesture events and would zoom
        // the whole page, so pass it to the map as Ctrl + wheel.
        function pinchInSafari(win) {
            var last = 1;
            win.addEventListener("gesturestart", function (event) {
                event.preventDefault();
                last = 1;
            }, { passive: false });
            win.addEventListener("gesturechange", function (event) {
                event.preventDefault();
                var map = win.document.querySelector("#game canvas");
                if (map && event.scale > 0) {
                    map.dispatchEvent(new win.WheelEvent("wheel", {
                        deltaY: -1000 * Math.log(event.scale / last),
                        clientX: event.clientX,
                        clientY: event.clientY,
                        ctrlKey: true,
                        bubbles: true,
                        cancelable: true
                    }));
                    last = event.scale;
                }
            }, { passive: false });
        }

        function onClick(event) {
            var link = event.target.closest && event.target.closest("a[href]");
            if (!link) {
                return;
            }
            if (link.id === "v-back" && full) {
                event.preventDefault();
                event.stopPropagation();
                askToLeaveFull();
            } else if (!link.target && link.getAttribute("href").charAt(0) !== "#") {
                link.target = "_top";  // the whole window, not the town's box
            }
        }

        // Escape first closes whatever the game has open; if nothing in the
        // game changed, it leaves the full window.
        function onKey(event) {
            if (event.key !== "Escape" || !full) {
                return;
            }
            var doc = frame.contentWindow.document;
            var before = openThings(doc);
            setTimeout(function () {
                if (full && frame && openThings(doc) === before) {
                    askToLeaveFull();
                }
            }, 0);
        }

        function openThings(doc) {
            var field = doc.activeElement && doc.activeElement.tagName === "INPUT";
            return doc.querySelectorAll("[hidden]").length + "|" + doc.body.className + "|" + field;
        }

        // In the full window the game's own back button closes it.
        function nameWayBack(doc) {
            var back = doc.getElementById("v-back");
            if (!back) {
                return;
            }
            var long = back.querySelector(".v-long");
            var short = back.querySelector(".v-short");
            if (long && short) {
                long.textContent = "\u2190 Back to page";
                short.textContent = "\u2190 Page";
            } else {
                back.textContent = "\u2190 Back to page";
            }
        }

        // ---- The full window ----------------------------------------------

        function enterFull() {
            if (full) {
                return;
            }
            full = true;
            var doc = frame.contentWindow.document;
            if (inline) {
                keepView(true, function () {
                    frame.classList.add("is-full");
                    doc.documentElement.classList.remove("aoa-inline");
                });
            }
            town.classList.add("is-full");
            document.documentElement.classList.add("aoa-locked");
            hush();
            if (!(history.state && history.state.aoaTown)) {
                history.pushState({ aoaTown: true }, "");  // so browser Back closes it
            }
            frame.contentWindow.focus();
        }

        function askToLeaveFull() {
            if (history.state && history.state.aoaTown) {
                history.back();  // popstate then closes it
            } else {
                leaveFull();
            }
        }

        function leaveFull() {
            if (!full) {
                return;
            }
            full = false;
            hushed.forEach(function (el) { el.inert = false; });
            hushed = [];
            document.documentElement.classList.remove("aoa-locked");
            town.classList.remove("is-full");
            if (inline) {
                var doc = frame.contentWindow.document;
                keepView(false, function () {
                    frame.classList.remove("is-full");
                    doc.documentElement.classList.add("aoa-inline");
                });
                fill.focus({ preventScroll: true });
            } else {
                drop();
                opener.focus({ preventScroll: true });
            }
        }

        // Resizing the frame leaves the map's view off center, so put back
        // the same middle, scaled to the new size.
        function keepView(growing, change) {
            var scene, cam, x, y, zoom, w, h;
            try {
                scene = frame.contentWindow.aoa.scene;
                cam = scene.cameras.main;
                x = cam.midPoint.x;
                y = cam.midPoint.y;
                zoom = cam.zoom;
                w = cam.width;
                h = cam.height;
            } catch (e) {
                cam = null;
            }
            change();
            if (!cam || !w || !h) {
                return;
            }
            var tries = 0;
            (function settle() {
                if (cam.width === w && cam.height === h) {
                    if (tries++ < 40) {
                        setTimeout(settle, 50);
                    }
                    return;
                }
                try {
                    var by = growing ? Math.min(cam.width / w, cam.height / h) : 1 / grown;
                    grown = growing ? by : 1;
                    cam.setZoom(zoom * by);
                    cam.centerOn(x, y);
                    scene.updateLabels();
                } catch (e) {
                    // The game changed: the view may sit off center.
                }
            })();
        }

        // Nothing behind the full window can be tabbed to or read out.
        function hush() {
            for (var el = frame; el && el !== document.body; el = el.parentElement) {
                Array.prototype.forEach.call(el.parentElement.children, function (other) {
                    if (other !== el && !other.inert && !/^(SCRIPT|STYLE|LINK)$/.test(other.tagName)) {
                        other.inert = true;
                        hushed.push(other);
                    }
                });
            }
        }

        // Back to the carousel.
        function drop() {
            if (frame) {
                frame.remove();
                frame = null;
            }
            town.classList.remove("is-open");
            closedNote.hidden = false;
            openNote.hidden = true;
        }

        // ---- Wiring -------------------------------------------------------

        town.querySelectorAll("a[data-place]").forEach(function (link) {
            link.addEventListener("click", function (event) {
                if (event.defaultPrevented || event.ctrlKey || event.metaKey ||
                    event.shiftKey || event.altKey) {
                    return;  // the end of a swipe, or a new tab was asked for
                }
                event.preventDefault();
                open(link);
            });
        });
        town.querySelectorAll(".aoa-enter").forEach(function (link) {
            link.setAttribute("role", "button");
            link.addEventListener("keydown", function (event) {
                if (event.key === " ") {
                    event.preventDefault();
                    link.click();
                }
            });
        });
        fill.addEventListener("click", enterFull);
        document.addEventListener("keydown", function (event) {
            if (event.key === "Escape" && full) {
                // Focus slipped out of the town: put it back and pass the key on.
                var win = frame.contentWindow;
                win.focus();
                win.document.body.dispatchEvent(new win.KeyboardEvent("keydown", {
                    key: "Escape", code: "Escape", bubbles: true, cancelable: true
                }));
            }
        });
        // Back from a link followed in the full window: the page is new and the
        // town closed, so step off the entry that stood for it.
        if (history.state && history.state.aoaTown) {
            history.back();
        }
        window.addEventListener("popstate", function (event) {
            var wanted = !!(event.state && event.state.aoaTown);
            if (full && !wanted) {
                leaveFull();
            } else if (!full && wanted && frame && inline) {
                enterFull();  // browser Forward
            }
        });
    }

    document.addEventListener("DOMContentLoaded", function () {
        document.querySelectorAll(".aoa-town").forEach(setUp);
    });
})();
