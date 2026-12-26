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


def card(c, width, height, label, body, title="pericena@github: ~"):
    """Ventana de terminal: borde, barra de titulo y contenido."""
    dots = "".join(f'<circle cx="{x}" cy="24" r="6" fill="{color}"/>'
                   for x, color in ((26, "#FF5F57"), (46, "#FEBC2E"), (66, "#28C840")))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}" font-family="{FONT}">'
            f'<title>{escape(label)}</title>'
            f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" '
            f'fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="2"/>'
            f'<path d="M1 48V15Q1 1 15 1H{width - 15}Q{width - 1} 1 {width - 1} 15V48Z" fill="{c["panel"]}"/>'
            f'<path d="M1 48H{width - 1}" stroke="{c["border"]}" stroke-width="1.5"/>{dots}'
            f'{text(width / 2, 30, title, c["muted"], 16, extra=chr(32) + "text-anchor=" + chr(34) + "middle" + chr(34))}'
            f'{body}</svg>\n')


def typing(c, x, y, size, phrases, seconds=3.5):
    """Frases que se escriben y borran en bucle, con cursor (animacion SMIL)."""
    total = seconds * len(phrases)
    out, times, positions = "", [0.0], [x]
    for i, phrase in enumerate(phrases):
        width = round(len(phrase) * size * 0.6)
        start, slot = i / len(phrases), 1 / len(phrases)
        marks = [start, start + slot * 0.35, start + slot * 0.82, start + slot * 0.97]
        keys, values = [0.0], [0]
        for t, v in zip(marks, (0, width, width, 0)):
            if t > keys[-1]:
                keys.append(t)
                values.append(v)
        keys.append(1.0)
        values.append(0)
        times += marks
        positions += [x, x + width, x + width, x]
        out += (f'<clipPath id="type{i}"><rect x="{x}" y="{y - size}" height="{size * 1.4}" width="{width if i == 0 else 0}">'
                f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
                f'values="{";".join(map(str, values))}" keyTimes="{";".join(f"{k:.4f}" for k in keys)}"/></rect></clipPath>'
                + text(x, y, phrase, c["accent"], size, 700,
                       f'clip-path="url(#type{i})" textLength="{width}" lengthAdjust="spacingAndGlyphs"'))
    keys, values = [], []
    for t, v in zip(times + [1.0], positions + [x]):
        if not keys or t > keys[-1]:
            keys.append(t)
            values.append(v)
    out += (f'<rect x="{x}" y="{y - size + 3}" width="{size * 0.5}" height="{size + 2}" fill="{c["accent"]}">'
            f'<animate attributeName="x" dur="{total}s" repeatCount="indefinite" '
            f'values="{";".join(map(str, values))}" keyTimes="{";".join(f"{k:.4f}" for k in keys)}"/>'
            f'<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" calcMode="discrete" values="1;0"/></rect>')
    return out


def avatar(c, x, y, size):
    data = base64.b64encode((ASSETS / "avatar.png").read_bytes()).decode()
    r = size / 2
    return (f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/png;base64,{data}"/>'
            f'<circle cx="{x + r}" cy="{y + r}" r="{r + 5}" fill="none" stroke="{c["accent"]}" stroke-width="2"/>')


LABEL = ("Luishiño Pericena Choque, Cybersecurity Specialist y Application Security. "
         + "; ".join(f"{k}: {v}" for k, v, _ in NEOFETCH))


ROLES = ["Cybersecurity Specialist · Application Security", "Defensive Security · SOC · GRC",
         "Cloud Security · DevSecOps", "Stellar & Web3 Builder"]
ROLES_MOBILE = ["Cybersecurity · AppSec", "Defensive Security · SOC", "Cloud Security · DevSecOps",
                "Stellar & Web3 Builder"]

# Valores cortos para que la tarjeta del celular no quede alta
NEOFETCH_MOBILE = [("OS", "Debian Linux · zsh"), ("pronouns", "he | him"), ("Location", "Santa Cruz, Bolivia"),
                   ("Focus", "Defense · Cloud · DevSecOps"), ("Stack", "Flask, Laravel, React, Astro"),
                   ("Code", "Python, JS, Bash, Java, SQL"), ("Learning", "Cloud Arch, SecOps")]


