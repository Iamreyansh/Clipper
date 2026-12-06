"""Smoke checks for the signed-in shell after the Mac dock overhaul.

No server needed — reads web/index.html on disk."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / "web" / "index.html").read_text(encoding="utf-8")
fails = []


def check(name: str, ok: bool) -> None:
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


check("dock CSS marker present", "DOCK V3" in html)
check("main navigation aria label", 'aria-label="Main navigation"' in html)
check("drawer menu button removed", 'data-act="menu"' not in html and "menuBtn" not in html)
check("collapse sidebar removed", 'data-act="collapse"' not in html and "collapseBtn" not in html)
check("scrim drawer removed", 'class="scrim"' not in html)
check("dock nav uses aria-label", 'aria-label="${esc(label)}"' in html)
check("tour clears Mac dock", "dock = 96" in html)
check("primary CTA renamed", "Cut now" in html)
check("orange primary hover overridden", "Kill PeakCut orange leftovers" in html)
check("no Arabic speech model UI string for ar-only download path", "ASR_MODEL_AR" not in html)

print("ALL PASSED" if not fails else f"{len(fails)} FAILED: {', '.join(fails)}")
sys.exit(1 if fails else 0)
