"""One-shot: light Poppins shell + Bencho island hooks on all web pages."""
from pathlib import Path
import re

WEB = Path(__file__).resolve().parents[1] / "web"

LIGHT_ROOT = (
    ":root{"
    "--brand:#FF8B33;--brand-hi:#FFA15C;--brand-press:#E67828;--brand-ink:#1A120C;"
    "--brand-soft:#FFF1E6;--brand-line:#FFD2A8;--brand-deep:#C45E12;"
    "--head:#0A0A0A;--ink:#0A0A0A;--soft:#FFF1E6;--line-b:#FFD2A8;--deep:#C45E12;"
    "--frame:#FAFAFA;--frame-2:#F4F4F5;--frame-line:#E4E4E7;--frame-text:#0A0A0A;--frame-dim:#71717A;"
    "--bg:#FFFFFF;--card:#FFFFFF;--muted:#F4F4F5;--line:#E4E4E7;--line-2:#D4D4D8;"
    "--text:#0A0A0A;--dim:#52525B;--faint:#A1A1AA;--good:#16A34A;--good-soft:#E8F8EE;"
    "--bad:#DC2626;--bad-soft:#FEECEC;--live:#E5323F;"
    "--r-lg:16px;--r:12px;--r-sm:8px;--ease:cubic-bezier(.2,.7,.2,1);color-scheme:light}"
)

POPPINS = "https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap"
POPPINS_CAP = (
    "https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800"
    "&family=Archivo+Black&family=Anton&display=swap"
)


def swap_font_link(html: str, caption: bool = False) -> str:
    html = re.sub(
        r'href="https://fonts\.googleapis\.com/css2\?[^"]+"',
        f'href="{POPPINS_CAP if caption else POPPINS}"',
        html,
        count=1,
    )
    return html.replace('"Geist","Segoe UI"', '"Poppins","Segoe UI"').replace(
        "'Geist','Segoe UI'", "'Poppins','Segoe UI'"
    )


def replace_root(html: str) -> str:
    m = re.search(r":root\{", html)
    if not m:
        raise SystemExit("no :root found")
    # Prefer dark → light swap; fall back to first :root block ending at first }
    marker = "color-scheme:dark}"
    end = html.find(marker, m.start())
    if end != -1:
        end += len(marker)
    else:
        # already light or missing — replace until matching first top-level }
        end = html.find("}", m.start()) + 1
        # may be nested-less :root
    return html[: m.start()] + LIGHT_ROOT + html[end:]


def ensure_tokens(html: str) -> str:
    if 'href="/tokens.css"' in html:
        return html
    return html.replace(
        '<link rel="icon"',
        '<link rel="stylesheet" href="/tokens.css">\n<link rel="icon"',
        1,
    )


def patch_index():
    path = WEB / "index.html"
    t = path.read_text(encoding="utf-8")
    t = swap_font_link(t, caption=True)
    t = replace_root(t)
    t = ensure_tokens(t)
    overrides = """
.pick-opt{color:var(--text)}.pick-opt:hover,.pick-opt:focus-visible{background:var(--muted);color:var(--text)}
.pick-new{color:var(--brand-deep);border-top-color:var(--line)}.pick-new:hover,.pick-new:focus-visible{background:var(--brand-soft);color:var(--brand-deep)}
#selbar{background:var(--text);color:#fff;border-color:var(--line-2)}
#selbar .btn{color:#fff;border-color:rgba(255,255,255,.25)}#selbar .btn:hover{background:rgba(255,255,255,.1)}
#selbar .btn.primary{background:var(--brand);color:#fff;border-color:var(--brand)}#selbar .btn.primary:hover{background:var(--brand-hi)}
.composer:has(#url:focus){border-color:var(--brand)}
.lc-over{background:linear-gradient(transparent,rgba(10,10,10,.72))}
.side{border-right:1px solid var(--line)}
.nav-item.on{color:#fff}.nav-item.on svg{color:#fff}
.btn.primary{color:#fff}
.island-app-dock{position:fixed;right:16px;bottom:16px;z-index:80;display:flex;flex-direction:column;gap:12px;align-items:flex-end;pointer-events:none}
.island-app-dock>*{pointer-events:auto}
.island-app-panel{margin:20px 0;padding:18px;border:1px solid var(--line);border-radius:var(--r-lg);background:var(--card);display:grid;gap:20px;justify-items:center}
.island-app-panel h3{font-size:15px;font-weight:600;color:var(--head);justify-self:start;width:100%}
"""
    if "island-app-dock{" not in t:
        t = t.replace("</style>", overrides + "</style>", 1)
    head = """
<link rel="stylesheet" href="/islands/assets/mount.css">
<link rel="stylesheet" href="/islands/assets/app.css">
<link rel="stylesheet" href="/islands/assets/Seek.css">
"""
    if "/islands/assets/app.css" not in t:
        t = t.replace("</head>", head + "</head>", 1)
    dock = """
<div class="island-app-dock" aria-label="Notifications demo"><div id="island-app-toasts" class="bencho-root"></div></div>
<div id="island-app-panel" class="island-app-panel bencho-root" hidden>
  <h3>Interactive controls</h3>
  <div id="island-app-seek"></div>
  <div id="island-app-aspect"></div>
  <div id="island-app-confirm"></div>
</div>
"""
    if "island-app-toasts" not in t:
        t = t.replace('<div id="toasts"', dock + '<div id="toasts"', 1)
    if "/islands/app.js" not in t:
        t = t.replace(
            "</body>",
            '<script type="module" src="/islands/app.js"></script>\n</body>',
            1,
        )
    # Reveal Bencho tools panel from account menu via small helper (non-breaking)
    helper = """
<script>
window.SawpdShowIslands=function(){var p=document.getElementById("island-app-panel");if(!p)return;p.hidden=!p.hidden;if(!p.hidden&&window.SawpdIslands)window.SawpdIslands.remount();};
</script>
"""
    if "SawpdShowIslands" not in t:
        t = t.replace(
            '<script type="module" src="/islands/app.js"></script>',
            '<script type="module" src="/islands/app.js"></script>\n' + helper,
            1,
        )
    path.write_text(t, encoding="utf-8")
    assert "color-scheme:light" in t and "Poppins" in t
    print("patched", path.name)


