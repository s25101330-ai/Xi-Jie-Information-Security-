"""Print an HTML file to PDF with headless Edge or Chrome (no extra Python packages).

Usage:  python html_to_pdf.py paper.html out.pdf

Honors CSS @page size/margins and @page margin boxes (running headers, page numbers),
which Chromium supports from version 131. Browser header/footer is turned off.
"""
import os, shutil, subprocess, sys, time
from pathlib import Path

CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_browser():
    for c in CANDIDATES:
        if os.path.exists(c):
            return c
    for name in ("msedge", "google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    sys.exit("No Edge/Chrome/Chromium found: install one, or print the HTML to PDF from a browser by hand.")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    cmd = [find_browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
           "--virtual-time-budget=5000", f"--print-to-pdf={out}", src.as_uri()]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    for _ in range(20):  # the browser can return before the file is flushed
        if out.exists() and out.stat().st_size > 0:
            break
        time.sleep(0.5)
    if not out.exists():
        sys.exit("PDF was not written. Try running the browser command by hand to see its error.")
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
