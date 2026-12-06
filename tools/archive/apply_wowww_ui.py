"""Apply Wowww-inspired dark craft tokens across web pages. Visual only — no DOM/JS rewiring."""
from pathlib import Path
import re

WEB = Path(__file__).resolve().parents[1] / "web"

DARK_ROOT = (
    ":root{"
    "--brand:#E5E6DD;--brand-hi:#FFFFFF;--brand-press:#C8C9C0;--brand-ink:#0A0A0A;"
    "--brand-soft:rgba(229,230,221,.08);--brand-line:#454A53;--brand-deep:#8C99A1;"
    "--head:#E5E6DD;--ink:#E5E6DD;--soft:rgba(229,230,221,.08);--line-b:#454A53;--deep:#8C99A1;"
    "--frame:#000000;--frame-2:#0C0D10;--frame-line:#2A2C31;--frame-text:#E5E6DD;--frame-dim:#8C99A1;"
    "--bg:#000000;--card:#0C0D10;--muted:#141518;--line:#2A2C31;--line-2:#3A3D44;"
    "--text:#E5E6DD;--dim:#8C99A1;--faint:#5A616A;--good:#B6FF4A;--good-soft:rgba(182,255,74,.12);"
    "--bad:#FF6B6B;--bad-soft:rgba(255,107,107,.14);--live:#FF6AD5;"
    "--r-lg:16px;--r:12px;--r-sm:8px;--ease:cubic-bezier(.2,.7,.2,1);color-scheme:dark}"
)

FONT = "https://fonts.googleapis.com/css2?family=Anton&family=DM+Sans:wght@400;500;600;700&display=swap"
FONT_CAP = (
    "https://fonts.googleapis.com/css2?family=Anton&family=Archivo+Black"
    "&family=DM+Sans:wght@400;500;600;700&family=Poppins:wght@600;700;800&display=swap"
)

PAGES = [
    "index.html",
    "landing.html",
    "auth.html",
    "reset.html",
    "legal.html",
    "admin.html",
]


def replace_root(html: str) -> str:
    m = re.search(r":root\{", html)
    if not m:
        raise SystemExit("no :root found")
    for marker in ("color-scheme:light}", "color-scheme:dark}"):
        end = html.find(marker, m.start())
        if end != -1:
            end += len(marker)
            return html[: m.start()] + DARK_ROOT + html[end:]
    end = html.find("}", m.start()) + 1
    return html[: m.start()] + DARK_ROOT + html[end:]


def swap_fonts(html: str, caption: bool) -> str:
    html = re.sub(
        r'href="https://fonts\.googleapis\.com/css2\?[^"]+"',
        f'href="{FONT_CAP if caption else FONT}"',
        html,
        count=1,
    )
    for a, b in (
        ('"Poppins","Segoe UI"', '"DM Sans","Segoe UI"'),
        ("'Poppins','Segoe UI'", "'DM Sans','Segoe UI'"),
        ('"Poppins", "Segoe UI"', '"DM Sans", "Segoe UI"'),
    ):
        html = html.replace(a, b)
    return html


def patch_shared_css(html: str) -> str:
    """Primary buttons are bone on dark — ink text, not white."""
    reps = [
        (".btn.primary{background:var(--brand);border-color:var(--brand);color:#fff}",
         ".btn.primary{background:var(--brand);border-color:var(--brand);color:var(--brand-ink)}"),
        (".btn.primary:hover{background:var(--brand-hi);border-color:var(--brand-hi)}",
         ".btn.primary:hover{background:var(--brand-hi);border-color:var(--brand-hi);color:var(--brand-ink)}"),
        (".btn.primary{background:var(--brand);border-color:var(--brand);color:#fff}.btn.primary:hover{background:var(--brand-hi);border-color:var(--brand-hi)}",
         ".btn.primary{background:var(--brand);border-color:var(--brand);color:var(--brand-ink)}.btn.primary:hover{background:var(--brand-hi);border-color:var(--brand-hi);color:var(--brand-ink)}"),
        # leftover warm light hardcodes that fight dark tokens
        ("#FFE9D8", "rgba(229,230,221,.08)"),
        ("#FFE0C2", "rgba(229,230,221,.1)"),
        ("#FFF1E6", "rgba(229,230,221,.08)"),
        ("#1F140D", "#0C0D10"),
        ("#3A2C25", "#2A2C31"),
        ("rgba(255,139,51,.14)", "rgba(229,230,221,.1)"),
        ("rgba(255,139,51,.45)", "rgba(124,92,255,.35)"),
        ("border-color:#FFB27A", "border-color:var(--brand)"),
        ("border-color:#D4CAC3", "border-color:var(--line-2)"),
        ("color:#FFB27A", "color:var(--brand)"),
        ("color:#FFC79D", "color:var(--brand-hi)"),
        ("color:#E9DED6", "color:var(--text)"),
        ("color:#FFF4EA", "color:var(--bone, var(--text))"),
        ("background:#1F140D", "background:var(--card)"),
        ("background:rgba(255,178,122,.25)", "background:rgba(229,230,221,.12)"),
        ("border:1px solid rgba(255,178,122,.25)", "border:1px solid var(--line-2)"),
    ]
    for a, b in reps:
        html = html.replace(a, b)
    return html


