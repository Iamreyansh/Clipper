"""Mac-style bottom dock + renamed chrome + restyled cards. Keeps IDs / data-act intact."""
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / "web" / "index.html"

DOCK_CSS = r"""
/* ========== DOCK V3 — Mac-style bottom bar, not PeakCut sidebar ========== */
:root{
  --iri:linear-gradient(120deg,#FF6AD5 0%,#7C5CFF 22%,#46E0FF 48%,#B6FF4A 72%,#FFB84A 100%);
  --dock-h:76px;
}
.app{
  display:grid!important;grid-template-columns:1fr!important;grid-template-rows:1fr!important;
  height:100vh!important;
  background:
    radial-gradient(1000px 480px at 60% -5%, rgba(124,92,255,.16), transparent 55%),
    radial-gradient(800px 400px at 0% 100%, rgba(70,224,255,.08), transparent 50%),
    #000!important;
}
.app.mini{grid-template-columns:1fr!important}
#main{min-width:0;min-height:0;overflow:auto;padding-bottom:calc(var(--dock-h) + 28px)!important}

/* Floating translucent dock */
.side{
  position:fixed!important;left:50%!important;right:auto!important;top:auto!important;bottom:16px!important;
  transform:translateX(-50%)!important;z-index:60!important;
  width:auto!important;max-width:min(920px,calc(100vw - 24px))!important;height:auto!important;
  flex-direction:row!important;align-items:center!important;gap:6px!important;
  padding:8px 10px!important;margin:0!important;
  background:rgba(16,16,20,.52)!important;border:1px solid rgba(229,230,221,.14)!important;
  border-radius:22px!important;backdrop-filter:blur(22px) saturate(1.2)!important;
  -webkit-backdrop-filter:blur(22px) saturate(1.2)!important;
  box-shadow:none!important;overflow:visible!important;
}
.side-head{display:none!important}
.side .nav{
  display:flex!important;flex-direction:row!important;align-items:center!important;gap:4px!important;
  flex:0 1 auto!important;overflow-x:auto!important;overflow-y:visible!important;
  scrollbar-width:none!important;padding:0!important;margin:0!important;
}
.side .nav::-webkit-scrollbar{display:none}
.side h4,.side .sug,.side .dz-suggest{display:none!important}
.side-foot{
  display:flex!important;flex-direction:row!important;align-items:center!important;gap:4px!important;
  border:0!important;padding:0!important;margin:0 0 0 4px!important;border-left:1px solid rgba(229,230,221,.12)!important;
  padding-left:8px!important;
}
.side-card,.ai-card .ai-tx,.ai-card .ai-n,.me .who{display:none!important}
.ai-card{
  width:44px!important;height:44px!important;padding:0!important;border-radius:14px!important;
  display:grid!important;place-items:center!important;background:transparent!important;border:0!important;
}
.ai-card.on{background:rgba(229,230,221,.14)!important}
.me{display:flex!important;align-items:center!important;gap:2px!important;margin:0!important;padding:0!important;background:transparent!important;border:0!important}
.me-btn{width:44px!important;height:44px!important;padding:0!important;justify-content:center!important;border-radius:14px!important;background:transparent!important;border:0!important}
.me-btn .who{display:none!important}

.nav-item,.side .nav-item{
  position:relative!important;width:44px!important;height:44px!important;min-height:44px!important;
  margin:0!important;padding:0!important;justify-content:center!important;align-items:center!important;
  border-radius:14px!important;background:transparent!important;border:0!important;color:var(--text)!important;
  flex:none!important;gap:0!important;
  transition:background-color .15s ease,transform .15s ease,color .15s ease;
}
.nav-item svg{width:20px!important;height:20px!important;color:var(--dim)!important}
.nav-item:hover{background:rgba(229,230,221,.1)!important;transform:translateY(-3px)}
.nav-item:hover svg{color:var(--text)!important}
.nav-item.on{background:rgba(229,230,221,.92)!important;color:var(--brand-ink)!important}
.nav-item.on svg{color:var(--brand-ink)!important}
.nav-item .count,.nav-item .working,.nav-item .sb-tag{display:none!important}
.nav-item .avatar,.nav-item .cav{width:26px!important;height:26px!important}

/* Hover label floats above icon */
.nav-item .label,.ai-card .label,.me-btn .label{
  position:absolute!important;left:50%!important;bottom:calc(100% + 10px)!important;
  transform:translateX(-50%) translateY(4px)!important;
  display:block!important;opacity:0!important;visibility:hidden!important;pointer-events:none!important;
  white-space:nowrap!important;padding:5px 10px!important;border-radius:8px!important;
  background:rgba(12,12,16,.92)!important;border:1px solid rgba(229,230,221,.16)!important;
  color:#E5E6DD!important;font-size:12px!important;font-weight:600!important;
  letter-spacing:0!important;text-transform:none!important;
  transition:opacity .15s ease,transform .15s ease,visibility .15s ease;
  z-index:70!important;
}
.nav-item:hover .label,.ai-card:hover .label,.me-btn:hover .label,
.nav-item:focus-visible .label{
  opacity:1!important;visibility:visible!important;transform:translateX(-50%) translateY(0)!important;
}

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
.composer-bar .btn.primary,#goBtn,.btn.primary{
  border-radius:999px!important;background:var(--brand)!important;color:var(--brand-ink)!important;
  font-family:Anton,Impact,sans-serif!important;letter-spacing:.08em!important;text-transform:uppercase!important;
  font-size:13px!important;
}

/* Cards — glass tiles, not PeakCut rectangles */
.card,.livecard,.cf-card,.lc,.cp{
  background:rgba(229,230,221,.035)!important;border:1px solid rgba(229,230,221,.12)!important;
  border-radius:22px!important;overflow:hidden;
}
.card-head h2,.dz-head h3,.content h2,.content h3,.hl h3{
  font-family:Anton,Impact,sans-serif!important;font-weight:400!important;
  letter-spacing:.05em!important;text-transform:uppercase!important;
}
.clip{background:transparent!important;border:0!important;gap:12px!important}
.clip .shot,.clip button.shot{
  aspect-ratio:9/16!important;border-radius:24px!important;
  border:1px solid rgba(229,230,221,.14)!important;background:#07070A!important;
  outline:1px solid transparent;transition:border-color .15s ease,transform .15s ease;
}
.clip:hover .shot,.clip:hover button.shot{border-color:rgba(70,224,255,.45)!important;transform:translateY(-2px)}
.clip .badge.l{
  left:12px!important;top:12px!important;bottom:auto!important;right:auto!important;
  min-width:42px!important;height:34px!important;padding:0 11px!important;border-radius:12px!important;
  background:var(--iri)!important;color:#0A0A0A!important;border:0!important;
  font-family:Anton,Impact,sans-serif!important;font-size:16px!important;
  display:grid!important;place-items:center!important;
}
.clip .badge.r{
  right:12px!important;bottom:12px!important;top:auto!important;
  border-radius:999px!important;background:rgba(0,0,0,.72)!important;border:0!important;
}
.clip-body{padding:2px 6px 0!important}
.clip-body .ttl2{font-weight:650!important;letter-spacing:-.01em}
.cp-rate{background:var(--iri)!important;color:#0A0A0A!important;border-radius:10px!important;
  font-family:Anton,Impact,sans-serif!important}
.lc-media{border-radius:18px 18px 0 0!important}
.appsbtn,.chip{border-radius:999px!important}

@media (max-width:720px){
  .side{bottom:10px!important;padding:6px 8px!important;border-radius:18px!important;max-width:calc(100vw - 16px)!important}
  .nav-item,.side .nav-item,.ai-card,.me-btn{width:40px!important;height:40px!important}
  .hero{margin:12px 12px 0!important;padding:24px 18px 28px!important;border-radius:20px!important}
  #main{padding-bottom:calc(var(--dock-h) + 20px)!important}
}
"""


