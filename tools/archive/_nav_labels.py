from pathlib import Path
import re
t = Path(r"c:\Clipper\web\index.html").read_text(encoding="utf-8")
# find where nav items are built
for pat in ["Home", "All videos", "Make clips", "navItems", "drawNav", "label:", '"Home"', "Streamers"]:
    print(pat, t.find(pat))
# extract nav build
m = re.search(r"function drawNav[\s\S]{0,2500}", t)
print(m.group(0)[:2000] if m else "no drawNav")
m2 = re.search(r"const NAV[\s\S]{0,1500}|NAV\s*=\s*\[[\s\S]{0,1500}", t)
print("---")
print(m2.group(0)[:1500] if m2 else "no NAV")
