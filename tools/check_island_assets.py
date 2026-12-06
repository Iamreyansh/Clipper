from pathlib import Path
import re
import urllib.request

assets = Path(r"c:\Clipper\web\islands\dist\assets")
print("built:", [p.name for p in assets.iterdir()])
html = urllib.request.urlopen("http://127.0.0.1:8765/app").read().decode("utf-8", "replace")
print("linked:", re.findall(r'/islands/assets/[^"\']+', html))
for f in ["mount.css", "app.css", "Seek.css", "proxy.css"]:
    try:
        urllib.request.urlopen(f"http://127.0.0.1:8765/islands/assets/{f}")
        print(f, "ok")
    except Exception as e:
        print(f, "fail", e)