def patch_landing():
    path = WEB / "landing.html"
    t = path.read_text(encoding="utf-8")
    t = swap_font_link(t)
    t = replace_root(t)
    t = ensure_tokens(t)
    # Light footer
    t = t.replace("footer.site{background:#1E1612;color:#B9A597;", "footer.site{background:var(--muted);color:var(--dim);")
    t = t.replace("footer.site .fbrand p{max-width:300px;line-height:1.6;margin:0 0 18px;color:#B9A597}", "footer.site .fbrand p{max-width:300px;line-height:1.6;margin:0 0 18px;color:var(--dim)}")
    t = t.replace("footer.site .fbrand a.fcta:hover{background:#FF9A4C}", "footer.site .fbrand a.fcta:hover{background:var(--brand-hi)}")
    t = t.replace("footer.site h4{font-size:13px;font-weight:600;color:#fff;margin:4px 0 14px}", "footer.site h4{font-size:13px;font-weight:600;color:var(--head);margin:4px 0 14px}")
    t = t.replace("footer.site ul a{color:#B9A597;text-decoration:none;transition:color .15s ease}", "footer.site ul a{color:var(--dim);text-decoration:none;transition:color .15s ease}")
    t = t.replace("footer.site ul a:hover{color:#FF8B33}", "footer.site ul a:hover{color:var(--brand)}")
    t = t.replace(
        "footer.site .fbottom{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:44px;padding-top:20px;border-top:1px solid rgba(255,255,255,.08);font-size:13px;color:#8C7B70}",
        "footer.site .fbottom{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:44px;padding-top:20px;border-top:1px solid var(--line);font-size:13px;color:var(--faint)}",
    )
    t = t.replace("footer.site .fbrand a.fcta{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 16px;border-radius:10px;background:var(--brand);color:var(--ink);font-weight:600;text-decoration:none;transition:background-color .15s ease}",
                  "footer.site .fbrand a.fcta{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 16px;border-radius:10px;background:var(--brand);color:#fff;font-weight:600;text-decoration:none;transition:background-color .15s ease}")
    # open band stays contrasted: dark frame on light site
    t = t.replace(
        ".open{background:var(--frame);color:var(--frame-text);padding:56px 0}",
        ".open{background:#0A0A0A;color:#F4F4F5;padding:56px 0}",
    )
    t = t.replace(".open h2{color:#fff;max-width:760px}", ".open h2{color:#fff;max-width:760px}")
    t = t.replace(".open .sub{color:var(--frame-dim)}", ".open .sub{color:#A1A1AA}")
    t = t.replace(".trio div{background:var(--frame);padding:22px 24px}", ".trio div{background:#0A0A0A;padding:22px 24px}")
    t = t.replace(".btn.primary{background:linear-gradient(180deg,var(--brand-hi),var(--brand));border-color:var(--brand);color:var(--ink)}",
                  ".btn.primary{background:var(--brand);border-color:var(--brand);color:#fff}")
    t = t.replace(".btn.primary:hover{background:linear-gradient(180deg,#FFB27A,var(--brand-hi));border-color:var(--brand-hi)}",
                  ".btn.primary:hover{background:var(--brand-hi);border-color:var(--brand-hi)}")
    # Island CSS helpers
    extra = """
.island-band{padding:48px 0;border-top:1px solid var(--line);background:var(--bg)}
.island-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:28px;align-items:center;justify-items:center;margin-top:28px}
.island-grid .slot{min-height:120px;width:100%;display:flex;justify-content:center}
.hero-islands{display:flex;justify-content:center;gap:24px;flex-wrap:wrap;margin:28px auto 0;padding:0 24px 36px;max-width:980px}
"""
    if ".island-band{" not in t:
        t = t.replace("</style>", extra + "</style>", 1)
    head = """
<link rel="stylesheet" href="/islands/assets/mount.css">
<link rel="stylesheet" href="/islands/assets/landing.css">
<link rel="stylesheet" href="/islands/assets/Seek.css">
"""
    if "/islands/assets/landing.css" not in t:
        t = t.replace("</head>", head + "</head>", 1)
    # Insert island mounts after reel
    block = """
<div class="hero-islands">
  <div id="island-card-swap" class="bencho-root slot"></div>
</div>
<section class="island-band" id="feel"><div class="wrap">
  <p class="kicker">Feel</p>
  <h2>Interactive pieces from <span>Bencho</span></h2>
  <p class="sub">Real components mounted into this page — search, counters, toasts and checklists — without rewriting the app.</p>
  <div class="island-grid">
    <div id="island-seek" class="bencho-root slot"></div>
    <div id="island-counter" class="bencho-root slot"></div>
    <div id="island-toasts" class="bencho-root slot"></div>
    <div id="island-checklist" class="bencho-root slot"></div>
  </div>
</div></section>
"""
    if "island-card-swap" not in t:
        t = t.replace(
            '<p class="reel-note">The three caption styles, rendered by SAWPD itself.</p>',
            '<p class="reel-note">The three caption styles, rendered by SAWPD itself.</p>\n' + block,
            1,
        )
    # Footer logo for light: use logo.svg
    t = t.replace('src="/brand/logo-light.svg" alt="SAWPD" width="120"', 'src="/brand/logo.svg" alt="SAWPD" width="120"')
    if "/islands/landing.js" not in t:
        t = t.replace("</body>", '<script type="module" src="/islands/landing.js"></script>\n</body>', 1)
    # Hero ascii colors for light
    t = t.replace('colors: ["#ffb27a", "#ffffff"', 'colors: ["#FF8B33", "#0A0A0A"')
    path.write_text(t, encoding="utf-8")
    print("patched", path.name)


