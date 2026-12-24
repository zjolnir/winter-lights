import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import chrome

html = chrome.dom(HERE / "test_v2.html", size=(520, 860), budget=3000)
m = re.search(r'<pre id="log">(.*?)</pre>', html, re.S)
text = m.group(1).strip() if m else "NO LOG"
print(text)
lines = [l for l in text.splitlines() if l.strip()]
ok = bool(lines) and all(l.startswith("PASS") for l in lines)
sys.exit(0 if ok else 1)
