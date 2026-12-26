"""Genera los SVG del perfil (banner, neofetch e iconos) en assets/.

Uso:  python scripts/build_assets.py
Solo usa la libreria estandar. Para cambiar textos o colores, edita este archivo.
"""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(bg="#0D1117", panel="#161B22", border="#30363D", text="#E6EDF3",
                 muted="#8B949E", accent="#5EC4C0", status="#D29922"),
    "light": dict(bg="#FFFFFF", panel="#F6F8FA", border="#D0D7DE", text="#1F2328",
                  muted="#59636E", accent="#0A6E70", status="#9A6700"),
}

NEOFETCH = [
    ("OS", "Debian Linux x86_64"),
    ("Shell", "zsh"),
    ("pronouns", "he | him"),
    ("Name", "Luishiño Pericena Choque"),
    ("Title", "Cybersecurity Specialist | Application Security"),
    ("Location", "Santa Cruz, Bolivia"),
    ("Focus", "Defensive Security | Cloud Security | DevSecOps"),
    ("Frameworks", "Laravel, Flask, Astro, React, Spring Boot"),
    ("Languages", "Python, JavaScript, Bash, Java, SQL, C++, C#"),
    ("Learning", "Cloud Architecture, SecOps, Microservices"),
    ("Interests", "Cybersecurity, Linux, Open Source, Anime, Books"),
    ("Blog", "lpericena.blogspot.com"),
    ("Twitter", "@Lpericena"),
    ("LinkedIn", "linkedin.com/in/lpericena"),
]


def text(x, y, content, fill, size=18, weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" '
            f'font-weight="{weight}" {extra}>{escape(content)}</text>')


def window(c, width, height, title, label, body, style=""):
    """Marco comun: ventana de terminal con barra de titulo."""
    dots = "".join(
        f'<circle cx="{x}" cy="28" r="6" fill="none" stroke="{c["muted"]}" stroke-width="1.5"/>'
        for x in (30, 52, 74))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}" font-family="{FONT}">'
        f'<title>{escape(label)}</title>{style}'
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" '
        f'fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="2"/>'
        f'<path d="M2 54H{width - 2}" stroke="{c["border"]}" stroke-width="1.5"/>{dots}'
        f'{text(width / 2, 34, title, c["muted"], 15, extra='text-anchor="middle"')}'
        f'{body}</svg>\n'
    )


def banner(c):
    style = ("<style>.cursor{animation:blink 1.2s steps(1) infinite}"
             "@keyframes blink{50%{opacity:0}}"
             "@media (prefers-reduced-motion:reduce){.cursor{animation:none}}</style>")

    # Topologia de red: decorativa y muy tenue
    nodes = [(778, 88), (830, 118), (786, 170), (838, 214), (792, 262), (828, 320), (770, 322)]
    links = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 6)]
    net = "".join(
        f'<path d="M{nodes[a][0]} {nodes[a][1]}L{nodes[b][0]} {nodes[b][1]}" '
        f'stroke="{c["border"]}" stroke-width="1.5"/>' for a, b in links)
    net += "".join(
        f'<circle cx="{x}" cy="{y}" r="5" fill="{c["bg"]}" stroke="{c["accent"]}" '
        f'stroke-width="1.5" opacity=".7"/>' for x, y in nodes)

    body = net
    body += text(48, 102, "$ whoami", c["muted"], 22)
    body += text(48, 178, "Luishiño Pericena", c["text"], 68, 700)
    body += f'<rect class="cursor" x="166" y="82" width="12" height="24" fill="{c["accent"]}"/>'
    body += text(48, 232, "Cybersecurity · Application Security", c["accent"], 32, 600)
    body += text(48, 276, "Defensive · Web & API · Cloud · DevSecOps", c["text"], 23)
    body += text(48, 322, "Santa Cruz, Bolivia", c["muted"], 20)

    # Panel con las funciones de NIST CSF 2.0
    body += (f'<rect x="856" y="78" width="308" height="258" rx="8" '
             f'fill="{c["panel"]}" stroke="{c["border"]}"/>')
    body += text(878, 112, "NIST CSF 2.0", c["status"], 18, 700, 'letter-spacing="1"')
    body += f'<path d="M856 128H1164" stroke="{c["border"]}"/>'
    for i, name in enumerate(["Govern", "Identify", "Protect", "Detect", "Respond", "Recover"]):
        y = 158 + i * 32
        body += f'<rect x="878" y="{y - 13}" width="12" height="12" rx="2" fill="{c["accent"]}"/>'
        body += text(904, y, name, c["text"], 20)
        body += text(1142, y, f"0{i + 1}", c["muted"], 16, extra='text-anchor="end"')

    label = ("Luishiño Pericena: ciberseguridad y seguridad de aplicaciones. "
             "Santa Cruz, Bolivia.")
    return window(c, 1200, 360, "pericena@github: ~", label, body, style)