def profile(c):
    """Tarjeta de escritorio: avatar, nombre, rol que rota y neofetch."""
    body = avatar(c, 42, 110, 220)
    x, value_x = 310, 470
    body += text(x, 98, "Luishiño Pericena", c["text"], 38, 700)
    body += typing(c, x, 134, 22, ROLES)
    body += f'<path d="M{x} 152H1160" stroke="{c["border"]}" stroke-width="1.5"/>'
    y = 182
    for key, value, _ in NEOFETCH:
        body += text(x, y, key, c["accent"], 18, 700)
        body += text(value_x, y, value, c["text"], 18)
        y += 26
    return card(c, 1200, 390, LABEL, body, "pericena@github: ~ — neofetch")


def profile_mobile(c):
    body = avatar(c, 34, 72, 104)
    body += text(166, 120, "Luishiño Pericena", c["text"], 36, 700)
    body += text(166, 156, "$ neofetch", c["muted"], 22)
    body += typing(c, 30, 222, 24, ROLES_MOBILE)
    body += f'<path d="M30 244H570" stroke="{c["border"]}" stroke-width="1.5"/>'
    y = 280
    for key, value in NEOFETCH_MOBILE:
        body += text(30, y, key, c["accent"], 21, 700)
        body += text(176, y, value, c["text"], 21)
        y += 33
    return card(c, 600, y + 4, LABEL, body, "pericena@github: ~")


def bars(c, x, y, width, step=28):
    body = ""
    top = max(n for _, n in LANGUAGES)
    for i, (name, count) in enumerate(LANGUAGES):
        row = y + i * step
        size = round(count * width / top)
        body += text(x, row, name, c["muted"], 19)
        body += (f'<rect x="{x + 140}" y="{row - 13}" width="{size}" height="14" rx="3" fill="{c["accent"]}">'
                 f'<animate attributeName="width" from="0" to="{size}" dur="1.4s" fill="freeze"/></rect>')
        body += text(x + 152 + size, row, str(count), c["text"], 18)
    return body


def years(c, x, y, step=28):
    body = ""
    for i, (year, count) in enumerate(AWARDS):
        row = y + i * step
        body += text(x, row, year, c["muted"], 19)
        for n in range(count):
            body += f'<rect x="{x + 70 + n * 30}" y="{row - 15}" width="22" height="18" rx="3" fill="{c["status"]}"/>'
        body += text(x + 80 + count * 30, row, str(count), c["text"], 18)
    return body


STATS_LABEL = ("Repositorios por lenguaje: " + ", ".join(f"{n} {v}" for n, v in LANGUAGES)
               + ". Reconocimientos por año: " + ", ".join(f"{y}: {v}" for y, v in AWARDS))


def stats(c):
    body = text(40, 84, "$ ./stats.sh --languages", c["status"], 19, 700) + bars(c, 40, 120, 380)
    body += text(760, 84, "$ ./stats.sh --awards", c["status"], 19, 700) + years(c, 760, 120)
    body += f'<path d="M720 66V236" stroke="{c["border"]}" stroke-width="1.5"/>'
    return card(c, 1200, 252, STATS_LABEL, body, "pericena@github: ~/stats")


def stats_mobile(c):
    body = text(30, 84, "$ ./stats.sh --languages", c["status"], 21, 700) + bars(c, 30, 118, 320)
    body += text(30, 278, "$ ./stats.sh --awards", c["status"], 21, 700) + years(c, 30, 312)
    return card(c, 600, 390, STATS_LABEL, body, "pericena@github: ~/stats")


def main():
    drawings = {"profile": profile, "profile-mobile": profile_mobile,
                "stats": stats, "stats-mobile": stats_mobile}
    for theme, colors in THEMES.items():
        for name, draw in drawings.items():
            (ASSETS / f"{name}-{theme}.svg").write_text(draw(colors), encoding="utf-8")


if __name__ == "__main__":
    main()
