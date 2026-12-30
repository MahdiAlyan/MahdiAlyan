"""Draws the pictures of the profile page. Run: python scripts/build.py"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""
MONO = "font-family=\"ui-monospace,'Cascadia Mono',Consolas,Menlo,monospace\""

THEMES = {
    "dark": dict(card="#12101c", line="#2c2742", title="#f4f2fb", text="#a7a1bd",
                 tag="#1e1a30", tagtext="#c9bdf7", accent="#a78bfa"),
    "light": dict(card="#fbfaff", line="#ddd6f3", title="#1c1730", text="#5b5470",
                  tag="#efeafd", tagtext="#5b3fc4", accent="#6d4be0"),
}
STATUS = {"Live": ("#34d399", "#0e8a5f"), "In development": ("#fbbf24", "#a16207"), "Prototype": ("#38bdf8", "#0369a1"),
          "Source code": ("#a78bfa", "#6d4be0")}

PROJECTS = [
    ("getishtirak", "getishtirak", "Live",
     ["Subscribers, monthly bills and collectors' cash", "for dish and internet distributors."],
     ["Django", "Nuxt", "PostgreSQL"]),
    ("phr", "PHR", "In development",
     ["Patient records for small clinics, with voice notes", "and scans read inside the browser."],
     ["Django", "React", "Docker"]),
    ("nexes-delivery", "Nexes Delivery", "Prototype",
     ["Orders, drivers and merchants' payments", "for a delivery company."],
     ["Bootstrap", "Arabic + English"]),
    ("nexes", "Nexes", "Live",
     ["The website of our studio, with a fluid", "WebGL opening and a blog."],
     ["Django", "WebGL"]),
    ("daftar-cafe", "Daftar Cafe", "Source code",
     ["Sales, stock and daily profit for a coffee shop", "with one owner, on several devices."],
     ["Django", "REST"]),
]


def card(name, status, lines, tags, theme):
    c = THEMES[theme]
    dot = STATUS[status][theme == "light"]
    parts, x = [], 24
    for tag in tags:
        width = round(len(tag) * 7.3 + 22)
        parts.append(
            f'<rect x="{x}" y="118" width="{width}" height="24" rx="12" fill="{c["tag"]}"/>'
            f'<text x="{x + width / 2}" y="134.5" text-anchor="middle" font-size="12" font-weight="600" '
            f'fill="{c["tagtext"]}" {FONT}>{escape(tag)}</text>')
        x += width + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="405" height="172" viewBox="0 0 405 172" role="img" aria-label="{escape(name)}: {escape(" ".join(lines))} {status}.">
<rect x="1" y="1" width="403" height="162" rx="14" fill="{c["card"]}" stroke="{c["line"]}"/>
<text x="24" y="42" font-size="20" font-weight="700" fill="{c["title"]}" {FONT}>{escape(name)}</text>
<text x="381" y="40" text-anchor="end" font-size="12" font-weight="600" fill="{dot}" {FONT}>&#9679; {status}</text>
<text x="24" y="72" font-size="14" fill="{c["text"]}" {FONT}>{escape(lines[0])}</text>
<text x="24" y="93" font-size="14" fill="{c["text"]}" {FONT}>{escape(lines[1])}</text>
{"".join(parts)}
</svg>
'''


def layer(x, y, rx, ry, name, fill, opacity, delay):
    """One see-through floor of the stack, seen from above and the side."""
    top = f"{x},{y - ry} {x + rx},{y} {x},{y + ry} {x - rx},{y}"
    grid = "".join(
        f'<path d="M{x - rx * (1 - t)} {y + ry * t}L{x + rx * t} {y - ry * (1 - t)}'
        f'M{x - rx * t} {y - ry * (1 - t)}L{x + rx * (1 - t)} {y + ry * t}"/>'
        for t in (0.25, 0.5, 0.75))
    return (
        f'<g><polygon points="{top}" fill="{fill}" fill-opacity="{opacity}" stroke="#c4b5fd" stroke-opacity=".55"/>'
        f'<g stroke="#c4b5fd" stroke-opacity=".16" fill="none">{grid}</g>'
        f'<circle class="p" style="animation-delay:{delay}s" cx="{x}" cy="{y}" r="4" fill="#fff"/>'
        f'<path d="M{x + rx} {y}h26" stroke="#c4b5fd" stroke-opacity=".45"/>'
        f'<text x="{x + rx + 34}" y="{y + 4}" font-size="12" fill="#b9b0d8" {MONO}>{name}</text></g>')


def banner():
    x = 872
    floors = (layer(x, 208, 118, 42, "database", "#4f46e5", ".34", 1.2)
              + layer(x, 150, 118, 42, "server", "#7c3aed", ".34", .6)
              + layer(x, 92, 118, 42, "screens", "#c026d3", ".28", 0))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-label="Mahdi Alayan, full-stack engineer">
<defs>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0c0a16"/><stop offset="1" stop-color="#17112b"/></linearGradient>
<radialGradient id="g" cx=".5" cy=".5" r=".5"><stop stop-color="#7c3aed" stop-opacity=".5"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
<linearGradient id="u" x1="0" x2="1"><stop stop-color="#818cf8"/><stop offset="1" stop-color="#e879f9"/></linearGradient>
<clipPath id="c"><rect width="1200" height="300" rx="18"/></clipPath>
<style>.p{{animation:p 3s ease-in-out infinite}}@keyframes p{{0%,60%,100%{{opacity:.35}}25%{{opacity:1}}}}@media(prefers-reduced-motion:reduce){{.p{{animation:none}}}}</style>
</defs>
<g clip-path="url(#c)">
<rect width="1200" height="300" fill="url(#b)"/>
<ellipse cx="{x}" cy="150" rx="380" ry="230" fill="url(#g)"/>
<path d="M{x} 92V208" stroke="#fff" stroke-opacity=".35" stroke-dasharray="3 5"/>
{floors}
<text x="60" y="92" font-size="16" letter-spacing="3" fill="#c4b5fd" {MONO}>FULL-STACK ENGINEER</text>
<text x="57" y="160" font-size="64" font-weight="800" letter-spacing="-1.5" fill="#fff" {FONT}>Mahdi Alayan</text>
<text x="60" y="205" font-size="21" fill="#b9b0d8" {FONT}>Business software, from the database to the screen.</text>
<rect x="60" y="232" width="72" height="4" rx="2" fill="url(#u)"/>
</g>
</svg>
'''


OUT.mkdir(exist_ok=True)
(OUT / "banner.svg").write_text(banner(), encoding="utf-8", newline="\n")
for file, *rest in PROJECTS:
    for theme in THEMES:
        (OUT / f"{file}-{theme}.svg").write_text(card(*rest, theme), encoding="utf-8", newline="\n")
