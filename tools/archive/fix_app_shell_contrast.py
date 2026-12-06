"""Fix unreadable selected nav, hero background, and side-foot to match Wowww craft."""
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "web" / "index.html"
t = p.read_text(encoding="utf-8")

old_start = t.find(".nav-item.on{color:#fff}.nav-item.on svg{color:#fff}")
if old_start < 0:
    # already patched? try wowww marker
    old_start = t.find("/* Wowww dark craft")
    if old_start < 0:
        raise SystemExit("override block not found")
    # walk back to first conflicting nav white rule if present
    alt = t.rfind(".nav-item.on{color:#fff}", 0, old_start)
    if alt >= 0:
        old_start = alt

old_end = t.find("</style>", old_start)
if old_end < 0:
    raise SystemExit("style end not found")

NEW = """
/* Unified Wowww shell — readable selected nav, matched side/hero */
.btn.primary,.btn.primary:hover,.btn.primary:active{color:var(--brand-ink)!important}
.nav-item.on{background:var(--brand)!important;color:var(--brand-ink)!important;font-weight:600}
.nav-item.on svg{color:var(--brand-ink)!important}
.nav-item.on .count,.nav-item.on .sb-soft,.nav-item.on .working{background:rgba(10,10,10,.14)!important;color:var(--brand-ink)!important}
.nav-item.on .avatar{background:var(--brand-ink)!important;color:var(--brand)!important}
.nav-item.on:hover{background:var(--brand-hi)!important;color:var(--brand-ink)!important}
.nav-item.on:hover svg{color:var(--brand-ink)!important}
.count{background:var(--muted);color:var(--dim)}
.avatar{background:var(--brand-soft);color:var(--text)}
.side{border-right:1px solid var(--line);background:#000}
.side-foot{border-top:1px solid var(--line);padding-top:12px;gap:4px}
.side-foot .nav-item{border-radius:10px}
.side-card{background:var(--muted);border:1px solid var(--line);border-radius:14px;color:var(--text)}
.side-card .muted,.side-card span{color:var(--dim)}
.topbar{background:rgba(0,0,0,.78);border-bottom:1px solid var(--line)}
.pick-menu{background:var(--card);border:1px solid var(--line);color:var(--text)}
.utabs .tabbtn.on{background:var(--brand);color:var(--brand-ink)}
.utabs .tabbtn.on svg{color:var(--brand-ink)}
.utabs .tabbtn.on .n{background:rgba(10,10,10,.14);color:var(--brand-ink)}
#selbar{background:var(--card);color:var(--text);border-color:var(--line-2)}
#selbar .btn{color:var(--text);border-color:var(--line-2)}
#selbar .btn:hover{background:var(--muted)}
#selbar .btn.primary{background:var(--brand);color:var(--brand-ink);border-color:var(--brand)}
.pick-opt{color:var(--text)}.pick-opt:hover,.pick-opt:focus-visible{background:var(--muted);color:var(--text)}
.pick-new{color:var(--brand);border-top-color:var(--line)}
.pick-new:hover,.pick-new:focus-visible{background:var(--brand-soft);color:var(--brand-hi)}
.composer{background:rgba(229,230,221,.04);border-color:var(--line-2)}
.composer:has(#url:focus){border-color:#46E0FF}
.composer.compact{background:var(--muted)}
.cp-rate{background:var(--brand);color:var(--brand-ink)}
.hero{background:
  radial-gradient(900px 280px at 50% -20%, rgba(124,92,255,.22), transparent 55%),
  radial-gradient(700px 240px at 80% 120%, rgba(70,224,255,.12), transparent 50%),
  #000;border-bottom:1px solid var(--line)}
.hero .ga-bg{opacity:.35}
.hero h2{font-family:Anton,Impact,sans-serif;font-weight:400;letter-spacing:.02em;text-transform:uppercase}
.island-app-panel{margin:20px 0;padding:18px;border:1px solid var(--line);border-radius:var(--r-lg);background:var(--card);display:grid;gap:20px;justify-items:center}
.island-app-panel h3{font-size:15px;font-weight:600;color:var(--head);justify-self:start;width:100%}
"""

t = t[:old_start] + NEW + t[old_end:]

t = t.replace(
    ".nav-item.on:hover{background:#FF9A4C}",
    ".nav-item.on:hover{background:var(--brand-hi)}",
)

t = t.replace(
    'colors: ["#ffb27a", "#ffffff", "#ffd2ae", "#ffe0c2", "#fff1e6"], shape: "horizon", lightMode: true',
    'colors: ["#7C5CFF", "#46E0FF", "#FF6AD5", "#B6FF4A", "#000000"], shape: "horizon", lightMode: false',
)

t = t.replace(
    "background:rgba(255,139,51,.18);color:var(--brand)",
    "background:var(--brand-soft);color:var(--text)",
)

p.write_text(t, encoding="utf-8", newline="\n")
print("patched ok")
