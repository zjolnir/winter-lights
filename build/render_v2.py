import shutil
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import chrome

shutil.copy2(ROOT / "index.html", ROOT / "圣诞树-互动版.html")

prev = HERE / "preview_v2.html"
out = HERE / "shots_v2"
out.mkdir(exist_ok=True)

cases = [
    ("phone-intro", "paused=1&intro=1&t=1.2&w=390&h=844", (390, 844)),
    ("phone-igniting", "paused=1&skipIntro=1&reveal=0.58&t=2.0&yaw=0.22&w=390&h=844", (390, 844)),
    ("phone-hero", "paused=1&t=3.2&yaw=0.22&w=390&h=844", (390, 844)),
    ("phone-wish", "paused=1&t=3.2&open=0&w=390&h=844", (390, 844)),
    ("phone-finale", "paused=1&t=3.2&finale=1&w=390&h=844", (390, 844)),
    ("phone-landscape", "paused=1&t=3.2&yaw=0.22&w=844&h=390", (844, 390)),
    ("phone-small", "paused=1&t=3.2&yaw=0.22&w=320&h=568", (320, 568)),
    ("desktop-hero", "paused=1&t=3.2&yaw=0.22&w=1280&h=800", (1280, 800)),
]

for name, query, sz in cases:
    target = out / f"{name}.png"
    errs = chrome.shot(prev, target, query=query, size=(max(520, sz[0]), max(420, sz[1])), budget=2500)
    Image.open(target).crop((0, 0, sz[0], sz[1])).save(target)
    print(name, "errors:", errs or "none")
