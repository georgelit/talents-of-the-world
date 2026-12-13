#!/usr/bin/env python3
"""Генерирует 4 варианта логотипа Talents of the World (SVG) и лист для просмотра."""
import math, pathlib

OUT = pathlib.Path(__file__).parent
NAVY, NAVY2, GOLD, GOLD2, INK = "#13235B", "#1E3A8A", "#E8B730", "#F6D26B", "#0E1A3F"
FONTS = ("@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,600"
         "&amp;family=Montserrat:wght@500;600&amp;display=swap');")
SERIF, SANS = "'Playfair Display', Georgia, serif", "Montserrat, 'Helvetica Neue', Arial, sans-serif"


def star(cx, cy, R, rot=0):
    pts = []
    for i in range(10):
        r = R if i % 2 == 0 else R * 0.40
        a = math.radians(-90 + rot + i * 36)
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    return "M" + " L".join(pts) + " Z"


def ring_stars(cx, cy, rr, size, skip=(), fill=GOLD):
    out = []
    for k in range(12):
        if k in skip:
            continue
        a = math.radians(-90 + k * 30)
        out.append(f'<path d="{star(cx + rr * math.cos(a), cy + rr * math.sin(a), size)}" fill="{fill}"/>')
    return "\n".join(out)


def note(x, y, s=1.0, fill=GOLD):
    """Восьмая нота, головка в (x, y)."""
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{fill}">'
            '<ellipse cx="0" cy="0" rx="10" ry="7" transform="rotate(-22)"/>'
            '<rect x="7.2" y="-44" width="3" height="42"/>'
            '<path d="M10.2,-44 C12,-34 26,-30 22,-12 C21,-20 16,-25 10.2,-27 Z"/></g>')


def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs><style>{FONTS}</style>{defs}</defs>{body}</svg>')


GRAD = (f'<radialGradient id="bg" cx="50%" cy="38%" r="70%"><stop offset="0" stop-color="{NAVY2}"/>'
        f'<stop offset="1" stop-color="{NAVY}"/></radialGradient>')


# A: Классика, обновлённая. Тот же круг, звёзды и дуга, но чистая типографика.
def logo_a():
    c = 210
    arc = f'<path id="arcA" d="M {c-170},{c} A 170,170 0 0 1 {c+170},{c}" fill="none"/>'
    body = f'''
<circle cx="{c}" cy="{c}" r="205" fill="url(#bg)"/>
<circle cx="{c}" cy="{c}" r="194" fill="none" stroke="{GOLD}" stroke-width="2"/>
<text font-family="{SANS}" font-weight="600" font-size="14" letter-spacing="3" fill="{GOLD2}">
 <textPath href="#arcA" startOffset="50%" text-anchor="middle">INTERNATIONAL MUSIC COMPETITION</textPath></text>
{ring_stars(c, c, 128, 11, skip=(0,))}
{note(c - 4, c - 112, 0.62)}
<text x="{c}" y="{c+8}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-weight="600" font-size="52" fill="#fff">Talents</text>
<text x="{c}" y="{c+46}" text-anchor="middle" font-family="{SERIF}" font-weight="600" font-size="27" fill="#fff" letter-spacing="1">of the World</text>
<line x1="{c-46}" y1="{c+66}" x2="{c+46}" y2="{c+66}" stroke="{GOLD}" stroke-width="1.5"/>
'''
    return svg(420, 420, body, GRAD + arc)