def neofetch(c):
    avatar = base64.b64encode((ASSETS / "avatar.png").read_bytes()).decode()
    body = (f'<image x="36" y="128" width="340" height="340" '
            f'href="data:image/png;base64,{avatar}"/>'
            f'<circle cx="206" cy="298" r="174" fill="none" stroke="{c["accent"]}" stroke-width="2"/>')

    x, value_x = 416, 578
    body += text(x, 94, "$ neofetch", c["muted"], 20)
    body += text(x, 134, "Pericena@github", c["accent"], 24, 700)
    body += f'<path d="M{x} 150H1164" stroke="{c["border"]}" stroke-width="1.5"/>'
    y = 182
    for key, value in NEOFETCH:
        body += text(x, y, key, c["accent"], 20, 700)
        body += text(value_x - 20, y, ":", c["muted"], 20)
        body += text(value_x, y, value, c["text"], 20)
        y += 30
    for i, color in enumerate(("border", "muted", "text", "accent", "status")):
        body += f'<rect x="{x + i * 34}" y="{y - 8}" width="34" height="18" fill="{c[color]}"/>'

    label = "neofetch de Pericena: " + "; ".join(f"{k}: {v}" for k, v in NEOFETCH)
    return window(c, 1200, y + 34, "zsh — neofetch", label, body)


# Iconos: un solo trazo, mismo estilo, legibles sobre fondo claro u oscuro
ICONS = {
    "github": ("GitHub", '<circle cx="5" cy="4" r="2.5"/><circle cx="5" cy="16" r="2.5"/>'
                         '<circle cx="15" cy="6" r="2.5"/><path d="M5 6.5v7M15 8.5c0 4-6 3-9 6"/>'),
    "linkedin": ("LinkedIn", '<rect x="1" y="1" width="18" height="18" rx="3"/>'
                             '<path d="M6 9v6M6 5.5v.5M10 15V9M10 11.5c1-3 5-3 5 0V15"/>'),
    "blog": ("Blog", '<path d="M3 3c8 0 14 6 14 14M3 9c5 0 8 3 8 8"/><circle cx="4" cy="16" r="1.5"/>'),
    "aws-builder": ("AWS Builder", '<path d="M5 16a4 4 0 010-8 6 6 0 0111.500 1.500A3.300 3.300 0 0115.500 16z"/>'),
    "x": ("X", '<path d="M3 3l14 14M17 3L3 17"/>'),
    "instagram": ("Instagram", '<rect x="1.500" y="1.500" width="17" height="17" rx="5"/>'
                               '<circle cx="10" cy="10" r="4"/><path d="M14.800 5.200v.100"/>'),
    "facebook": ("Facebook", '<circle cx="10" cy="10" r="9"/><path d="M13 5.500h-1c-1.500 0-2 1-2 2.500v11M7 11h5.500"/>'),
}


def icon(label, glyph):
    width = int(52 + len(label) * 9.2)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="36" viewBox="0 0 {width} 36" '
        f'role="img" aria-label="{label}" font-family="{FONT}"><title>{label}</title>'
        f'<rect x=".75" y=".75" width="{width - 1.5}" height="34.5" rx="7" fill="none" '
        f'stroke="#6E7781" stroke-width="1.5"/>'
        f'<g transform="translate(12 8)" fill="none" stroke="#2F8F8B" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round">{glyph}</g>'
        f'<text x="40" y="23" fill="#6E7781" font-size="14" font-weight="700" '
        f'textLength="{width - 52}" lengthAdjust="spacingAndGlyphs">{label}</text></svg>\n'
    )


def main():
    (ASSETS / "icons").mkdir(parents=True, exist_ok=True)
    for theme, colors in THEMES.items():
        (ASSETS / f"banner-{theme}.svg").write_text(banner(colors), encoding="utf-8")
        (ASSETS / f"neofetch-{theme}.svg").write_text(neofetch(colors), encoding="utf-8")
    for name, (label, glyph) in ICONS.items():
        (ASSETS / "icons" / f"{name}.svg").write_text(icon(label, glyph), encoding="utf-8")


if __name__ == "__main__":
    main()