INDEX_OVERRIDES = """
/* Wowww dark craft — contrast fixes on top of token swap (no DOM changes) */
.btn.primary,.btn.primary:hover{color:var(--brand-ink)}
#selbar{background:var(--card);color:var(--text);border-color:var(--line-2)}
#selbar .btn{color:var(--text);border-color:var(--line-2)}
#selbar .btn:hover{background:var(--muted)}
#selbar .btn.primary{background:var(--brand);color:var(--brand-ink);border-color:var(--brand)}
#selbar .btn.primary:hover{background:var(--brand-hi)}
.pick-opt{color:var(--text)}.pick-opt:hover,.pick-opt:focus-visible{background:var(--muted);color:var(--text)}
.pick-new{color:var(--brand);border-top-color:var(--line)}
.pick-new:hover,.pick-new:focus-visible{background:var(--brand-soft);color:var(--brand-hi)}
.composer:has(#url:focus){border-color:var(--brand)}
.nav-item.on{background:var(--brand);color:var(--brand-ink)}.nav-item.on svg{color:var(--brand-ink)}
.cp-rate{background:var(--brand);color:var(--brand-ink)}
.side{border-right:1px solid var(--line);background:var(--bg)}
.topbar{background:rgba(0,0,0,.72);border-bottom:1px solid var(--line)}
"""


def patch_index(html: str) -> str:
    html = swap_fonts(html, caption=True)
    html = replace_root(html)
    html = patch_shared_css(html)
    if "Wowww dark craft" not in html:
        html = html.replace("</style>", INDEX_OVERRIDES + "</style>", 1)
    # Avatar gradient palette — chrome/iri instead of orange-first
    html = html.replace(
        'const GRADS = [["#FF8B33", "#FFB27A"], ["#7C5CFF", "#B9A7FF"], ["#0EA5E9", "#7DD3FC"], ["#10B981", "#6EE7B7"],',
        'const GRADS = [["#7C5CFF", "#46E0FF"], ["#FF6AD5", "#7C5CFF"], ["#46E0FF", "#B6FF4A"], ["#B6FF4A", "#FFB84A"],',
    )
    return html


