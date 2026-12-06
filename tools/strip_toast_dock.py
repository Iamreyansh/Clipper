from pathlib import Path
import re

p = Path(__file__).resolve().parents[1] / "web" / "index.html"
t = p.read_text(encoding="utf-8")
t2, n = re.subn(
    r'<div class="island-app-dock"[^>]*>.*?</div>\s*',
    "",
    t,
    count=1,
    flags=re.S,
)
print("dock removed", n)
t2 = t2.replace(
    ".island-app-dock{position:fixed;right:16px;bottom:16px;z-index:80;display:flex;flex-direction:column;gap:12px;align-items:flex-end;pointer-events:none}\n.island-app-dock>*{pointer-events:auto}\n",
    "",
)
p.write_text(t2, encoding="utf-8")
print("island-app-toasts left:", "island-app-toasts" in t2)
