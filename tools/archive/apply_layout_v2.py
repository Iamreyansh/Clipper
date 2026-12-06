"""Break the PeakCut twin layout: icon rail, restyled cards/hero/composer. CSS + tiny template tweaks only."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "web" / "index.html"
LANDING = ROOT / "web" / "landing.html"

LAYOUT = r"""
/* ========== LAYOUT V2 — not PeakCut (icon rail + craft chrome) ========== */
:root{
  --iri:linear-gradient(120deg,#FF6AD5 0%,#7C5CFF 22%,#46E0FF 48%,#B6FF4A 72%,#FFB84A 100%);
  --rail:72px;
}
.app{
  grid-template-columns:var(--rail) minmax(0,1fr)!important;
  background:
    radial-gradient(900px 420px at 70% -10%, rgba(124,92,255,.12), transparent 55%),
    radial-gradient(700px 380px at 10% 90%, rgba(70,224,255,.07), transparent 50%),
    #000!important;
}
.side{
  width:var(--rail)!important;padding:12px 8px!important;background:#000!important;
  border-right:1px solid var(--line)!important;overflow:hidden;
  transition:width .2s ease,padding .2s ease;
}
.app:not(.mini):hover .side,
.app.rail-open .side{width:240px!important;padding:12px 10px!important;overflow:auto}
.side-head{justify-content:center;gap:8px;margin-bottom:10px}
.side-head .logo{display:none!important}
.side-head .mark{display:block!important;width:36px;height:36px;border-radius:10px}
.app:not(.mini):hover .side-head,
.app.rail-open .side-head{justify-content:flex-start}
.side .label,.side h4,.side .sub,.side .help,.side .sb-soft,
.side .count,.side .nav-item .sb-tag,.side-foot .nav-item .label,
.side .nav-item small{display:none!important}
.app:not(.mini):hover .side .label,
.app:not(.mini):hover .side h4,
.app:not(.mini):hover .side .sub,
.app:not(.mini):hover .side .count,
.app:not(.mini):hover .side .sb-soft,
.app:not(.mini):hover .side .nav-item .sb-tag,
.app.rail-open .side .label,
.app.rail-open .side h4,
.app.rail-open .side .sub,
.app.rail-open .side .count,
.app.rail-open .side .sb-soft,
.app.rail-open .side .nav-item .sb-tag{display:initial!important}
.nav-item{
  justify-content:center!important;min-height:42px!important;padding:0!important;
  border-radius:12px!important;margin-bottom:4px;
}
.app:not(.mini):hover .nav-item,
.app.rail-open .nav-item{justify-content:flex-start!important;padding:0 10px!important;gap:10px!important}
.nav-item.on{background:var(--brand)!important;color:var(--brand-ink)!important}
.nav-item.on svg{color:var(--brand-ink)!important}
.side-foot{border-top:1px solid var(--line)!important;margin-top:auto;padding-top:10px!important}
.side-card{display:none!important}
.app:not(.mini):hover .side-card,
.app.rail-open .side-card{
  display:block!important;background:var(--muted)!important;border:1px solid var(--line)!important;
  border-radius:14px!important;padding:10px 12px!important;margin-top:8px!important;
}

.topbar{
  background:rgba(0,0,0,.7)!important;border-bottom:1px solid var(--line)!important;
  backdrop-filter:blur(14px);padding:12px 22px!important;
}
.topbar h1{font-family:Anton,Impact,sans-serif!important;font-weight:400!important;
  letter-spacing:.04em!important;text-transform:uppercase!important;font-size:18px!important}
.content{padding:22px 22px 64px!important;background:transparent!important}

.hero{
  text-align:left!important;padding:28px 22px 32px!important;max-width:none!important;
  background:
    radial-gradient(800px 260px at 20% 0%, rgba(124,92,255,.2), transparent 55%),
    radial-gradient(600px 220px at 90% 100%, rgba(70,224,255,.1), transparent 50%),
    #050507!important;
  border-bottom:1px solid var(--line)!important;border-radius:0!important;margin:0!important;
}
.hero h2{
  font-family:Anton,Impact,sans-serif!important;font-weight:400!important;
  letter-spacing:.03em!important;text-transform:uppercase!important;
  font-size:clamp(28px,4vw,44px)!important;line-height:1.02!important;max-width:18ch;
}
.hero>p{margin:10px 0 20px!important;max-width:46ch!important;text-align:left!important}
.hero .ga-bg{opacity:.25!important}
.composer{
  max-width:none!important;margin:0!important;border-radius:18px!important;
  background:rgba(229,230,221,.04)!important;border:1px solid var(--line-2)!important;
}
.composer-bar .btn.primary,.btn.primary{
  border-radius:999px!important;background:var(--brand)!important;color:var(--brand-ink)!important;
  font-family:Anton,Impact,sans-serif!important;letter-spacing:.06em!important;text-transform:uppercase!important;
}

.card,.livecard,.cf-card{
  background:rgba(229,230,221,.03)!important;border:1px solid var(--line)!important;
  border-radius:18px!important;
}
.card-head h2,.dz-head h3,h3.sec,.content h2,.content h3{
  font-family:Anton,Impact,sans-serif!important;font-weight:400!important;
  letter-spacing:.04em!important;text-transform:uppercase!important;
}

.clip{
  background:transparent!important;border:0!important;border-radius:0!important;gap:10px;
}
.clip .shot,.clip button.shot{
  border-radius:20px!important;border:1px solid var(--line)!important;overflow:hidden;
  background:#0A0A0C!important;
}
.clip .badge.l{
  left:10px!important;top:10px!important;bottom:auto!important;
  min-width:40px;height:32px;padding:0 10px!important;border-radius:10px!important;
  background:var(--iri)!important;color:#0A0A0A!important;border:0!important;
  font-family:Anton,Impact,sans-serif!important;font-size:15px!important;letter-spacing:.02em;
  display:grid!important;place-items:center;
}
.clip .badge.r{
  right:10px!important;bottom:10px!important;top:auto!important;
  border-radius:8px!important;background:rgba(0,0,0,.7)!important;color:#fff!important;border:0!important;
}
.clip-body{padding:0 4px!important}
.cp-rate,.clip .score,.lc .score{
  background:var(--iri)!important;color:#0A0A0A!important;border-radius:10px!important;
  font-family:Anton,Impact,sans-serif!important;
}
.clips,.grid.clips{gap:18px!important}

@media (max-width:900px){
  .app{grid-template-columns:1fr!important}
  .side{width:280px!important}
  .side .label,.side h4,.side .count,.side .sb-soft,.side .nav-item .sb-tag,.side-card{display:initial!important}
  .nav-item{justify-content:flex-start!important;padding:0 10px!important}
}
"""


def patch_index(t: str) -> str:
    marker = "/* Unified Wowww shell"
    start = t.find(marker)
    if start < 0:
        start = t.find("/* ========== LAYOUT V2")
    if start < 0:
        # append before last </style> in head
        end = t.find("</style>")
        t = t[:end] + LAYOUT + t[end:]
    else:
        end = t.find("</style>", start)
        t = t[:start] + LAYOUT + t[end:]

    # Score badge: number only (not PeakCut "Score 98")
    t = t.replace(
        '${c.score ? `Score ${c.score}` : "By hand"}',
        '${c.score ? `${c.score}` : "·"}',
    )
    # Prefer icon mark over orange wordmark
    t = t.replace(
        'src="/brand/logo-light.svg"',
        'src="/brand/favicon.svg"',
    )
    # Default to rail (mini) so first paint isn't PeakCut wide sidebar
    if 'localStorage.setItem("mini"' in t and "LAYOUT V2 rail default" not in t:
        t = t.replace(
            'try { if (localStorage.getItem("mini")) $("#app").classList.add("mini"); } catch {}',
            'try { /* LAYOUT V2 rail default */ if (localStorage.getItem("mini") !== "0") $("#app").classList.add("mini"); } catch {}',
        )
    return t


def patch_landing(t: str) -> str:
    # Force dark craft tokens already applied; amplify hero away from PeakCut white
    inject = """
/* Landing V2 — dark craft, not PeakCut white/orange twin */
body{background:#000!important;color:#E5E6DD!important}
header.nav{background:rgba(0,0,0,.85)!important;border-bottom:1px solid #2A2C31!important;backdrop-filter:blur(12px)}
header.nav img{filter:none;height:28px}
header.nav nav a{color:#8C99A1!important}
header.nav nav a:hover{color:#E5E6DD!important;background:rgba(229,230,221,.08)!important}
.btn.primary,.hero .bar .btn{background:#E5E6DD!important;border-color:#E5E6DD!important;color:#0A0A0A!important;border-radius:999px!important}
.btn.primary:hover{background:#fff!important;color:#0A0A0A!important}
.hero{background:#000!important}
h1,.hero h1,h2{font-family:Anton,Impact,sans-serif!important;font-weight:400!important;letter-spacing:.02em!important;text-transform:uppercase!important;color:#E5E6DD!important}
h1 .hl{background:linear-gradient(120deg,#FF6AD5,#7C5CFF,#46E0FF,#B6FF4A)!important;color:#0A0A0A!important}
.bar{background:rgba(229,230,221,.04)!important;border-color:#3A3D44!important}
.phone{border-color:#2A2C31!important;background:#0A0A0C!important}
footer.site{background:#0C0D10!important;color:#8C99A1!important}
.island-band,.sized,.open,.faqgrid,section{background:transparent!important}
"""
    if "Landing V2" not in t:
        t = t.replace("</style>", inject + "</style>", 1)
    # theme color
    t = t.replace('content="#000000"', 'content="#000000"')
    t = t.replace('content="#FF8B33"', 'content="#000000"')
    # fonts
    if "family=Anton" not in t:
        t = t.replace(
            "family=DM+Sans:wght@400;500;600;700&display=swap",
            "family=Anton&family=DM+Sans:wght@400;500;600;700&display=swap",
        )
    return t


def main():
    idx = INDEX.read_text(encoding="utf-8")
    INDEX.write_text(patch_index(idx), encoding="utf-8", newline="\n")
    print("patched index.html")
    land = LANDING.read_text(encoding="utf-8")
    LANDING.write_text(patch_landing(land), encoding="utf-8", newline="\n")
    print("patched landing.html")


if __name__ == "__main__":
    main()