def patch_landing(html: str) -> str:
    html = swap_fonts(html, caption=False)
    html = replace_root(html)
    html = patch_shared_css(html)
    html = html.replace('content="#FF8B33"', 'content="#000000"')
    html = html.replace(
        'colors: ["#FF8B33", "#0A0A0A", "#ffd2ae", "#ffe0c2", "#fff1e6"], shape: "horizon", lightMode: true',
        'colors: ["#7C5CFF", "#46E0FF", "#FF6AD5", "#B6FF4A", "#000000"], shape: "horizon", lightMode: false',
    )
    # Hero highlight — iridescent feel via bone pill instead of orange block
    html = html.replace(
        "h1 .hl{display:inline-block;background:var(--brand);color:var(--head);padding:0 .22em .06em;border-radius:.24em;margin-top:.08em}",
        "h1 .hl{display:inline-block;background:linear-gradient(120deg,#FF6AD5,#7C5CFF,#46E0FF,#B6FF4A);color:#0A0A0A;padding:0 .22em .06em;border-radius:.24em;margin-top:.08em}",
    )
    # Footer CTA was white text on brand — brand is bone now
    html = html.replace(
        "footer.site .fbrand a.fcta{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 16px;border-radius:10px;background:var(--brand);color:#fff;font-weight:600;text-decoration:none;transition:background-color .15s ease}",
        "footer.site .fbrand a.fcta{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 16px;border-radius:10px;background:var(--brand);color:var(--brand-ink);font-weight:600;text-decoration:none;transition:background-color .15s ease}",
    )
    # Nav bar on black
    html = html.replace(
        "header.nav{position:sticky;top:0;z-index:20;background:var(--card);color:var(--text);border-bottom:1px solid transparent;transition:border-color .2s ease}",
        "header.nav{position:sticky;top:0;z-index:20;background:rgba(0,0,0,.82);color:var(--text);border-bottom:1px solid transparent;backdrop-filter:blur(10px);transition:border-color .2s ease}",
    )
    # Display headings lean Anton
    if "font-family:Anton" not in html:
        html = html.replace(
            "h2{font-size:clamp(26px,3vw,36px);letter-spacing:-.035em;line-height:1.08;font-weight:600;color:var(--head)}",
            "h1,h2{font-family:Anton,Impact,sans-serif;font-weight:400;letter-spacing:.02em;text-transform:uppercase}"
            "h2{font-size:clamp(26px,3vw,40px);line-height:1.05;color:var(--head)}",
        )
        html = html.replace(
            "h1{font-size:clamp(30px,3.7vw,46px);line-height:1.08;letter-spacing:-.045em;font-weight:600;color:var(--head)}",
            "h1{font-size:clamp(34px,5vw,56px);line-height:1.02;color:var(--head)}",
        )
    return html


def patch_auth_like(html: str) -> str:
    html = swap_fonts(html, caption=False)
    html = replace_root(html)
    html = patch_shared_css(html)
    # Auth form panel on dark — keep readable
    html = html.replace(
        ".main{background:var(--card);margin:8px 8px 8px 0;border-radius:var(--r-lg);border:1px solid var(--line);display:grid;place-items:center;padding:32px 20px}",
        ".main{background:var(--card);margin:8px 8px 8px 0;border-radius:var(--r-lg);border:1px solid var(--line);display:grid;place-items:center;padding:32px 20px}",
    )
    html = html.replace(
        ".side h1 em{font-style:normal;color:var(--brand)}",
        ".side h1 em{font-style:normal;background:linear-gradient(120deg,#FF6AD5,#7C5CFF,#46E0FF,#B6FF4A);-webkit-background-clip:text;background-clip:text;color:transparent}",
    )
    html = html.replace(".note{background:#E6F5F0;color:#11705F", ".note{background:var(--good-soft);color:var(--good)")
    html = html.replace(
        ".btn.primary{background:var(--brand);border-color:var(--brand);color:#fff}",
        ".btn.primary{background:var(--brand);border-color:var(--brand);color:var(--brand-ink)}",
    )
    html = html.replace(
        ".btn.primary:hover{background:var(--brand-hi);border-color:var(--brand-hi)}",
        ".btn.primary:hover{background:var(--brand-hi);border-color:var(--brand-hi);color:var(--brand-ink)}",
    )
    return html


def patch_admin(html: str) -> str:
    html = swap_fonts(html, caption=False)
    html = replace_root(html)
    html = patch_shared_css(html)
    return html


def patch_legal(html: str) -> str:
    html = swap_fonts(html, caption=False)
    html = replace_root(html)
    html = patch_shared_css(html)
    html = html.replace("footer.site ul a:hover{color:#FF8B33}", "footer.site ul a:hover{color:var(--brand)}")
    return html


def main():
    handlers = {
        "index.html": patch_index,
        "landing.html": patch_landing,
        "auth.html": patch_auth_like,
        "reset.html": patch_auth_like,
        "legal.html": patch_legal,
        "admin.html": patch_admin,
    }
    for name in PAGES:
        path = WEB / name
        before = path.read_text(encoding="utf-8")
        after = handlers[name](before)
        path.write_text(after, encoding="utf-8", newline="\n")
        print(f"updated {name} ({len(after) - len(before):+d} bytes)")


if __name__ == "__main__":
    main()
