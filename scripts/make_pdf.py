"""Print the printable version of the guide (print_page/) to PDF.

Run after `mkdocs build`. Serves the built site from site/ on a local port,
opens print_page/ in headless Chromium, waits for MathJax to finish, and
prints to PDF.

Usage:
    python scripts/make_pdf.py OUTPUT.pdf

Needs: pip install playwright && playwright install chromium
"""
import functools
import http.server
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

out = Path(sys.argv[1] if len(sys.argv) > 1 else "pySTXM-guide.pdf").resolve()
site = Path(__file__).resolve().parent.parent / "site"
if not (site / "print_page" / "index.html").exists():
    sys.exit("site/print_page/index.html not found; run `mkdocs build` first.")

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(site))
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_address[1]}/print_page/"

footer = (
    '<div style="font-size:8px;width:100%;text-align:center;color:#555;">'
    'Guide to pySTXM on the CLS SM Ambient STXM — page '
    '<span class="pageNumber"></span> of <span class="totalPages"></span></div>'
)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(url, wait_until="networkidle")
    # Wait until MathJax has loaded and typeset every equation.
    page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise", timeout=60000)
    page.evaluate("MathJax.startup.promise.then(() => MathJax.typesetPromise())")
    page.emulate_media(media="print")
    page.pdf(
        path=str(out),
        format="Letter",
        print_background=True,
        margin={"top": "18mm", "bottom": "18mm", "left": "15mm", "right": "15mm"},
        display_header_footer=True,
        header_template="<div></div>",
        footer_template=footer,
    )
    browser.close()

server.shutdown()
print(f"Wrote {out}")
