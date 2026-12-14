#!/usr/bin/env python3
"""Targeted probes for multi-lens-review (live mode). Complements explore.py.

Each probe tests one pattern from references/patterns.md and writes candidates, never findings:
  numbers   C1  numeric fields: try -1, 0, huge, other decimal separator; report values that are
                silently changed or dropped (no aria-invalid, no visible message)
  escape    E1  click buttons that open dialogs, press Escape, report dialogs that stay open
  exports   D1  click export/download controls, open every downloaded file (csv, txt, json, xlsx,
                pdf) and list words that do not fit the expected page language
  lang      D2  type a marker into a text field, press the language switch, report whether the page
                (URL/hash) and the typed text survived

Usage:
  python3 probes.py --url URL --out DIR [--pages "#forms,#field"] [--probes numbers,escape,exports,lang]
                    [--expect-lang en] [--lang-switch "Türkçe"] [--viewport 1350x900] [--max 40]
--pages: hash fragments or visible texts to click before probing (each probed in a fresh page).
--storage-state: exports and many dialogs need data. After creating sample data in your own Playwright
  session, save it with context.storage_state(path="state.json") and pass it here.
Output: DIR/probes.json and DIR/downloads/. Needs playwright, openpyxl, pypdf.
"""
import argparse
import csv
import io
import json
import pathlib
import re

from playwright.sync_api import sync_playwright

EXPORT_RE = re.compile(r"export|download|excel|xlsx|csv|pdf|print|report|backup|indir|dışa aktar|aktar|yedek|rapor|yazdır", re.I)
DANGER_RE = re.compile(r"delete|remove|clear|reset|sil|temizle|sıfırla|kaldır|log ?out|sign ?out|çıkış", re.I)
DIALOG_SEL = "dialog[open], [role=dialog]:visible, [role=alertdialog]:visible, .modal:visible, .dlg:visible"
NUM_TRIES = ["-1", "0", "999999999", "1,5", "1.5"]
NON_ASCII_WORD = re.compile(r"\S*[^\x00-\x7F -⯿ -¿×÷\U0001F000-\U0001FFFF€]\S*")


def text_of(path: pathlib.Path) -> str:
    suf = path.suffix.lower()
    try:
        if suf in (".csv", ".txt", ".json", ".md", ".html", ".xml", ".vzetud"):
            return path.read_text(encoding="utf-8", errors="replace")
        if suf in (".xlsx", ".xlsm"):
            import openpyxl
            wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
            out = []
            for ws in wb.worksheets:
                out.append(f"[sheet {ws.title}]")
                for row in ws.iter_rows(values_only=True):
                    out.append(" ".join(str(v) for v in row if v is not None))
            return "\n".join(out)
        if suf == ".pdf":
            from pypdf import PdfReader
            return "\n".join((p.extract_text() or "") for p in PdfReader(str(path)).pages)
        if suf == ".zip" or path.read_bytes()[:2] == b"PK":
            import zipfile
            z = zipfile.ZipFile(path)
            return "\n".join(f"[{n}] " + z.read(n).decode("utf-8", "replace") for n in z.namelist()
                             if n.endswith((".json", ".csv", ".txt", ".xml")))[:200000]
    except Exception as e:  # noqa: BLE001
        return f"<could not read: {e}>"
    return ""


def open_page(browser, url, vp, target, state=None, locale=None):
    w, h = map(int, vp.split("x"))
    kw = {"storage_state": state} if state else {}
    if locale:
        kw["locale"] = locale
    ctx = browser.new_context(viewport={"width": w, "height": h}, accept_downloads=True, **kw)
    page = ctx.new_page()
    page.goto(url, wait_until="networkidle")
    if target:
        if target.startswith("#"):
            page.goto(url.split("#")[0] + target, wait_until="networkidle")
        else:
            try:
                page.get_by_text(target, exact=False).first.click(timeout=3000)
            except Exception:  # noqa: BLE001
                pass
        page.wait_for_timeout(600)
    return ctx, page


