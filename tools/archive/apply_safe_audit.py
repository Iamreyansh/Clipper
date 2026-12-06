"""Safe audit batch for web/index.html: a11y, tour, rename copy, dead drawer, polish."""
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / "web" / "index.html"


def main() -> None:
    t = INDEX.read_text(encoding="utf-8")

    # --- shell markup: dock, not sidebar ---
    t = t.replace('<aside class="side" aria-label="Sidebar">',
                  '<aside class="side" aria-label="Main navigation">')
    t = t.replace(
        '''    <div class="side-head"><img class="logo" src="/brand/favicon.svg" alt="SAWPD"><img class="mark" src="/brand/favicon.svg" alt="SAWPD">
      <button class="icon-btn collapse" data-act="collapse" id="collapseBtn" aria-label="Collapse sidebar"></button></div>
    <nav class="nav" id="nav" aria-label="Main"></nav>
    <div class="side-foot" id="foot"></div>
  </aside>
  <div class="scrim" data-act="menu"></div>
  <main id="main">
    <header class="topbar"><button class="icon-btn menu" data-act="menu" id="menuBtn" aria-label="Open menu"></button>
      <span id="tpic"></span><div class="titles"><h1 id="title"></h1><p id="subtitle"></p></div><nav class="utabs" id="utabs" role="tablist" aria-label="Streamer sections"></nav><div class="row" id="actions"></div></header>''',
        '''    <div class="side-head" hidden><img class="logo" src="/brand/favicon.svg" alt="SAWPD"><img class="mark" src="/brand/favicon.svg" alt="SAWPD"></div>
    <nav class="nav" id="nav" aria-label="Main"></nav>
    <div class="side-foot" id="foot"></div>
  </aside>
  <main id="main">
    <header class="topbar">
      <span id="tpic"></span><div class="titles"><h1 id="title"></h1><p id="subtitle"></p></div><nav class="utabs" id="utabs" role="tablist" aria-label="Creator sections"></nav><div class="row" id="actions"></div></header>''',
    )

    # --- drawShell: aria-label on every dock control ---
    old_nav = '''const nav = (v, icon, label, extra = "") => `<button class="nav-item ${S.view === v ? "on" : ""}" data-act="go" data-v="${esc(v)}" title="${esc(label)}">${icon}<span class="label">${esc(label)}</span>${extra}</button>`;'''
    new_nav = '''const nav = (v, icon, label, extra = "") => `<button class="nav-item ${S.view === v ? "on" : ""}" data-act="go" data-v="${esc(v)}" title="${esc(label)}" aria-label="${esc(label)}">${icon}<span class="label" aria-hidden="true">${esc(label)}</span>${extra}</button>`;'''
    if old_nav not in t:
        raise SystemExit("nav helper not found")
    t = t.replace(old_nav, new_nav, 1)

    t = t.replace(
        '`<button class="nav-item" data-act="newcreator" title="Add creator">${ic("plusc")}<span class="label">Add creator</span></button>`',
        '`<button class="nav-item" data-act="newcreator" title="Add creator" aria-label="Add creator">${ic("plusc")}<span class="label" aria-hidden="true">Add creator</span></button>`',
    )
    t = t.replace(
        '`<a class="nav-item" href="/admin" title="Admin" style="text-decoration:none">${ic("shield")}<span class="label">Admin</span></a>`',
        '`<a class="nav-item" href="/admin" title="Admin" aria-label="Admin" style="text-decoration:none">${ic("shield")}<span class="label" aria-hidden="true">Admin</span></a>`',
    )
    t = t.replace(
        '''(k ? `<button class="ai-card ${S.view === "usage" ? "on" : ""}" data-act="go" data-v="usage" title="${k.ready ? `AI: ${esc(k.provider || "ready")}, ${k.today_calls || 0} calls today` : "The AI is not set up"}">
      <span class="ai-ic">${ic("bolt")}</span><span class="label">AI usage</span>''',
        '''(k ? `<button class="ai-card ${S.view === "usage" ? "on" : ""}" data-act="go" data-v="usage" title="${k.ready ? `AI: ${esc(k.provider || "ready")}, ${k.today_calls || 0} calls today` : "The AI is not set up"}" aria-label="AI usage">
      <span class="ai-ic">${ic("bolt")}</span><span class="label" aria-hidden="true">AI usage</span>''',
    )
    t = t.replace(
        '''<button class="me-btn" data-act="acctmenu" aria-haspopup="menu" aria-expanded="false" title="Account">${meAvatar(S.status.user)}<span class="label">Account</span>''',
        '''<button class="me-btn" data-act="acctmenu" aria-haspopup="menu" aria-expanded="false" title="Account" aria-label="Account">${meAvatar(S.status.user)}<span class="label" aria-hidden="true">Account</span>''',
    )

    # --- working / count as dock dots ---
    t = t.replace(
        ".nav-item .count,.nav-item .working,.nav-item .sb-tag{display:none!important}",
        """.nav-item .sb-tag{display:none!important}
.nav-item .count,.nav-item .working{
  position:absolute!important;top:6px!important;right:6px!important;left:auto!important;
  width:8px!important;height:8px!important;min-width:8px!important;padding:0!important;margin:0!important;
  border-radius:50%!important;background:var(--live)!important;color:transparent!important;font-size:0!important;
  line-height:0!important;overflow:hidden!important;display:block!important;border:0!important;
}
.nav-item .working i{display:none!important}""",
    )

    # --- tour: dock clearance + copy ---
    t = t.replace(
        "  // sel: what the step points at.  side: it lives in the sidebar (opened for the step on phones).  dock: where the card sits on phones.",
        "  // sel: what the step points at.  dock: where the card sits on phones (above the Mac dock).",
    )
    for old, new in [
        ('sel: \'#nav [data-v="discover"]\', side: 1, dock: "bottom"',
         'sel: \'#nav [data-v="discover"]\', dock: "bottom"'),
        ('sel: \'#nav [data-v="campaigns"]\', side: 1, dock: "bottom"',
         'sel: \'#nav [data-v="campaigns"]\', dock: "bottom"'),
        ('sel: \'#nav [data-act="newcreator"]\', side: 1, dock: "bottom"',
         'sel: \'#nav [data-act="newcreator"]\', dock: "bottom"'),
        ('sel: \'#nav [data-v="library"]\', side: 1, dock: "bottom"',
         'sel: \'#nav [data-v="library"]\', dock: "bottom"'),
        ('sel: "#foot .ai-card", side: 1, dock: "top"',
         'sel: "#foot .ai-card", dock: "top"'),
        ('sel: "#foot .me", side: 1, dock: "top"',
         'sel: "#foot .me", dock: "top"'),
    ]:
        t = t.replace(old, new)

    t = t.replace(
        '{t: "Your account and alerts", x: "The bell tells you when clips are ready or a recording ends. Settings, just above, is where you connect the accounts you post to.",',
        '{t: "Your account and alerts", x: "The bell tells you when clips are ready or a recording ends. Setup in the dock is where you link the channels you post to.",',
    )
    t = t.replace('next.innerHTML = last ? "Start clipping" : `Next${ic("arrowr")}`',
                  'next.innerHTML = last ? "Start cutting" : `Next${ic("arrowr")}`')

    old_place = '''  function placeCard(r, W, H) {
    const cw = card.offsetWidth, ch = card.offsetHeight, m = 12, gap = 18, fit = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
    let x = (W - cw) / 2, y = (H - ch) / 2;                                          // no target: the middle of the screen
    if (r && W < 700) y = steps[i].dock === "top" ? m : H - ch - m;                  // phones: docked away from the target
    else if (r) {
      const midY = fit(r.top + r.height / 2 - ch / 2, m, H - ch - m), midX = fit(r.left + r.width / 2 - cw / 2, m, W - cw - m);
      if (r.right + gap + cw <= W - m) { x = r.right + gap; y = midY; }              // beside it
      else if (r.left - gap - cw >= m) { x = r.left - gap - cw; y = midY; }
      else if (r.bottom + gap + ch <= H - m) { x = midX; y = r.bottom + gap; }       // under it
      else if (r.top - gap - ch >= m) { x = midX; y = r.top - gap - ch; }            // over it
      else { x = midX; y = r.top + r.height / 2 < H / 2 ? H - ch - m : m; }          // no room: the end that covers least of it
    }'''
    new_place = '''  function placeCard(r, W, H) {
    const cw = card.offsetWidth, ch = card.offsetHeight, m = 12, gap = 18, dock = 96, fit = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
    let x = (W - cw) / 2, y = (H - ch) / 2;                                          // no target: the middle of the screen
    if (r && W < 700) y = steps[i].dock === "top" ? m : Math.max(m, H - ch - dock);  // phones: sit above the Mac dock
    else if (r) {
      const midY = fit(r.top + r.height / 2 - ch / 2, m, H - ch - dock), midX = fit(r.left + r.width / 2 - cw / 2, m, W - cw - m);
      if (r.right + gap + cw <= W - m) { x = r.right + gap; y = midY; }              // beside it
      else if (r.left - gap - cw >= m) { x = r.left - gap - cw; y = midY; }
      else if (r.bottom + gap + ch <= H - dock) { x = midX; y = r.bottom + gap; }    // under it, clear of dock
      else if (r.top - gap - ch >= m) { x = midX; y = r.top - gap - ch; }            // over it
      else { x = midX; y = r.top + r.height / 2 < H / 2 ? Math.max(m, H - ch - dock) : m; }
    }'''
    if old_place not in t:
        raise SystemExit("placeCard not found")
    t = t.replace(old_place, new_place, 1)

    t = t.replace(
        'const r = el.getBoundingClientRect(), phone = innerWidth < 700, room = card.offsetHeight + 26;   // on phones the docked card takes its end of the screen\n'
        '      const top = Math.max(main.getBoundingClientRect().top + $(".topbar").offsetHeight + 14, phone && s.dock === "top" ? room : 0);\n'
        '      const bottom = innerHeight - (phone && s.dock !== "top" ? room : 14);',
        'const r = el.getBoundingClientRect(), phone = innerWidth < 700, room = card.offsetHeight + 26, dock = 96;\n'
        '      const top = Math.max(main.getBoundingClientRect().top + $(".topbar").offsetHeight + 14, phone && s.dock === "top" ? room : 0);\n'
        '      const bottom = innerHeight - (phone && s.dock !== "top" ? room + dock : dock);',
    )

    # --- dead menu / collapse handlers + init ---
    t = t.replace(
        '    if (a === "menu") return $("#app").classList.toggle("open");\n'
        '    if (a === "collapse") { const m = $("#app").classList.toggle("mini"); try { localStorage.setItem("mini", m ? "1" : ""); } catch {} return; }\n',
        '',
    )
    t = t.replace(
        '$("#collapseBtn").innerHTML = ic("sidebar"); $("#menuBtn").innerHTML = ic("menu");\n'
        'try { $("#app").classList.remove("mini"); localStorage.removeItem("mini"); } catch {}\n',
        'try { localStorage.removeItem("mini"); } catch {}\n',
    )

    # --- caption fallback highlight (not PeakCut orange) ---
    t = t.replace('hl:"#FF8B33"', 'hl:"#46E0FF"')

    # --- user-facing creator rename (keep API field names) ---
    reps = [
        ('${ic("search")}Find streamers</button>', '${ic("search")}Find creators</button>'),
        ("${n} streamer${n === 1 ? \"\" : \"s\"}", "${n} creator${n === 1 ? \"\" : \"s\"}"),
        ('placeholder="Search any streamer: Kai Cenat, IShowSpeed, Marlon…" aria-label="Search streamers"',
         'placeholder="Search any creator: Kai Cenat, IShowSpeed, Marlon…" aria-label="Search creators"'),
        ("Popular streamers: tap a name to watch, + to add", "Popular creators: tap a name to watch, + to add"),
        ("Save a streamer below and SAWPD clips them the moment they go live.",
         "Save a creator below and SAWPD clips them the moment they go live."),
        ("No streamer found with that name.", "No creator found with that name."),
        ("No new videos from your streamers in the last two weeks.",
         "No new videos from your creators in the last two weeks."),
        ("Add the streamer you clip, then pick them here.", "Add the creator you clip, then pick them here."),
        ("each streamer's clips, settings and accounts together.",
         "each creator's clips, settings and accounts together."),
        ("add them as a streamer and press Start recording.",
         "add them as a creator and press Start recording."),
        ("No clips for this streamer yet", "No clips for this creator yet"),
        ("Delete this streamer", "Delete this creator"),
        ("${ic(\"trash\")}Delete streamer</button>", '${ic("trash")}Delete creator</button>'),
        ("Your streamer", "Your creator"),
        ("Add to streamer", "Add to creator"),
        ("that streamer's clips.", "that creator's clips."),
        ("for this streamer will be listed here.", "for this creator will be listed here."),
        ("whenever a streamer goes live.", "whenever a creator goes live."),
        ("each streamer their own workspace.", "each creator their own workspace."),
        ('opt("cr", "All streamers"', 'opt("cr", "All creators"'),
        ("Streamer cam", "Creator cam"),
        ("Your streamer's camera goes in this box.", "Your creator's camera goes in this box."),
        ("Put the streamer's camera in the clip.", "Put the creator's camera in the clip."),
        ("${ic(\"plus\")}Add streamer cam</button>", '${ic("plus")}Add creator cam</button>'),
        ("each streamer posts to, in that creator's Setup.", "each creator posts to, in that creator's Setup."),
        ("isn't filed under a streamer.", "isn't filed under a creator."),
        ('{ok: "Delete streamer"', '{ok: "Delete creator"'),
        ("streamers, recordings, videos, clips,", "creators, recordings, videos, clips,"),
        ("off every streamer that uses it.", "off every creator that uses it."),
        ("with this streamer's settings.", "with this creator's settings."),
        ("Clipping it now with this streamer's settings.", "Clipping it now with this creator's settings."),
        ("Pick it for a streamer or a video.", "Pick it for a creator or a video."),
        ("${plural(users.length, \"streamer\")}", "${plural(users.length, \"creator\")}"),
        ("how loud the streamer got", "how loud the creator got"),
        ("the streamer gets much louder", "the creator gets much louder"),
        ("tag the streamer, a link, a disclosure", "tag the creator, a link, a disclosure"),
        ('placeholder="Clipped from @streamer · #ad"', 'placeholder="Clipped from @creator · #ad"'),
        ("Several streamers.", "Several creators."),
        ("One account can be shared by several streamers.", "One account can be shared by several creators."),
        ("Pick this campaign for a streamer,", "Pick this campaign for a creator,"),
        ("Streamer deleted", "Creator deleted"),
        ("Their videos are in All videos.", "Their videos are in Library."),
        ("Find a streamer and press one button: they become a streamer with auto-record on",
         "Find a creator and press one button: they become a creator with auto-record on"),
        ("Save streamer</button>", "Save creator</button>"),  # leftover if any
        ("Find any streamer", "Find a creator"),
    ]
    for a, b in reps:
        t = t.replace(a, b)

    INDEX.write_text(t, encoding="utf-8", newline="\n")
    print("safe audit applied to index.html")


if __name__ == "__main__":
    main()
