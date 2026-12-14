#!/usr/bin/env python3
"""Small helpers for the verifier (multi-lens-review, live mode).

  python3 verify.py axnames URL [--viewport 1350x900] [--click "text"]
      Controls whose accessible name is empty, from Chromium's computed accessibility tree.
  python3 verify.py filetext PATH [--grep WORD ...]
      Text of a downloaded csv/txt/json/xlsx/pdf/zip file, or only the lines containing WORDs.
  python3 verify.py shot URL OUT.png [--viewport 390x844] [--click "text" ...]
      Fresh context, optional clicks by visible text, full-page screenshot.

Import them too: from verify import fresh_page, ax_unnamed, file_text
"""
import argparse
import pathlib
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from explore import ax_unnamed  # noqa: E402
from probes import text_of as file_text  # noqa: E402


def fresh_page(p, url, viewport="1350x900", locale=None, storage_state=None):
    w, h = map(int, viewport.split("x"))
    kw = {"viewport": {"width": w, "height": h}, "accept_downloads": True}
    if locale:
        kw["locale"] = locale
    if storage_state:
        kw["storage_state"] = storage_state
    b = p.chromium.launch()
    ctx = b.new_context(**kw)
    page = ctx.new_page()
    page.goto(url, wait_until="networkidle")
    return b, ctx, page


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a1 = sub.add_parser("axnames")
    a1.add_argument("url")
    a1.add_argument("--viewport", default="1350x900")
    a1.add_argument("--click", action="append", default=[])
    a2 = sub.add_parser("filetext")
    a2.add_argument("path")
    a2.add_argument("--grep", nargs="*", default=[])
    a3 = sub.add_parser("shot")
    a3.add_argument("url")
    a3.add_argument("out")
    a3.add_argument("--viewport", default="1350x900")
    a3.add_argument("--click", action="append", default=[])
    a = ap.parse_args()
    if a.cmd == "filetext":
        txt = file_text(pathlib.Path(a.path))
        if a.grep:
            for line in txt.splitlines():
                if any(g.lower() in line.lower() for g in a.grep):
                    print(line)
        else:
            print(txt)
        return
    with sync_playwright() as p:
        b, ctx, page = fresh_page(p, a.url, a.viewport)
        for t in a.click:
            page.get_by_text(t, exact=False).first.click(timeout=3000)
            page.wait_for_timeout(500)
        if a.cmd == "axnames":
            for n in ax_unnamed(page):
                print(n["role"], "|", n["html"])
        else:
            page.screenshot(path=a.out, full_page=True)
            print(a.out)
        b.close()


if __name__ == "__main__":
    main()