def probe_numbers(page, maxn):
    res = []
    fields = page.locator("input[type=number]:visible, input[inputmode=decimal]:visible, input[inputmode=numeric]:visible")
    for i in range(min(fields.count(), maxn)):
        f = fields.nth(i)
        label = f.evaluate("""e => (e.labels && e.labels[0] ? e.labels[0].innerText : '') || e.getAttribute('aria-label') || e.name || e.id || e.placeholder || ''""").strip()[:60]
        for v in NUM_TRIES:
            try:
                before_msgs = page.locator("[role=alert]:visible, .error:visible, .err:visible, [aria-invalid=true]").count()
                f.fill(v, timeout=1500)
                f.press("Tab", timeout=1500)
                page.wait_for_timeout(150)
                after = f.input_value(timeout=1500)
                invalid = f.get_attribute("aria-invalid") == "true" or f.evaluate("e => !e.checkValidity()")
                msgs = page.locator("[role=alert]:visible, .error:visible, .err:visible, [aria-invalid=true]").count()
                silent = (after.replace(",", ".") != v.replace(",", ".")) and not invalid and msgs <= before_msgs
                if silent:
                    res.append({"field": label, "typed": v, "now": after, "pattern": "C1 silently changed"})
            except Exception:  # noqa: BLE001
                break
    return res


def probe_escape(page, maxn, reset):
    """Open each button on the page from a fresh load of that page; if a dialog appears, press Escape."""
    res = []
    reset(page)
    labels = []
    btns = page.locator("button:visible")
    for i in range(btns.count()):
        try:
            labels.append((btns.nth(i).inner_text(timeout=500) or btns.nth(i).get_attribute("aria-label") or "").strip())
        except Exception:  # noqa: BLE001
            labels.append("")
    checked = 0
    for i, label in enumerate(labels[:maxn * 2]):
        if checked >= maxn or not label or EXPORT_RE.search(label) or DANGER_RE.search(label):
            continue
        try:
            reset(page)
            b = page.locator("button:visible").nth(i)
            if (b.inner_text(timeout=500) or "").strip() != label:
                continue
            b.click(timeout=1500)
            page.wait_for_timeout(400)
            if page.locator(DIALOG_SEL).count():
                checked += 1
                page.keyboard.press("Escape")
                page.wait_for_timeout(300)
                still = page.locator(DIALOG_SEL).count() > 0
                if still:
                    res.append({"button": label[:50], "pattern": "E1 Escape does not close the dialog"})
        except Exception:  # noqa: BLE001
            continue
    return res + [{"dialogs_checked": checked}]


WORD = re.compile(r"[^\W\d_]{3,}", re.U)


def vocab(browser, url, targets, vp, locale=None):
    """Lower-cased words visible on url and on each target page."""
    words = set()
    for t in [""] + targets:
        ctx, page = open_page(browser, url, vp, t, locale=locale)
        try:
            words |= {w.lower() for w in WORD.findall(page.inner_text("body"))}
        except Exception:  # noqa: BLE001
            pass
        ctx.close()
    return words


def probe_exports(page, out, expect_lang, maxn, leak=None):
    res = []
    dl = out / "downloads"
    dl.mkdir(parents=True, exist_ok=True)
    ctrls = page.locator("button:visible, a:visible")
    seen = 0
    for i in range(ctrls.count()):
        if seen >= maxn:
            break
        c = ctrls.nth(i)
        try:
            label = (c.inner_text(timeout=800) or c.get_attribute("aria-label") or c.get_attribute("title") or "").strip()
        except Exception:  # noqa: BLE001
            continue
        if not EXPORT_RE.search(label):
            continue
        seen += 1
        try:
            with page.expect_download(timeout=10000) as d:
                c.click(timeout=2000)
            f = d.value
            path = dl / f.suggested_filename
            f.save_as(str(path))
            txt = text_of(path)
            item = {"control": label[:50], "file": path.name, "chars": len(txt)}
            words = set()
            if expect_lang == "en":
                words |= set(w for w in NON_ASCII_WORD.findall(txt + " " + path.name) if not w.startswith("<"))
            if leak:
                words |= {w for w in WORD.findall(txt + " " + path.stem.replace("_", " ")) if w.lower() in leak}
            if words:
                item.update({"pattern": "D1 words from the other UI language in export", "words": sorted(words)[:40]})
            res.append(item)
        except Exception as e:  # noqa: BLE001
            res.append({"control": label[:50], "note": "no download (" + str(e).split("\n")[0][:80] + ")"})
    return res


