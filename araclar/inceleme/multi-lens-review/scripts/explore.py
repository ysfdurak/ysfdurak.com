#!/usr/bin/env python3
"""Evidence collector for multi-lens-review (live mode).

Drives a real Chromium with Playwright and writes machine evidence that a review can cite:
  - audits per viewport: controls without an accessible name (computed by the browser's own
    accessibility tree, not guessed), horizontal overflow, small tap targets, images without alt,
    words in the page that do not fit the page language (optional)
  - console errors, uncaught page errors, failed requests and HTTP >= 400 responses
  - a seeded random walk ("chaos user"): clicks, tab switches, edge-case inputs, back button,
    double clicks; each step is logged, and every new error is tied to the step that caused it
  - screenshots for every viewport and for every step that raised an error

Same URL + same seed = same walk, so every finding has a reproduction recipe.

Usage:
  python3 explore.py --url http://localhost:8080/ --out ./evidence [--seed 7] [--steps 60]
                     [--viewports 390x844,1350x900] [--expect-lang en] [--start-click "Try it"]
Needs: pip install playwright && python3 -m playwright install chromium
"""
import argparse
import json
import pathlib
import random
import re
import sys
import time
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

EDGE_VALUES = ["", " ", "0", "-1", "1e9", "999999999999", "0.0001", "1,5", "abc",
               "Ünïcödé ğüşİ 😀", "<b>x</b>", "' OR 1=1 --", "x" * 300, "2099-12-31", "1900-01-01"]
NAMED_ROLES = {"button", "link", "textbox", "combobox", "checkbox", "radio", "tab", "menuitem",
               "switch", "slider", "spinbutton", "searchbox", "listbox", "option"}


def ax_unnamed(page):
    """Controls whose computed accessible name is empty, from Chromium's own accessibility tree."""
    cdp = page.context.new_cdp_session(page)
    nodes = cdp.send("Accessibility.getFullAXTree")["nodes"]
    out = []
    for n in nodes:
        if n.get("ignored"):
            continue
        role = (n.get("role") or {}).get("value", "")
        name = ((n.get("name") or {}).get("value") or "").strip()
        if role in NAMED_ROLES and not name:
            bid = n.get("backendDOMNodeId")
            html = ""
            if bid:
                try:
                    obj = cdp.send("DOM.resolveNode", {"backendNodeId": bid})["object"]
                    html = cdp.send("Runtime.callFunctionOn", {
                        "objectId": obj["objectId"],
                        "functionDeclaration": "function(){return this.outerHTML ? this.outerHTML.slice(0,240) : ''}",
                        "returnByValue": True})["result"].get("value", "")
                except Exception:
                    pass
            out.append({"role": role, "html": html})
    cdp.detach()
    return out