def patch_auth():
    path = WEB / "auth.html"
    t = path.read_text(encoding="utf-8")
    t = swap_font_link(t)
    t = replace_root(t)
    t = ensure_tokens(t)
    t = t.replace(
        ".btn.primary{background:linear-gradient(180deg,var(--brand-hi),var(--brand));border-color:var(--brand);color:var(--ink)}",
        ".btn.primary{background:var(--brand);border-color:var(--brand);color:#fff}",
    )
    t = t.replace(
        ".btn.primary:hover{background:linear-gradient(180deg,#FFB27A,var(--brand-hi));border-color:var(--brand-hi)}",
        ".btn.primary:hover{background:var(--brand-hi);border-color:var(--brand-hi)}",
    )
    # Auth side panel: black brand panel on light page
    t = t.replace(
        "body{min-height:100vh;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);background:var(--frame)}",
        "body{min-height:100vh;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);background:var(--bg)}",
    )
    t = t.replace(
        ".side{color:var(--frame-text);padding:40px 48px;display:flex;flex-direction:column;justify-content:space-between;min-height:100vh}",
        ".side{background:#0A0A0A;color:#F4F4F5;padding:40px 48px;display:flex;flex-direction:column;justify-content:space-between;min-height:100vh}",
    )
    t = t.replace(".side h1{font-size:clamp(30px,3.2vw,42px);line-height:1.1;letter-spacing:-.03em;font-weight:700;color:#fff;max-width:440px}",
                  ".side h1{font-size:clamp(30px,3.2vw,42px);line-height:1.1;letter-spacing:-.03em;font-weight:700;color:#fff;max-width:440px}")
    t = t.replace(".card h2{font-size:28px;font-weight:700;letter-spacing:-.03em;color:var(--head)}",
                  ".card h2{font-size:28px;font-weight:700;letter-spacing:-.03em;color:var(--head)}")
    t = t.replace(".main{background:var(--card);margin:8px 8px 8px 0;border-radius:var(--r-lg);display:grid;place-items:center;padding:32px 20px}",
                  ".main{background:var(--card);margin:8px 8px 8px 0;border-radius:var(--r-lg);border:1px solid var(--line);display:grid;place-items:center;padding:32px 20px}")
    head = """
<link rel="stylesheet" href="/islands/assets/mount.css">
<link rel="stylesheet" href="/islands/assets/auth.css">
"""
    if "/islands/assets/auth.css" not in t:
        t = t.replace("</head>", head + "</head>", 1)
    # Replace visible fields with island + keep hidden inputs for existing JS
    old = """  <form id="f" novalidate>
    <div class="err" id="err" role="alert"></div>
    <label id="namebox">Your name<input id="name" autocomplete="name" placeholder="What should we call you?" maxlength="80"></label>
    <label>Email<input id="email" type="email" autocomplete="email" placeholder="you@example.com" required></label>
    <label><span class="pwrow">Password<a href="/reset" id="forgot">Forgot password?</a></span><span class="pwbox"><input id="password" type="password" required minlength="8" placeholder="Your password"><button type="button" id="pwshow" aria-label="Show password" aria-pressed="false"><svg viewBox="0 0 256 256" aria-hidden="true"><path d="M247.31,124.76c-.35-.79-8.82-19.58-27.65-38.41C194.57,61.26,162.88,48,128,48S61.43,61.26,36.34,86.35C17.51,105.18,9,124,8.69,124.76a8,8,0,0,0,0,6.5c.35.79,8.82,19.57,27.65,38.4C61.43,194.74,93.12,208,128,208s66.57-13.26,91.66-38.34c18.83-18.83,27.3-37.61,27.65-38.4A8,8,0,0,0,247.31,124.76ZM128,192c-30.78,0-57.67-11.19-79.93-33.25A133.47,133.47,0,0,1,25,128,133.33,133.33,0,0,1,48.07,97.25C70.33,75.19,97.22,64,128,64s57.67,11.19,79.93,33.25A133.46,133.46,0,0,1,231.05,128C223.84,141.46,192.43,192,128,192Zm0-112a48,48,0,1,0,48,48A48.05,48.05,0,0,0,128,80Zm0,80a32,32,0,1,1,32-32A32,32,0,0,1,128,160Z"/></svg></button></span><span class="hint" id="pwhint">At least 8 characters.</span></label>
    <button class="btn primary" id="go"></button>
  </form>"""
    new = """  <form id="f" novalidate>
    <div class="err" id="err" role="alert"></div>
    <div id="island-auth-fields" class="bencho-root"></div>
    <input id="name" autocomplete="name" maxlength="80" hidden>
    <input id="email" type="email" autocomplete="email" required hidden>
    <input id="password" type="password" required minlength="8" hidden>
    <p class="pwrow" id="forgotrow" style="justify-content:flex-end;margin:4px 0 0"><a href="/reset" id="forgot">Forgot password?</a></p>
    <span class="hint" id="pwhint" style="display:block;text-align:center;margin-top:6px">At least 8 characters.</span>
    <button class="btn primary" id="go" style="margin-top:8px"></button>
  </form>"""
    if "island-auth-fields" not in t:
        if old not in t:
            raise SystemExit("auth form block not found")
        t = t.replace(old, new, 1)
    # pwshow handler may break — guard it
    t = t.replace(
        '$("pwshow").addEventListener("click", () => {\n  const p = $("password"), on = p.type === "password";\n  p.type = on ? "text" : "password";\n  $("pwshow").setAttribute("aria-pressed", String(on));\n  $("pwshow").setAttribute("aria-label", on ? "Hide password" : "Show password");\n  p.focus();\n});',
        'if ($("pwshow")) $("pwshow").addEventListener("click", () => {\n  const p = $("password"), on = p.type === "password";\n  p.type = on ? "text" : "password";\n  $("pwshow").setAttribute("aria-pressed", String(on));\n  $("pwshow").setAttribute("aria-label", on ? "Hide password" : "Show password");\n  p.focus();\n});',
    )
    t = t.replace('$("namebox").hidden = !up; $("pwhint").hidden = !up; $("forgot").hidden = up;',
                  '$("pwhint").hidden = !up; $("forgot").hidden = up; if ($("forgotrow")) $("forgotrow").hidden = up;')
    if "/islands/auth.js" not in t:
        t = t.replace("</body>", '<script type="module" src="/islands/auth.js"></script>\n</body>', 1)
    path.write_text(t, encoding="utf-8")
    print("patched", path.name)