def probe_lang(page, switch_text):
    marker = "zz-probe-123"
    box = page.locator("input[type=text]:visible, input:not([type]):visible, textarea:visible").first
    typed = False
    try:
        box.fill(marker, timeout=1500)
        typed = True
    except Exception:  # noqa: BLE001
        pass
    before = page.url
    try:
        page.get_by_text(switch_text, exact=False).first.click(timeout=3000)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(800)
    except Exception as e:  # noqa: BLE001
        return {"error": str(e).split("\n")[0][:120]}
    after = page.url
    kept = marker in (page.content() if typed else "")
    has_val = page.evaluate(f"() => [...document.querySelectorAll('input,textarea')].some(e => e.value === '{marker}')") if typed else None
    r = {"url_before": before, "url_after": after, "same_place": before.split("#")[-1] == after.split("#")[-1] or before == after,
         "typed_text_kept": bool(has_val or kept) if typed else "no text field"}
    if not r["same_place"] or r["typed_text_kept"] is False:
        r["pattern"] = "D2 language switch loses place or data"
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pages", default="")
    ap.add_argument("--probes", default="numbers,escape,exports,lang")
    ap.add_argument("--expect-lang", default="")
    ap.add_argument("--lang-switch", default="")
    ap.add_argument("--viewport", default="1350x900")
    ap.add_argument("--max", type=int, default=40)
    ap.add_argument("--other-url", default="", help="the same app in its other UI language; its words that never appear in this language are searched for in exports")
    ap.add_argument("--other-locale", default="", help="browser locale for --other-url, e.g. tr-TR (apps often redirect by browser language)")
    ap.add_argument("--storage-state", default="", help="Playwright storage state JSON with data the reviewer created (exports need data)")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    targets = [""] + [t.strip() for t in a.pages.split(",") if t.strip()]
    probes = a.probes.split(",")
    report = {"url": a.url, "pages": {}}
    with sync_playwright() as p:
        b = p.chromium.launch()
        leak = None
        if a.other_url and "exports" in probes:
            pt = [t for t in targets if t.startswith("#")]
            leak = vocab(b, a.other_url, pt, a.viewport, a.other_locale or None) - vocab(b, a.url, pt, a.viewport)
            report["leak_vocab_size"] = len(leak)
        for t in targets:
            key = t or "(start)"
            report["pages"][key] = {}
            for pr in probes:
                if pr == "lang" and not a.lang_switch:
                    continue
                ctx, page = open_page(b, a.url, a.viewport, t, a.storage_state or None)
                try:
                    if pr == "numbers":
                        report["pages"][key]["numbers"] = probe_numbers(page, a.max)
                    elif pr == "escape":
                        def reset(pg, t=t):
                            pg.goto(a.url.split("#")[0] + (t if t.startswith("#") else ""), wait_until="networkidle")
                            if t and not t.startswith("#"):
                                try:
                                    pg.get_by_text(t, exact=False).first.click(timeout=2000)
                                    pg.wait_for_timeout(400)
                                except Exception:  # noqa: BLE001
                                    pass
                        report["pages"][key]["escape"] = probe_escape(page, a.max, reset)
                    elif pr == "exports":
                        report["pages"][key]["exports"] = probe_exports(page, out, a.expect_lang, a.max, leak)
                    elif pr == "lang":
                        report["pages"][key]["lang"] = probe_lang(page, a.lang_switch)
                except Exception as e:  # noqa: BLE001
                    report["pages"][key][pr] = {"error": str(e).split("\n")[0][:160]}
                ctx.close()
        b.close()
    (out / "probes.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    flagged = sum(1 for pg in report["pages"].values() for v in pg.values()
                  for x in (v if isinstance(v, list) else [v]) if isinstance(x, dict) and "pattern" in x and x["pattern"] != "ok")
    print(json.dumps({"pages": len(targets), "flagged_candidates": flagged, "out": str(out / "probes.json")}))


if __name__ == "__main__":
    main()
