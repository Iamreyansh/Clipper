"""Layout polish: page-head, centered hero, gaps, Clip CTA, dock hover, GTA pill off."""
from pathlib import Path

INDEX = Path(__file__).resolve().parents[2] / "web" / "index.html"


def main() -> None:
    t = INDEX.read_text(encoding="utf-8")

    t = t.replace(
        ".nav-item:hover{background:rgba(229,230,221,.1)!important;transform:translateY(-3px)}",
        ".nav-item:hover{background:rgba(229,230,221,.1)!important;transform:none!important}",
    )
    t = t.replace(
        ".nav-item:hover{background:rgba(229,230,221,.1)!important}\n"
        ".nav-item.on:hover{background:rgba(229,230,221,.92)!important;color:var(--brand-ink)!important}",
        ".nav-item:hover{background:rgba(229,230,221,.1)!important;transform:none!important}\n"
        ".nav-item.on:hover{background:rgba(229,230,221,.92)!important;color:var(--brand-ink)!important;transform:none!important}",
    )

    old_css = """\
.scrim,.icon-btn.menu,.icon-btn.collapse{display:none!important}
.topbar{
  position:sticky!important;top:0!important;z-index:5!important;
  background:rgba(0,0,0,.55)!important;border-bottom:1px solid rgba(229,230,221,.1)!important;
  backdrop-filter:blur(16px)!important;padding:14px 24px!important;min-height:56px!important;
}
.topbar h1{
  font-family:Anton,Impact,sans-serif!important;font-weight:400!important;
  letter-spacing:.05em!important;text-transform:uppercase!important;font-size:20px!important;
}
.content{padding:20px 24px 40px!important}

/* Main stage */
.hero{
  margin:16px 24px 0!important;padding:36px 32px 40px!important;text-align:left!important;
  border-radius:28px!important;border:1px solid rgba(229,230,221,.1)!important;
  background:
    radial-gradient(700px 280px at 15% 0%, rgba(124,92,255,.28), transparent 55%),
    radial-gradient(560px 240px at 100% 100%, rgba(70,224,255,.14), transparent 50%),
    rgba(229,230,221,.03)!important;
}
.hero h2{
  font-family:Anton,Impact,sans-serif!important;font-weight:400!important;
  letter-spacing:.03em!important;text-transform:uppercase!important;
  font-size:clamp(30px,4.5vw,52px)!important;line-height:.98!important;max-width:16ch!important;
}
.hero>p{max-width:42ch!important;margin:12px 0 22px!important;color:var(--dim)!important;font-size:15px!important}
.hero .ga-bg{opacity:.2!important;border-radius:28px!important}
.composer{
  max-width:720px!important;margin:0!important;border-radius:20px!important;
  background:rgba(0,0,0,.35)!important;border:1px solid rgba(229,230,221,.16)!important;
}
"""
    new_css = """\
.scrim,.icon-btn.menu,.icon-btn.collapse{display:none!important}
/* In-page head — not a sticky chrome bar */
.topbar,.page-head{
  position:static!important;top:auto!important;z-index:1!important;
  background:transparent!important;border:0!important;backdrop-filter:none!important;
  padding:28px 24px 8px!important;min-height:0!important;box-shadow:none!important;
  display:flex!important;align-items:flex-start!important;justify-content:space-between!important;gap:16px!important;flex-wrap:wrap!important;
}
.topbar h1,.page-head h1{
  font-family:Anton,Impact,sans-serif!important;font-weight:400!important;
  letter-spacing:.05em!important;text-transform:uppercase!important;font-size:clamp(22px,3vw,34px)!important;
}
.topbar .titles,.page-head .titles{display:flex!important;flex-direction:column!important;gap:4px!important;min-width:0!important}
.topbar #subtitle,.page-head #subtitle{color:var(--dim)!important;font-size:14px!important}
.topbar #actions,.page-head #actions{margin-left:auto!important;display:flex!important;flex-wrap:wrap!important;gap:8px!important;align-items:center!important}
.app.view-overview .topbar,.app.view-overview .page-head{
  flex-direction:column!important;align-items:center!important;text-align:center!important;padding:32px 24px 0!important;
}
.app.view-overview .topbar .titles,.app.view-overview .page-head .titles{align-items:center!important}
.app.view-overview .topbar #actions,.app.view-overview .page-head #actions{margin:8px 0 0!important;justify-content:center!important}
.app.view-overview .topbar .utabs,.app.view-overview .page-head .utabs{display:none!important}
.content{padding:12px 24px 40px!important}
#view #add{margin-bottom:28px!important}
#view #jobs,.content > #jobs{margin-top:8px!important}
#view .empty{margin-top:12px!important}

/* Main stage — centered */
.hero{
  margin:8px 24px 0!important;padding:28px 32px 36px!important;text-align:center!important;
  border-radius:28px!important;border:1px solid rgba(229,230,221,.1)!important;
  background:
    radial-gradient(700px 280px at 50% 0%, rgba(124,92,255,.28), transparent 55%),
    radial-gradient(560px 240px at 50% 100%, rgba(70,224,255,.14), transparent 50%),
    rgba(229,230,221,.03)!important;
}
.hero h2{
  font-family:Anton,Impact,sans-serif!important;font-weight:400!important;
  letter-spacing:.03em!important;text-transform:uppercase!important;
  font-size:clamp(30px,4.5vw,52px)!important;line-height:.98!important;max-width:16ch!important;
  margin-left:auto!important;margin-right:auto!important;
}
.hero>p{max-width:42ch!important;margin:12px auto 22px!important;color:var(--dim)!important;font-size:15px!important}
.hero .ga-bg{opacity:.2!important;border-radius:28px!important}
.hero .hero-pills{display:flex!important;justify-content:center!important;flex-wrap:wrap!important;gap:8px!important;margin-bottom:14px!important}
.composer{
  max-width:720px!important;margin:0 auto!important;border-radius:20px!important;text-align:left!important;
  background:rgba(0,0,0,.35)!important;border:1px solid rgba(229,230,221,.16)!important;
}
.composer.compact{margin-bottom:28px!important}
.fp-main{display:flex!important;flex-direction:column!important;overflow:hidden!important}
.fp-player{flex:none!important;aspect-ratio:16/9!important}
.fp-bar{flex:none!important;padding:12px 16px!important;gap:12px!important;align-items:center!important;min-height:0!important}
.fp-who{min-width:0!important}
.fp-meta{display:flex!important;align-items:center!important;gap:8px!important;min-width:0!important;flex-wrap:nowrap!important}
.fp-meta>span:last-child{flex:1!important;min-width:0!important;overflow:hidden!important;text-overflow:ellipsis!important;white-space:nowrap!important}
.side-foot{align-items:center!important;gap:4px!important}
.side-foot .nav-item,.side-foot .ai-card,.side-foot .me-btn,.side-foot .icon-btn.bell{
  width:44px!important;height:44px!important;min-height:44px!important;margin:0!important;padding:0!important;
  display:grid!important;place-items:center!important;flex:none!important;
}
.side-foot .me{display:flex!important;align-items:center!important;gap:2px!important;height:44px!important;width:auto!important;margin:0!important;padding:0!important}
.side-foot .ai-card .ai-ic{display:grid!important;place-items:center!important}
.side-foot .me-btn img,.side-foot .me-btn .av,.side-foot .me-btn span.av{width:26px!important;height:26px!important;border-radius:50%!important}
.empty>img[src*="favicon"]{width:48px!important;height:48px!important;border-radius:14px!important;object-fit:contain!important;background:rgba(229,230,221,.06)!important;padding:8px!important;box-sizing:border-box!important}
"""
    if old_css not in t:
        raise SystemExit("CSS block not found")
    t = t.replace(old_css, new_css, 1)

    t = t.replace(
        '.hero{margin:12px 12px 0!important;padding:24px 18px 28px!important;border-radius:20px!important}',
        '.hero{margin:8px 12px 0!important;padding:24px 18px 28px!important;border-radius:20px!important;text-align:center!important}',
    )

    old_hdr = (
        '<header class="topbar">\n'
        '      <span id="tpic"></span><div class="titles"><h1 id="title"></h1><p id="subtitle"></p></div>'
        '<nav class="utabs" id="utabs" role="tablist" aria-label="Creator sections"></nav>'
        '<div class="row" id="actions"></div></header>'
    )
    new_hdr = (
        '<header class="topbar page-head" id="pageHead">\n'
        '      <span id="tpic"></span><div class="titles"><h1 id="title"></h1><p id="subtitle"></p></div>'
        '<nav class="utabs" id="utabs" role="tablist" aria-label="Creator sections"></nav>'
        '<div class="row" id="actions"></div></header>'
    )
    if old_hdr not in t:
        raise SystemExit("topbar header not found")
    t = t.replace(old_hdr, new_hdr, 1)

    old_upd = """\
const updCard = () => {
  const ok = S.status?.open || {}, has = p => (S.accounts || []).some(a => a.platform === p);
  const pills = [];
  pills.push(`<button class="upd-card" data-act="gta"><span class="upd-tag live"><i></i>GTA VI</span><span class="upd-txt">Clip GTA streams live right now</span>${ic("arrowr")}</button>`);
  const pf = ["instagram", "tiktok"].find(p => ok[p] && !has(p));
  if (pf) pills.push(`<a class="upd-card" href="/oauth/${pf}/start"><span class="upd-tag ${pf}">${pf === "instagram" ? "Instagram" : "TikTok"}</span><span class="upd-txt">Connect to post clips</span>${ic("arrowr")}</a>`);
  return `<div class="hero-pills">${pills.join("")}</div>`;
};"""
    new_upd = """\
const updCard = () => {
  const ok = S.status?.open || {}, has = p => (S.accounts || []).some(a => a.platform === p);
  const pills = [];
  const pf = ["instagram", "tiktok"].find(p => ok[p] && !has(p));
  if (pf) pills.push(`<a class="upd-card" href="/oauth/${pf}/start"><span class="upd-tag ${pf}">${pf === "instagram" ? "Instagram" : "TikTok"}</span><span class="upd-txt">Connect to post clips</span>${ic("arrowr")}</a>`);
  return pills.length ? `<div class="hero-pills">${pills.join("")}</div>` : "";
};"""
    if old_upd not in t:
        raise SystemExit("updCard not found")
    t = t.replace(old_upd, new_upd, 1)

    t = t.replace('${ic("plus")}Save deal</button>', '${ic("plus")}Add deal</button>')

    t = t.replace(
        'localStorage.setItem("view", v);\n  $("#app").classList.remove("open");',
        'localStorage.setItem("view", v);\n  $("#app").classList.remove("open");\n'
        '  $("#app").classList.toggle("view-overview", v === "overview");',
    )

    t = t.replace('src="/brand/favicon.svg"', 'src="/brand/favicon.svg?v=2"')

    t = t.replace(
        'put($("#utabs"), tabs); moveInd(); $(".topbar").classList.toggle("tabbed", !!tabs);',
        'put($("#utabs"), tabs); moveInd(); $(".topbar").classList.toggle("tabbed", !!tabs);'
        ' $("#pageHead")?.classList.toggle("tabbed", !!tabs);',
    )

    # Primary CTA: Cut now → Clip
    for a, b in [
        ('${ic("scissors")}Cut now</button>', '${ic("scissors")}Clip</button>'),
        ('${ic("scissors")}Cut now${k > 1', '${ic("scissors")}Clip${k > 1'),
        ('${ic("plus")}Cut now</button>', '${ic("plus")}Clip</button>'),
        ('["scissors", "Cut now", 1]', '["scissors", "Clip", 1]'),
        ('["scissors", "Cut now", "From a live stream', '["scissors", "Clip", "From a live stream'),
        ("press Cut now.", "press Clip."),
        ("Press Cut now.", "Press Clip."),
        ("then press Cut now.", "then press Clip."),
        ("You're ready to cut", "You're ready to clip"),
    ]:
        t = t.replace(a, b)

    INDEX.write_text(t, encoding="utf-8", newline="\n")
    print("layout polish applied")


if __name__ == "__main__":
    main()