# B: Эмблема + надпись в строку (для шапки сайта). Верхняя звезда стала нотой.
def emblem_b(cx, cy, s=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({s})">
<circle cx="0" cy="0" r="100" fill="url(#bg)"/>
{ring_stars(0, 0, 72, 9.5)}
{note(-8, 22, 1.35)}
</g>'''


def logo_b():
    body = f'''{emblem_b(110, 110)}
<text x="232" y="98" font-family="{SERIF}" font-weight="600" font-size="50" fill="{INK}">Talents <tspan font-style="italic" fill="{NAVY2}">of the World</tspan></text>
<rect x="234" y="118" width="54" height="3" fill="{GOLD}"/>
<text x="300" y="126" font-family="{SANS}" font-weight="600" font-size="15.5" letter-spacing="4" fill="{INK}" opacity=".8">INTERNATIONAL MUSIC COMPETITION</text>
'''
    return svg(760, 220, body, GRAD)


# C: Нотный стан проходит через круг звёзд, надпись под эмблемой.
def logo_c():
    c, cy = 200, 160
    clip = f'<clipPath id="cc"><circle cx="{c}" cy="{cy}" r="138"/></clipPath>'
    staff = "".join(
        f'<path d="M {c-140},{cy-16+i*8} C {c-60},{cy-46+i*8} {c+50},{cy+20+i*8} {c+140},{cy-14+i*8}" '
        f'fill="none" stroke="{GOLD}" stroke-width="1.6" opacity="{0.55 + i*0.08:.2f}"/>' for i in range(5))
    body = f'''
<circle cx="{c}" cy="{cy}" r="150" fill="url(#bg)"/>
<g clip-path="url(#cc)">{staff}</g>
{note(c-52, cy+2, 0.9)}{note(c+8, cy-6, 0.9)}{note(c+62, cy-2, 0.9)}
{ring_stars(c, cy, 118, 10, skip=(3, 9))}
<text x="{c}" y="358" text-anchor="middle" font-family="{SERIF}" font-weight="600" font-size="44" fill="{INK}">Talents <tspan font-style="italic" fill="{NAVY2}">of the World</tspan></text>
<text x="{c}" y="392" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="13.5" letter-spacing="4.5" fill="{INK}" opacity=".75">INTERNATIONAL MUSIC COMPETITION</text>
'''
    return svg(400, 410, body, GRAD + clip)


# D: Светлый минимализм. Кольцо звёзд контуром, акцент Украина–Польша.
def logo_d():
    c = 200
    stars = []
    for k in range(12):
        a = math.radians(-90 + k * 30)
        stars.append(f'<path d="{star(c + 150*math.cos(a), c + 150*math.sin(a), 13)}" fill="{GOLD if k % 3 == 0 else "none"}" stroke="{GOLD}" stroke-width="2" stroke-linejoin="round"/>')
    body = f'''
<rect width="400" height="400" fill="#fff"/>
{''.join(stars)}
<text x="{c}" y="{c-50}" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="12.5" letter-spacing="3.6" fill="{INK}" opacity=".7">INTERNATIONAL MUSIC</text>
<text x="{c}" y="{c-32}" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="12.5" letter-spacing="3.6" fill="{INK}" opacity=".7">COMPETITION</text>
<text x="{c}" y="{c+40}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-weight="600" font-size="58" fill="{NAVY}">Talents</text>
<text x="{c}" y="{c+74}" text-anchor="middle" font-family="{SERIF}" font-weight="600" font-size="24" fill="{NAVY}" letter-spacing="1">of the World</text>
<g transform="translate({c-40},{c+92})">
 <rect width="20" height="4" fill="#0057B7"/><rect y="4" width="20" height="4" fill="#FFD700"/>
 <rect x="60" width="20" height="4" fill="#fff" stroke="#ccc" stroke-width=".5"/><rect x="60" y="4" width="20" height="4" fill="#DC143C"/>
 <rect x="26" y="3" width="28" height="2" fill="{GOLD}"/>
</g>
'''
    return svg(400, 400, body)


VARIANTS = [
    ("A", "Классика, обновлённая", logo_a,
     "Тот же синий круг, звёзды и надпись дугой, как сейчас. Шрифты современные и читаются, верхняя звезда стала нотой."),
    ("B", "Эмблема + надпись в строку", logo_b,
     "Для шапки сайта и бланков: круг звёзд с нотой в центре, справа название. Хорошо смотрится в узкой полосе."),
    ("C", "Нотный стан", logo_c,
     "Через круг звёзд проходит нотный стан с тремя нотами, название под эмблемой. Больше музыки, меньше «флага ЕС»."),
    ("D", "Светлый минимализм", logo_d,
     "Без тёмного круга: кольцо звёзд, синий текст и маленький акцент цветов Украины и Польши (Одеса и Санок)."),
]

if __name__ == "__main__":
    cards = []
    for key, title, fn, desc in VARIANTS:
        s = fn()
        (OUT / f"logo_{key}.svg").write_text(s, encoding="utf-8")
        cards.append(f'<div class="card"><div class="img">{s}</div>'
                     f'<h2>{key}. {title}</h2><p>{desc}</p></div>')
    html = f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Talents of the World: логотипы</title><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,600&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>body{{font-family:-apple-system,Helvetica,sans-serif;background:#eef0f5;margin:0;padding:28px;color:#1b2340}}
h1{{font-size:22px;margin:0 0 18px}}.grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}}
.card{{background:#fff;border-radius:14px;padding:20px;box-shadow:0 2px 10px rgba(0,0,0,.06)}}
.img{{height:300px;display:flex;align-items:center;justify-content:center}}.img svg{{max-height:290px;max-width:100%;height:auto}}
h2{{font-size:17px;margin:14px 0 6px}}p{{margin:0;font-size:14px;line-height:1.45;color:#444}}
.old{{display:flex;gap:16px;align-items:center;margin-bottom:22px}}.old img{{height:120px;border-radius:8px}}</style></head>
<body><h1>Talents of the World: варианты логотипа</h1>
<div class="old"><img src="old_logo_hero.png"><span>Сейчас на сайте</span></div>
<div class="grid">{"".join(cards)}</div></body></html>'''
    (OUT / "logo_varianty.html").write_text(html, encoding="utf-8")
    print("ok")