def replace_layout_block(t: str) -> str:
    for marker in ("/* ========== DOCK V3", "/* ========== LAYOUT V2", "/* Unified Wowww shell"):
        start = t.find(marker)
        if start >= 0:
            end = t.find("</style>", start)
            return t[:start] + DOCK_CSS + t[end:]
    end = t.find("</style>")
    return t[:end] + DOCK_CSS + t[end:]


def patch_shell(t: str) -> str:
    old = '''function drawShell() {  const nav = (v, icon, label, extra = "") => `<button class="nav-item ${S.view === v ? "on" : ""}" data-act="go" data-v="${esc(v)}" title="${esc(label)}">${icon}<span class="label">${esc(label)}</span>${extra}</button>`;
  put($("#nav"), nav("overview", navIc("home", "overview"), "Home") +
    nav("library", navIc("film", "library"), "All videos", (() => {
      // anything of yours still moving: a video being made, a stream being recorded, or a clip being made again
      const making = S.jobs.filter(j => ["queued", "running"].includes(j.status)).length,
            rec = S.jobs.filter(j => j.status === "live").length,
            redo = S.jobs.filter(j => !["queued", "running", "live"].includes(j.status) && j.clips.some(c => c.status === "queued" || c.status === "rendering")).length,
            w = making + rec + redo;
      const tip = [making && `${making} video${making > 1 ? "s" : ""} being made`, rec && `${rec} stream${rec > 1 ? "s" : ""} recording`,
                   redo && `clips being made again in ${redo} video${redo > 1 ? "s" : ""}`].filter(Boolean).join(", ");
      return w ? `<span class="working" title="${tip}"><i></i>${w} working</span>` : S.jobs.length ? `<span class="count">${S.jobs.length}</span>` : ""; })()) +
    nav("discover", navIc("radio", "discover"), "Streamers", S.creators.length ? `<span class="count" title="Your streamers">${S.creators.length}</span>` : "") +
    nav("campaigns", navIc("money", "campaigns"), "Campaigns", S.mc.list.length ? `<span class="count" title="Your campaigns">${S.mc.list.length}</span>` : "") +
    (postSoon() ? "" : nav("schedule", navIc("cal", "schedule"), "Schedule", schDot())) +
    `<h4><span>Your streamers</span></h4>` +
    [...S.creators].sort((a, b) => (!!b.live_job - !!a.live_job) || (!!liveOn(b).length - !!liveOn(a).length)).map(c => nav("c:" + c.id, cav(c), c.name,
      c.live_job ? `<span class="sb-tag rec" title="Recording now"><i></i>Rec</span>`
        : liveOn(c).length ? `<span class="sb-tag" title="Live on ${esc(liveOn(c).map(([k]) => PLAT[k].name).join(" and "))}"><i></i>Live</span>` : "")).join("") +
    dzSuggest() +
    `<button class="nav-item" data-act="newcreator" title="New creator">${ic("plusc")}<span class="label">New streamer</span></button>` +
    (S.status.user?.role === "admin" && S.status.accounts !== false ? `<h4><span>Owner</span></h4><a class="nav-item" href="/admin" title="Admin dashboard" style="text-decoration:none">${ic("shield")}<span class="label">Admin dashboard</span></a>` : ""));
  const st = S.status;
  const k = S.status.ai;
  put($("#foot"), (st.user ? nav("styles", ic("sliders"), "Styles") + nav("settings", ic("cog"), "Settings") : "") + (k ? `<button class="ai-card ${S.view === "usage" ? "on" : ""}" data-act="go" data-v="usage" title="${k.ready ? `AI: ${esc(k.provider || "ready")}, ${k.today_calls || 0} calls today` : "The AI is not set up"}">
      <span class="ai-ic">${ic("bolt")}</span><span class="ai-tx"><small>AI</small><b>${k.ready ? esc(k.provider || "Ready") : "Not set up"}</b></span>${k.ready ? `<span class="ai-n">${(k.today_calls || 0).toLocaleString()} today</span>` : ""}</button>` : "") +
    (S.status.user ? `<div class="me"><button class="me-btn" data-act="acctmenu" aria-haspopup="menu" aria-expanded="false">${meAvatar(S.status.user)}
      <span class="who">${S.status.accounts === false ? `<b>More</b><span>AI, tour, updates</span>` : `<b>${esc(S.status.user.name)}</b><span>${esc(S.status.user.email)}</span>`}</span></button>
      <button class="icon-btn bell" data-act="bell" title="Notifications" aria-label="Notifications${S.status.unread ? `, ${S.status.unread} new` : ""}" aria-haspopup="dialog">${ic("bell")}${S.status.unread ? `<span class="dotn">${S.status.unread > 9 ? "9+" : S.status.unread}</span>` : ""}</button></div>` : ""));
  const c = creator();
  const recording = S.creators.filter(x => x.live_job).length;
  let title = {overview:"Home", library:"All videos", settings:"Settings", styles:"Styles", usage:"AI", discover:"Streamers", campaigns:"Campaigns", schedule:"Schedule", updates:"What's new"}[S.view] || "", sub = "", act = "";'''

    new = '''function drawShell() {  const nav = (v, icon, label, extra = "") => `<button class="nav-item ${S.view === v ? "on" : ""}" data-act="go" data-v="${esc(v)}" title="${esc(label)}">${icon}<span class="label">${esc(label)}</span>${extra}</button>`;
  /* Dock: primary destinations only — creators live on the Creators page, not in the bar. */
  put($("#nav"), nav("overview", navIc("home", "overview"), "Stage") +
    nav("library", navIc("film", "library"), "Library", (() => {
      const making = S.jobs.filter(j => ["queued", "running"].includes(j.status)).length,
            rec = S.jobs.filter(j => j.status === "live").length,
            redo = S.jobs.filter(j => !["queued", "running", "live"].includes(j.status) && j.clips.some(c => c.status === "queued" || c.status === "rendering")).length,
            w = making + rec + redo;
      const tip = [making && `${making} video${making > 1 ? "s" : ""} being made`, rec && `${rec} stream${rec > 1 ? "s" : ""} recording`,
                   redo && `clips being made again in ${redo} video${redo > 1 ? "s" : ""}`].filter(Boolean).join(", ");
      return w ? `<span class="working" title="${tip}"><i></i>${w} working</span>` : S.jobs.length ? `<span class="count">${S.jobs.length}</span>` : ""; })()) +
    nav("discover", navIc("radio", "discover"), "Creators", S.creators.length ? `<span class="count" title="Your creators">${S.creators.length}</span>` : "") +
    nav("campaigns", navIc("money", "campaigns"), "Deals", S.mc.list.length ? `<span class="count" title="Your deals">${S.mc.list.length}</span>` : "") +
    (postSoon() ? "" : nav("schedule", navIc("cal", "schedule"), "Calendar", schDot())) +
    `<button class="nav-item" data-act="newcreator" title="Add creator">${ic("plusc")}<span class="label">Add creator</span></button>` +
    (S.status.user?.role === "admin" && S.status.accounts !== false ? `<a class="nav-item" href="/admin" title="Admin" style="text-decoration:none">${ic("shield")}<span class="label">Admin</span></a>` : ""));
  const st = S.status;
  const k = S.status.ai;
  put($("#foot"), (st.user ? nav("styles", ic("sliders"), "Looks") + nav("settings", ic("cog"), "Setup") : "") + (k ? `<button class="ai-card ${S.view === "usage" ? "on" : ""}" data-act="go" data-v="usage" title="${k.ready ? `AI: ${esc(k.provider || "ready")}, ${k.today_calls || 0} calls today` : "The AI is not set up"}">
      <span class="ai-ic">${ic("bolt")}</span><span class="label">AI usage</span><span class="ai-tx"><small>AI</small><b>${k.ready ? esc(k.provider || "Ready") : "Not set up"}</b></span>${k.ready ? `<span class="ai-n">${(k.today_calls || 0).toLocaleString()} today</span>` : ""}</button>` : "") +
    (S.status.user ? `<div class="me"><button class="me-btn" data-act="acctmenu" aria-haspopup="menu" aria-expanded="false" title="Account">${meAvatar(S.status.user)}<span class="label">Account</span>
      <span class="who">${S.status.accounts === false ? `<b>More</b><span>AI, tour, updates</span>` : `<b>${esc(S.status.user.name)}</b><span>${esc(S.status.user.email)}</span>`}</span></button>
      <button class="icon-btn bell" data-act="bell" title="Alerts" aria-label="Notifications${S.status.unread ? `, ${S.status.unread} new` : ""}" aria-haspopup="dialog">${ic("bell")}${S.status.unread ? `<span class="dotn">${S.status.unread > 9 ? "9+" : S.status.unread}</span>` : ""}</button></div>` : ""));
  const c = creator();
  const recording = S.creators.filter(x => x.live_job).length;
  let title = {overview:"Stage", library:"Library", settings:"Setup", styles:"Looks", usage:"AI", discover:"Creators", campaigns:"Deals", schedule:"Calendar", updates:"What's new"}[S.view] || "", sub = "", act = "";'''

    if old not in t:
        raise SystemExit("drawShell block not found — aborting to avoid partial rename")
    t = t.replace(old, new, 1)

    # Hero + primary CTA copy
    t = t.replace(
        "<h2>What do you want to clip today?</h2>\n"
        "      <p>Paste a link or drop in videos. You get captioned shorts back.</p>",
        "<h2>Drop a link. Walk away with cuts.</h2>\n"
        "      <p>Paste a stream or upload files — captioned verticals come back ready to post.</p>",
    )
    t = t.replace('${ic("scissors")}Make clips', '${ic("scissors")}Cut now')
    t = t.replace("Make clips${k > 1", "Cut now${k > 1")
    t = t.replace('${ic("up")}Upload</button>', '${ic("up")}Drop file</button>')
    t = t.replace('label:"No streamer"', 'label:"No creator"')
    t = t.replace('"File under streamer"', '"File under creator"')
    t = t.replace(">New streamer</button>", ">Add creator</button>")
    t = t.replace(
        '${n ? `${n} connected` : "Connect apps"}',
        '${n ? `${n} linked` : "Link channels"}',
    )
    t = t.replace("Score ${c.score}", "${c.score}")
    t = t.replace('`${c.score ? `Score ${c.score}` : "By hand"}`', '`${c.score ? `${c.score}` : "·"}`')
    # overview subtitles
    t = t.replace(
        'if (S.view === "overview") sub = `${greeting()}. ${S.creators.length} streamer${S.creators.length === 1 ? "" : "s"}${recording ? `, ${recording} recording now` : ""}.`;',
        'if (S.view === "overview") sub = `${greeting()}. ${S.creators.length} creator${S.creators.length === 1 ? "" : "s"}${recording ? `, ${recording} live now` : ""}.`;',
    )
    t = t.replace('if (S.view === "library") sub = "Every video and recording.";',
                  'if (S.view === "library") sub = "Everything you have cut.";')
    t = t.replace('if (S.view === "discover") sub = "Clipped live, 24/7.";',
                  'if (S.view === "discover") sub = "People you cut from, live or VOD.";')
    t = t.replace('if (S.view === "campaigns") sub = "Brands pay you per view.";',
                  'if (S.view === "campaigns") sub = "Paid deals that brand your cuts.";')
    t = t.replace('if (S.view === "schedule") sub = "When your clips go out.";',
                  'if (S.view === "schedule") sub = "When cuts leave the queue.";')
    t = t.replace('if (S.view === "styles") sub = "How your clips look.";',
                  'if (S.view === "styles") sub = "Caption looks and burn-in.";')
    t = t.replace('if (S.view === "settings") sub = (S.status.accounts === false ? "Your AI key, apps and storage." : "Profile, security, apps and AI.");',
                  'if (S.view === "settings") sub = (S.status.accounts === false ? "Keys, channels and disk." : "Profile, security, channels and AI.");')

    # Discover / campaign tabs (still after title block)
    t = t.replace('["find", "Find streamers", "search", 0], ["mine", "My streamers", "user", n]',
                  '["find", "Find creators", "search", 0], ["mine", "My creators", "user", n]')
    t = t.replace('["find", "Find campaigns", "search", 0], ["mine", "My campaigns", "money", n]',
                  '["find", "Find deals", "search", 0], ["mine", "My deals", "money", n]')

    # Tour + CTA copy
    t = t.replace('["scissors", "Make clips", 1]', '["scissors", "Cut now", 1]')
    t = t.replace("You're ready to clip", "You're ready to cut")
    t = t.replace("Paste your first link and press Make clips.", "Paste your first link and press Cut now.")
    t = t.replace("Press Make clips.", "Press Cut now.")
    t = t.replace("then press Make clips.", "then press Cut now.")
    t = t.replace(">Make clips</button>", ">Cut now</button>")
    t = t.replace(">Make clips with YouTube's captions</button>", ">Cut with YouTube captions</button>")
    t = t.replace(
        '["scissors", "Make clips", "From a live stream or a video. SAWPD picks the best moments.",',
        '["scissors", "Cut now", "From a live stream or a video. SAWPD picks the best moments.",',
    )
    t = t.replace(
        "Make clips from a video or a live stream first. Finished clips show up here to pick from.",
        "Cut from a video or live stream first. Finished cuts show up here to pick from.",
    )
    t = t.replace(
        "Make clips from a video or a stream first. Its ten best-looking seconds play in every style.",
        "Cut from a video or stream first. Its ten best-looking seconds play in every style.",
    )
    t = t.replace(" · Score ${c.score}", " · ${c.score}")
    t = t.replace("${x.c.score ? ` · Score ${x.c.score}` : \"\"}", "${x.c.score ? ` · ${x.c.score}` : \"\"}")
    t = t.replace("<span>Score ${r.min_score}+</span>", "<span>${r.min_score}+</span>")
    t = t.replace(
        "Pick it in a streamer's Setup to post there.",
        "Pick it in a creator's Setup to post there.",
    )
    t = t.replace(
        "Your streamers' newest videos, fastest-growing first.",
        "Your creators' newest videos, fastest-growing first.",
    )

    # Section headings commonly PeakCut-like
    reps = [
        ("Trending live now", "Live right now"),
        ("Famous streamers", "Creators to watch"),
        ("Campaigns paying now", "Deals paying now"),
        ("All live streams", "All live"),
        ("Start clipping live", "Start live cut"),
        ("No streamers yet", "No creators yet"),
        ("Add to my campaigns", "Save deal"),
        ("Next steps", "Get going"),
        ("Post queue", "Outbox"),
    ]
    for a, b in reps:
        t = t.replace(a, b)

    # Dock does not use the left mini rail
    t = t.replace(
        'try { /* LAYOUT V2 rail default */ if (localStorage.getItem("mini") !== "0") $("#app").classList.add("mini"); } catch {}',
        'try { $("#app").classList.remove("mini"); localStorage.removeItem("mini"); } catch {}',
    )
    return t


def main():
    t = INDEX.read_text(encoding="utf-8")
    t = replace_layout_block(t)
    t = patch_shell(t)
    INDEX.write_text(t, encoding="utf-8", newline="\n")
    print("dock v3 applied")


if __name__ == "__main__":
    main()
