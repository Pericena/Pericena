"""Genera los SVG del perfil (tarjeta de perfil y estadisticas) en assets/.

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

# Lineas del neofetch: (clave, valor ancho, lineas en movil)
NEOFETCH = [
    ("OS", "Debian Linux x86_64 · zsh", None),
    ("pronouns", "he | him", None),
    ("Location", "Santa Cruz, Bolivia", None),
    ("Focus", "Defensive Security · Cloud Security · DevSecOps",
     ["Defensive Security · Cloud Security", "DevSecOps"]),
    ("Frameworks", "Laravel, Flask, Astro, React, Spring Boot",
     ["Laravel, Flask, Astro, React,", "Spring Boot"]),
    ("Languages", "Python, JavaScript, Bash, Java, SQL, C++, C#",
     ["Python, JavaScript, Bash, Java,", "SQL, C++, C#"]),
    ("Learning", "Cloud Architecture, SecOps, Microservices",
     ["Cloud Architecture, SecOps,", "Microservices"]),
    ("Interests", "Linux, Open Source, Anime, Books", None),
]

# Datos del grafico: repos publicos propios (sin forks) a diciembre 2026, y reconocimientos del CV
LANGUAGES = [("HTML", 16), ("Python", 13), ("Shell", 9), ("VBScript", 8), ("JavaScript", 7)]
AWARDS = [("2021", 2), ("2023", 2), ("2026", 4)]

def text(x, y, content, fill, size=18, weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" '
            f'font-weight="{weight}" {extra}>{escape(content)}</text>')


def card(c, width, height, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}" font-family="{FONT}">'
            f'<title>{escape(label)}</title>'
            f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" '
            f'fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="2"/>{body}</svg>\n')


def avatar(c, x, y, size):
    data = base64.b64encode((ASSETS / "avatar.png").read_bytes()).decode()
    r = size / 2
    return (f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/png;base64,{data}"/>'
            f'<circle cx="{x + r}" cy="{y + r}" r="{r + 5}" fill="none" stroke="{c["accent"]}" stroke-width="2"/>')


LABEL = ("Luishiño Pericena Choque, Cybersecurity Specialist y Application Security. "
         + "; ".join(f"{k}: {v}" for k, v, _ in NEOFETCH))


def profile(c):
    """Tarjeta unica para escritorio: avatar, nombre y neofetch."""
    body = avatar(c, 52, 100, 280)
    x, value_x = 390, 562
    body += text(x, 70, "Luishiño Pericena", c["text"], 46, 700)
    body += text(x, 108, "Cybersecurity Specialist · Application Security", c["accent"], 22, 600)
    body += f'<path d="M{x} 132H1150" stroke="{c["border"]}" stroke-width="1.5"/>'
    y = 170
    for key, value, _ in NEOFETCH:
        body += text(x, y, key, c["accent"], 20, 700)
        body += text(value_x, y, value, c["text"], 20)
        y += 34
    return card(c, 1200, 460, LABEL, body)


def profile_mobile(c):
    """Version vertical: letra legible en pantallas angostas."""
    body = avatar(c, 210, 36, 180)
    body += text(300, 280, "Luishiño Pericena", c["text"], 44, 700, 'text-anchor="middle"')
    body += text(300, 320, "Cybersecurity · AppSec", c["accent"], 27, 600, 'text-anchor="middle"')
    body += f'<path d="M36 346H564" stroke="{c["border"]}" stroke-width="1.5"/>'
    y = 388
    for key, value, lines in NEOFETCH:
        body += text(36, y, key, c["accent"], 23, 700)
        for line in lines or [value]:
            y += 32
            body += text(36, y, line, c["text"], 23)
        y += 46
    return card(c, 600, y - 14, LABEL, body)


def bars(c, x, y, width):
    body = text(x, y, "Lenguajes en mis repos", c["text"], 22, 700)
    top = max(n for _, n in LANGUAGES)
    for i, (name, count) in enumerate(LANGUAGES):
        row = y + 40 + i * 30
        size = count * width / top
        body += text(x, row, name, c["muted"], 18)
        body += f'<rect x="{x + 130}" y="{row - 13}" width="{size}" height="14" rx="7" fill="{c["accent"]}"/>'
        body += text(x + 142 + size, row, str(count), c["text"], 17)
    return body


def years(c, x, y):
    body = text(x, y, "Reconocimientos", c["text"], 22, 700)
    for i, (year, count) in enumerate(AWARDS):
        cx = x + 40 + i * 120
        body += f'<circle cx="{cx}" cy="{y + 74}" r="{22 + count * 5}" fill="none" stroke="{c["status"]}" stroke-width="3"/>'
        body += text(cx, y + 83, str(count), c["text"], 26, 700, 'text-anchor="middle"')
        body += text(cx, y + 150, year, c["muted"], 18, extra='text-anchor="middle"')
    return body


STATS_LABEL = ("Repositorios por lenguaje: " + ", ".join(f"{n} {v}" for n, v in LANGUAGES)
               + ". Reconocimientos por año: " + ", ".join(f"{y}: {v}" for y, v in AWARDS))


def stats(c):
    return card(c, 1200, 230, STATS_LABEL, bars(c, 48, 46, 420) + years(c, 780, 46))


def stats_mobile(c):
    return card(c, 600, 440, STATS_LABEL, bars(c, 40, 48, 360) + years(c, 150, 244))


def main():
    drawings = {"profile": profile, "profile-mobile": profile_mobile,
                "stats": stats, "stats-mobile": stats_mobile}
    for theme, colors in THEMES.items():
        for name, draw in drawings.items():
            (ASSETS / f"{name}-{theme}.svg").write_text(draw(colors), encoding="utf-8")


if __name__ == "__main__":
    main()