AUDIT_JS = r"""
(expectLang) => {
  const vw = innerWidth, res = {};
  const se = document.scrollingElement;
  res.horizontal_overflow_px = Math.max(0, se.scrollWidth - se.clientWidth);
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  res.overflowing = [...document.querySelectorAll('body *')].filter(e => vis(e) && e.getBoundingClientRect().right > vw + 1 && !e.closest('[style*="overflow"]'))
    .slice(0, 12).map(e => ({tag: e.tagName.toLowerCase(), text: (e.innerText||'').trim().slice(0,60), right: Math.round(e.getBoundingClientRect().right)}));
  res.small_targets = [...document.querySelectorAll('a[href],button,input,select,[role=button],[role=tab]')].filter(vis)
    .filter(e => { const r = e.getBoundingClientRect(); return r.width < 24 || r.height < 24; })
    .slice(0, 15).map(e => ({tag: e.tagName.toLowerCase(), text: (e.innerText||e.value||e.getAttribute('aria-label')||'').trim().slice(0,40), w: Math.round(e.getBoundingClientRect().width), h: Math.round(e.getBoundingClientRect().height)}));
  res.img_no_alt = [...document.images].filter(i => vis(i) && !i.hasAttribute('alt')).slice(0,10).map(i => i.src.slice(-80));
  res.lang = document.documentElement.lang;
  res.title = document.title;
  if (expectLang === 'en') {
    const words = (document.body.innerText.match(/\S*[^\x00-\x7F -⯿ -¿×÷\u{1F000}-\u{1FFFF}]\S*/gu) || []);
    res.non_ascii_words = [...new Set(words)].slice(0, 40);
  }
  res.visible_text_chars = document.body.innerText.length;
  return res;
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--steps", type=int, default=60)
    ap.add_argument("--viewports", default="390x844,1350x900")
    ap.add_argument("--expect-lang", default="")
    ap.add_argument("--start-click", default="", help="text of an element to click after load (e.g. a demo button)")
    a = ap.parse_args()

    out = pathlib.Path(a.out)
    (out / "shots").mkdir(parents=True, exist_ok=True)
    origin = urlparse(a.url).netloc
    rnd = random.Random(a.seed)
    ev = {"meta": {"url": a.url, "seed": a.seed, "steps": a.steps, "started": time.strftime("%Y-%m-%d %H:%M:%S")},
          "viewports": {}, "walk": [], "errors": []}
    step_ref = {"i": -1}

    def err(kind, text, extra=None):
        e = {"step": step_ref["i"], "kind": kind, "text": str(text)[:500]}
        if extra:
            e.update(extra)
        ev["errors"].append(e)

    with sync_playwright() as p:
        b = p.chromium.launch()
        for vp in a.viewports.split(","):
            w, h = map(int, vp.split("x"))
            ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=w < 600, has_touch=w < 600)
            page = ctx.new_page()
            page.on("console", lambda m: m.type == "error" and err("console", m.text))
            page.on("pageerror", lambda e: err("pageerror", e))
            page.on("requestfailed", lambda r: err("requestfailed", r.url, {"failure": r.failure}))
            page.on("response", lambda r: r.status >= 400 and err("http", f"{r.status} {r.url}"))
            page.on("dialog", lambda d: (err("dialog", f"{d.type}: {d.message}"), d.dismiss()))
            page.goto(a.url, wait_until="networkidle")
            if a.start_click:
                try:
                    page.get_by_text(a.start_click, exact=False).first.click(timeout=3000)
                    page.wait_for_timeout(1200)
                except Exception as e:
                    err("start_click", e)
            shot = f"shots/start-{vp}.png"
            page.screenshot(path=str(out / shot), full_page=True)
            audit = page.evaluate(AUDIT_JS, a.expect_lang)
            audit["unnamed_controls"] = ax_unnamed(page)
            audit["screenshot"] = shot
            ev["viewports"][vp] = audit
            ctx.close()

        # Seeded random walk on the first (smallest) viewport: the "chaos user".
        w, h = map(int, a.viewports.split(",")[0].split("x"))
        ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=w < 600, has_touch=w < 600)
        page = ctx.new_page()
        page.on("console", lambda m: m.type == "error" and err("console", m.text))
        page.on("pageerror", lambda e: err("pageerror", e))
        page.on("response", lambda r: r.status >= 400 and err("http", f"{r.status} {r.url}"))
        page.on("dialog", lambda d: (err("dialog", f"{d.type}: {d.message}"), d.dismiss()))
        page.goto(a.url, wait_until="networkidle")
        if a.start_click:
            try:
                page.get_by_text(a.start_click, exact=False).first.click(timeout=3000)
            except Exception:
                pass
        for i in range(a.steps):
            step_ref["i"] = i
            n_err = len(ev["errors"])
            cands = page.locator("button:visible, a[href]:visible, [role=tab]:visible, input:visible, select:visible, textarea:visible")
            count = cands.count()
            action = {"step": i, "url": page.url}
            try:
                r = rnd.random()
                if urlparse(page.url).netloc != origin or count == 0:
                    page.goto(a.url, wait_until="networkidle")
                    action["do"] = "restart"
                elif r < 0.05:
                    page.go_back(timeout=3000)
                    action["do"] = "back"
                    if urlparse(page.url).netloc != origin:
                        page.goto(a.url, wait_until="networkidle")
                else:
                    k = rnd.randrange(count)
                    el = cands.nth(k)
                    tag = el.evaluate("e => e.tagName.toLowerCase()")
                    typ = (el.get_attribute("type") or "").lower()
                    label = el.evaluate("e => (e.getAttribute('aria-label') || e.innerText || e.value || e.name || e.id || '').trim().slice(0,60)")
                    action.update({"tag": tag, "type": typ, "label": label})
                    href = el.get_attribute("href") or ""
                    if tag == "a" and href.startswith("http") and urlparse(href).netloc != origin:
                        action["do"] = "skip-external"
                    elif typ in ("file", "submit") and tag == "input":
                        action["do"] = "skip-" + typ
                    elif tag in ("input", "textarea") and typ not in ("checkbox", "radio", "button", "range", "color"):
                        v = rnd.choice(EDGE_VALUES)
                        el.fill(v, timeout=2000)
                        el.press("Enter", timeout=2000)
                        action.update({"do": "fill", "value": v[:40]})
                    elif tag == "select":
                        opts = el.locator("option").all_inner_texts()
                        if opts:
                            choice = rnd.choice(opts)
                            el.select_option(label=choice, timeout=2000)
                            action.update({"do": "select", "value": choice[:40]})
                    else:
                        if rnd.random() < 0.15:
                            el.dblclick(timeout=2000)
                            action["do"] = "dblclick"
                        else:
                            el.click(timeout=2000)
                            action["do"] = "click"
                page.wait_for_timeout(350)
                if urlparse(page.url).netloc != origin:
                    page.goto(a.url, wait_until="networkidle")
            except Exception as e:
                msg = str(e)
                action["fail"] = msg.split("\n")[0][:160]
                why = [l.strip() for l in msg.split("\n") if any(k in l for k in ("intercepts pointer", "not visible", "not enabled", "outside of the viewport", "not stable"))]
                if why:
                    action["blocked_by"] = why[-1][:200]
            new = ev["errors"][n_err:]
            if new:
                shot = f"shots/step-{i:03d}.png"
                try:
                    page.screenshot(path=str(out / shot))
                    action["screenshot"] = shot
                except Exception:
                    pass
                action["new_errors"] = len(new)
            ev["walk"].append(action)
        step_ref["i"] = -1
        try:
            ev["end_audit"] = page.evaluate(AUDIT_JS, a.expect_lang)
            page.screenshot(path=str(out / "shots/walk-end.png"), full_page=True)
        except Exception:
            pass
        b.close()

    (out / "evidence.json").write_text(json.dumps(ev, ensure_ascii=False, indent=1), encoding="utf-8")
    s = {vp: {"unnamed": len(v["unnamed_controls"]), "overflow_px": v["horizontal_overflow_px"],
              "small_targets": len(v["small_targets"])} for vp, v in ev["viewports"].items()}
    print(json.dumps({"viewports": s, "errors": len(ev["errors"]), "walk_steps": len(ev["walk"]),
                      "steps_with_errors": sum(1 for x in ev["walk"] if x.get("new_errors"))}, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
