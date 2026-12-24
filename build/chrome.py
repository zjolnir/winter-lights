"""Thin wrapper around headless Chrome, used for screenshots and for exporting frames."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def launch(page, *flags, query="", budget=4000, size=(1280, 800), timeout=180):
    url = Path(page).resolve().as_uri() + (("?" + query) if query else "")
    with tempfile.TemporaryDirectory() as profile:
        cmd = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
               f"--user-data-dir={profile}", f"--window-size={size[0]},{size[1]}",
               f"--virtual-time-budget={budget}", "--allow-file-access-from-files", *flags, url]
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)


def shot(page, out, *flags, **kw):
    r = launch(page, f"--screenshot={Path(out).resolve()}", *flags, **kw)
    errs = [l for l in r.stderr.splitlines() if "CONSOLE" in l or "Uncaught" in l]
    return errs


def dom(page, *flags, **kw):
    kw.setdefault("size", (800, 600))
    kw.setdefault("budget", 2000)
    return launch(page, "--dump-dom", *flags, **kw).stdout


def frames(page, **kw):
    html = dom(page, **kw)
    m = re.search(r'<pre id="frames">(.*?)</pre>', html, re.S)
    if not m:
        raise SystemExit("no frames in output:\n" + html[:2000])
    return json.loads(m.group(1))