def patch_simple(name: str, caption: bool = False):
    path = WEB / name
    t = path.read_text(encoding="utf-8")
    if "fonts.googleapis.com" in t:
        t = swap_font_link(t, caption=caption)
    else:
        # legal has no google fonts link — add Poppins
        t = t.replace(
            '<link rel="icon"',
            f'<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            f'<link href="{POPPINS}" rel="stylesheet">\n'
            f'<link rel="icon"',
            1,
        )
        t = t.replace('"Geist","Segoe UI"', '"Poppins","Segoe UI"')
    t = replace_root(t)
    t = ensure_tokens(t)
    t = t.replace('"Geist","Segoe UI"', '"Poppins","Segoe UI"')
    # legal fixes
    if name == "legal.html":
        t = t.replace("p,li{color:#3B2E27}", "p,li{color:var(--dim)}")
        t = t.replace(".bar nav a:hover{background:#EDE3DB;color:var(--text)}", ".bar nav a:hover{background:var(--muted);color:var(--text)}")
        t = t.replace(
            'body[data-page=acceptable-use] nav a[href="/acceptable-use"],body[data-page=data-deletion] nav a[href="/data-deletion"]{background:var(--brand);color:var(--head)}',
            'body[data-page=acceptable-use] nav a[href="/acceptable-use"],body[data-page=data-deletion] nav a[href="/data-deletion"]{background:var(--brand);color:#fff}',
        )
        t = t.replace("footer.site{background:#1E1612;color:#B9A597;", "footer.site{background:var(--muted);color:var(--dim);")
        t = t.replace("color:#B9A597", "color:var(--dim)")
        t = t.replace("color:#fff;margin:4px 0 14px", "color:var(--head);margin:4px 0 14px")
        t = t.replace("border-top:1px solid rgba(255,255,255,.08);font-size:13px;color:#8C7B70", "border-top:1px solid var(--line);font-size:13px;color:var(--faint)")
        t = t.replace('src="/brand/logo-light.svg"', 'src="/brand/logo.svg"')
        t = t.replace("color:var(--ink);font-weight:600;text-decoration:none;transition:background-color .15s ease}", "color:#fff;font-weight:600;text-decoration:none;transition:background-color .15s ease}")
    if name == "admin.html":
        t = t.replace("::-webkit-scrollbar-thumb{background:#E2D9D7;border-radius:999px;border:3px solid #fff}",
                      "::-webkit-scrollbar-thumb{background:var(--line-2);border-radius:999px;border:3px solid var(--bg)}")
        t = t.replace(".nav-item.on{background:var(--brand);color:var(--brand-ink);font-weight:600}",
                      ".nav-item.on{background:var(--brand);color:#fff;font-weight:600}")
        t = t.replace(".nav-item.on svg{color:var(--brand-ink)}", ".nav-item.on svg{color:#fff}")
        t = t.replace(".side{background:var(--frame);color:var(--frame-text);",
                      ".side{background:var(--frame);color:var(--frame-text);border-right:1px solid var(--line);")
    if name == "reset.html":
        t = t.replace(
            "body{min-height:100vh;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);background:var(--frame)}",
            "body{min-height:100vh;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);background:var(--bg)}",
        )
        t = t.replace(
            ".side{color:var(--frame-text);padding:40px 48px;display:flex;flex-direction:column;justify-content:space-between;min-height:100vh}",
            ".side{background:#0A0A0A;color:#F4F4F5;padding:40px 48px;display:flex;flex-direction:column;justify-content:space-between;min-height:100vh}",
        )
        t = t.replace(
            ".btn.primary{background:var(--brand);border-color:var(--brand);color:var(--ink)}",
            ".btn.primary{background:var(--brand);border-color:var(--brand);color:#fff}",
        )
    path.write_text(t, encoding="utf-8")
    print("patched", path.name)


def ensure_tokens_route_note():
    # tokens.css is under web/; serve via brand-like route or assets — add server if missing
    pass


if __name__ == "__main__":
    patch_index()
    patch_landing()
    patch_auth()
    patch_simple("reset.html")
    patch_simple("legal.html")
    patch_simple("admin.html")
    print("done")
