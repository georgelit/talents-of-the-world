#!/usr/bin/env python3
"""Три варианта главной страницы Talents of the World (прототипы, статический HTML).
Тексты взяты с действующего сайта talentsoftheworld.net (Положення, Контакти)."""
import math, pathlib

OUT = pathlib.Path(__file__).parent
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,600'
         '&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">')


# ---------- логотип D (светлый минимализм), цвета настраиваются ----------
def _star(cx, cy, R):
    p = []
    for i in range(10):
        r = R if i % 2 == 0 else R * 0.40
        a = math.radians(-90 + i * 36)
        p.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    return "M" + " L".join(p) + " Z"


def logo_d(text="#13235B", gold="#E8B730", sub=None, size=260, flags=True):
    sub = sub or text
    c = 200
    stars = "".join(
        f'<path d="{_star(c + 150*math.cos(math.radians(-90+k*30)), c + 150*math.sin(math.radians(-90+k*30)), 13)}" '
        f'fill="{gold if k % 3 == 0 else "none"}" stroke="{gold}" stroke-width="2" stroke-linejoin="round"/>'
        for k in range(12))
    fl = (f'<g transform="translate({c-40},{c+92})"><rect width="20" height="4" fill="#0057B7"/>'
          f'<rect y="4" width="20" height="4" fill="#FFD700"/><rect x="60" width="20" height="4" fill="#fff"/>'
          f'<rect x="60" y="4" width="20" height="4" fill="#DC143C"/><rect x="26" y="3" width="28" height="2" fill="{gold}"/></g>'
          if flags else "")
    return f'''<svg class="logo" viewBox="0 0 400 400" width="{size}" height="{size}" role="img" aria-label="Talents of the World">
{stars}
<text x="{c}" y="{c-50}" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="600" font-size="12.5" letter-spacing="3.6" fill="{sub}" opacity=".75">INTERNATIONAL MUSIC</text>
<text x="{c}" y="{c-32}" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="600" font-size="12.5" letter-spacing="3.6" fill="{sub}" opacity=".75">COMPETITION</text>
<text x="{c}" y="{c+40}" text-anchor="middle" font-family="'Playfair Display',serif" font-style="italic" font-weight="600" font-size="58" fill="{text}">Talents</text>
<text x="{c}" y="{c+74}" text-anchor="middle" font-family="'Playfair Display',serif" font-weight="600" font-size="24" letter-spacing="1" fill="{text}">of the World</text>
{fl}</svg>'''


def mini_logo(gold="#E8B730", size=44):
    c = 50
    s = "".join(f'<path d="{_star(c + 40*math.cos(math.radians(-90+k*30)), c + 40*math.sin(math.radians(-90+k*30)), 5.2)}" fill="{gold}"/>' for k in range(12))
    return f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true">{s}<text x="50" y="62" text-anchor="middle" font-family="\'Playfair Display\',serif" font-style="italic" font-weight="600" font-size="34" fill="{gold}">T</text></svg>'


# ---------- контент (с действующего сайта) ----------
NAV = ["Про конкурс", "Номінації", "Положення", "Результати", "Галерея", "Контакти"]
EDITION = "VIII Міжнародний музичний конкурс"
DATES, PLACE, DEADLINE = "6–9 травня 2026", "Санок, Польща", "Заявки до 15 квітня"
ABOUT = ("Конкурс проходить у рамках проєкту «Міжнародна творча майстерня»: майстер-класи, творчі зустрічі, "
         "відкриті уроки та круглі столи для учнів, студентів і викладачів мистецьких шкіл. Мета: підтримка юних "
         "виконавців, співпраця мистецьких шкіл різних країн та популяризація класичних і сучасних композиторів.")
FACTS = [("3 тури", "І тур дистанційно, ІІ та ІІІ тур наживо, можлива участь online"),
         ("7 номінацій", "соло та інструментальні ансамблі"),
         ("від 7 до 20+", "вікові категорії від дебюту до дорослих виконавців"),
         ("щороку", "Одеса та Санок, Україна і Польща")]
NOMS = [("Фортепіано", "соло"), ("Струнно-смичкові", "скрипка, альт, віолончель, контрабас"),
        ("Баян, акордеон", "соло"), ("Струнно-щипкові", "академічні інструменти, бандура"),
        ("Етноінструменти", "цимбали, най, сопілка, окарина"), ("Духові та ударні", "соло"),
        ("Ансамблі", "академічний напрям та етно")]
STEPS = [("Заявка", "Заповніть заявку на сайті до 15 квітня та додайте програму."),
         ("І тур", "Дистанційно: журі оцінює подані записи."),
         ("ІІ та ІІІ тур", "Наживо в Санку, можлива участь online. Кращі учасники змагаються за Гран-прі.")]
ORGS = ["Одеська школа мистецтв №4", "Fundacja Inicjatywy Artystyczne «UNISSON», Польща",
        "Państwowa Szkoła Muzyczna I i II stopnia im. Wandy Kossakowej, Sanok"]
CONTACT = ["Мистецька школа №4", "вул. Праведників Світу, 63, Одеса, 65006", "talentsoftheworld@ukr.net",
           "+380 (48) 720-08-84", "+380 (48) 720-00-37"]


def page(title, css, body):
    return f'''<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>{FONTS}
<style>*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0}}a{{color:inherit}}
img,svg{{max-width:100%}}.wrap{{max-width:1160px;margin:0 auto;padding:0 24px}}
.burger{{display:none}}@media(max-width:860px){{nav .links{{display:none}}.burger{{display:block}}}}
{css}</style></head><body>{body}
<div class="proto">Прототип для обговорення · тексти з поточного сайту · фото будуть справжні</div>
<style>.proto{{position:fixed;bottom:12px;left:50%;transform:translateX(-50%);background:rgba(0,0,0,.72);color:#fff;
font:500 12px Montserrat,sans-serif;padding:7px 14px;border-radius:20px;z-index:99;white-space:nowrap}}</style></body></html>'''


def nav_html(cls=""):
    links = "".join(f'<a href="#">{n}</a>' for n in NAV)
    return links


def photo(label, cls="ph"):
    return f'<div class="{cls}"><span>📷 {label}</span></div>'


# ---------- Вариант 1: Класичний (белый, синий, золото) ----------
def v1():
    css = '''body{font-family:Montserrat,sans-serif;color:#1b2340;background:#fff}
h1,h2,h3{font-family:'Playfair Display',serif;color:#13235B;margin:0}
header{border-bottom:1px solid #eceff6;position:sticky;top:0;background:rgba(255,255,255,.96);backdrop-filter:blur(6px);z-index:10}
header .wrap{display:flex;align-items:center;gap:22px;height:74px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:'Playfair Display',serif;font-weight:600;font-size:19px;color:#13235B}
nav{flex:1;display:flex;justify-content:flex-end;align-items:center;gap:20px}.links a{text-decoration:none;font-size:14px;font-weight:500;margin-left:20px}
.links a:hover{color:#b8860b}.lang{font-size:12px;font-weight:600;color:#7a819a}.lang b{color:#13235B}
.btn{display:inline-block;background:#13235B;color:#fff;text-decoration:none;padding:13px 24px;border-radius:40px;font-weight:600;font-size:14px}
.btn.gold{background:#E8B730;color:#13235B}.btn.line{background:none;border:1.5px solid #13235B;color:#13235B}
.hero{padding:70px 0 60px;background:linear-gradient(180deg,#f7f8fc,#fff)}.hero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}
.kicker{color:#b8860b;font-weight:600;letter-spacing:3px;font-size:12px;text-transform:uppercase}
.hero h1{font-size:54px;line-height:1.08;margin:14px 0 18px}.hero h1 i{color:#1E3A8A}
.meta{display:flex;gap:26px;flex-wrap:wrap;margin:0 0 30px;font-weight:600}.meta span{display:flex;gap:8px;align-items:center}
.meta em{font-style:normal;color:#b8860b}.hero .cta{display:flex;gap:12px;flex-wrap:wrap}.hero .logo{justify-self:center;width:100%;max-width:400px;height:auto}
section{padding:70px 0}.sec-h{text-align:center;margin-bottom:40px}.sec-h h2{font-size:38px}.sec-h p{color:#5b6383;max-width:680px;margin:12px auto 0;line-height:1.6}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.fact{border:1px solid #eceff6;border-radius:16px;padding:24px}
.fact b{display:block;font-family:'Playfair Display',serif;font-size:28px;color:#13235B;margin-bottom:6px}.fact span{color:#5b6383;font-size:14px;line-height:1.5}
.noms{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.nom{background:#f7f8fc;border-radius:16px;padding:22px;border-top:3px solid #E8B730}
.nom h3{font-size:20px;margin-bottom:6px}.nom p{margin:0;color:#5b6383;font-size:14px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;counter-reset:s}.step{padding:26px;border-radius:16px;background:#13235B;color:#dfe5ff}
.step:before{counter-increment:s;content:counter(s);display:inline-flex;width:38px;height:38px;border-radius:50%;background:#E8B730;color:#13235B;font-weight:700;align-items:center;justify-content:center;margin-bottom:14px}
.step h3{color:#fff;font-size:22px;margin-bottom:8px}.step p{margin:0;line-height:1.55;font-size:14.5px}
.gal{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:180px 180px;gap:14px}.gal .ph:first-child{grid-row:span 2}
.ph{background:repeating-linear-gradient(45deg,#eef1f8,#eef1f8 12px,#f6f8fc 12px,#f6f8fc 24px);border-radius:14px;display:flex;align-items:center;justify-content:center;color:#8a91ab;font-size:13px}
.orgs{display:flex;gap:16px;justify-content:center;flex-wrap:wrap}.orgs div{border:1px solid #eceff6;border-radius:12px;padding:16px 20px;font-weight:500;font-size:14px;max-width:340px;text-align:center}
footer{background:#0E1A3F;color:#c7cde6;padding:50px 0 70px}footer .wrap{display:grid;grid-template-columns:1fr 1fr 1fr;gap:30px}footer h3{color:#fff;font-size:18px;margin-bottom:12px}footer p{margin:4px 0;font-size:14px}
@media(max-width:860px){.hero .wrap,.facts,.noms,.steps,footer .wrap{grid-template-columns:1fr}.hero h1{font-size:38px}.gal{grid-template-columns:1fr 1fr}.hero .logo{max-width:260px;grid-row:1}}'''
    body = f'''<header><div class="wrap"><a class="brand" href="#">{mini_logo("#E8B730", 40)}Talents of the World</a>
<nav><div class="links">{nav_html()}</div><span class="lang"><b>UK</b> · EN · PL</span><a class="btn gold" href="#">Подати заявку</a></nav></div></header>
<div class="hero"><div class="wrap"><div><div class="kicker">{EDITION}</div>
<h1>Talents <i>of the World</i></h1>
<div class="meta"><span><em>📅</em>{DATES}</span><span><em>📍</em>{PLACE}</span><span><em>✍️</em>{DEADLINE}</span></div>
<div class="cta"><a class="btn" href="#">Подати заявку</a><a class="btn line" href="#">Положення конкурсу</a></div></div>
{logo_d(size=400)}</div></div>
<section><div class="wrap"><div class="sec-h"><h2>Про конкурс</h2><p>{ABOUT}</p></div>
<div class="facts">{"".join(f'<div class="fact"><b>{a}</b><span>{b}</span></div>' for a,b in FACTS)}</div></div></section>
<section style="background:#fbfbfd"><div class="wrap"><div class="sec-h"><h2>Номінації</h2><p>Вікові категорії від дебюту (до 7 років) до V категорії (20 років і старші). Усі твори виконуються напам'ять.</p></div>
<div class="noms">{"".join(f'<div class="nom"><h3>{a}</h3><p>{b}</p></div>' for a,b in NOMS)}<div class="nom" style="background:#13235B;border-top-color:#E8B730"><h3 style="color:#fff">Положення</h3><p style="color:#c7cde6">Репертуар і вимоги по кожній номінації →</p></div></div></div></section>
<section><div class="wrap"><div class="sec-h"><h2>Як взяти участь</h2></div>
<div class="steps">{"".join(f'<div class="step"><h3>{a}</h3><p>{b}</p></div>' for a,b in STEPS)}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-h"><h2>Галерея</h2><p>Фото та відео з попередніх конкурсів.</p></div>
<div class="gal">{photo("Концерт переможців")}{photo("Майстер-клас")}{photo("Учасники")}{photo("Журі")}{photo("Санок")}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-h"><h2>Засновники та організатори</h2></div>
<div class="orgs">{"".join(f'<div>{o}</div>' for o in ORGS)}</div></div></section>
<footer><div class="wrap"><div>{logo_d("#fff", "#E8B730", "#c7cde6", 150)}</div>
<div><h3>Контакти</h3>{"".join(f'<p>{x}</p>' for x in CONTACT)}</div>
<div><h3>Розділи</h3>{"".join(f'<p><a href="#" style="text-decoration:none">{n}</a></p>' for n in NAV)}</div></div></footer>'''
    return page("Talents of the World · Варіант 1 · Класичний", css, body)


# ---------- Вариант 2: Концертний (тёмный синий, золото) ----------
def v2():
    css = '''body{font-family:Montserrat,sans-serif;color:#d9def0;background:#0B1433}
h1,h2,h3{font-family:'Playfair Display',serif;color:#fff;margin:0;font-weight:600}
header{position:absolute;top:0;left:0;right:0;z-index:10}header .wrap{display:flex;align-items:center;height:84px;gap:20px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:'Playfair Display',serif;font-size:19px;color:#fff}
nav{flex:1;display:flex;justify-content:flex-end;align-items:center;gap:18px}.links a{text-decoration:none;font-size:13px;letter-spacing:1.5px;text-transform:uppercase;margin-left:22px;color:#c5cbe4}
.links a:hover{color:#E8B730}.lang{font-size:12px;color:#8e96b8}.lang b{color:#E8B730}
.btn{display:inline-block;border:1px solid #E8B730;color:#E8B730;text-decoration:none;padding:13px 26px;font-size:13px;letter-spacing:2px;text-transform:uppercase;font-weight:600}
.btn.fill{background:#E8B730;color:#0B1433}
.hero{min-height:780px;display:flex;align-items:center;justify-content:center;text-align:center;position:relative;overflow:hidden;
background:radial-gradient(ellipse at 50% 30%,#1E3A8A 0%,#0B1433 65%)}
.hero:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,transparent 0 46px,rgba(232,183,48,.07) 46px 47px);mask:linear-gradient(transparent,#000 40%,#000 60%,transparent)}
.hero .in{position:relative;padding:110px 20px 60px}.hero .logo{width:300px;height:auto}
.hero h1{font-size:20px;letter-spacing:5px;text-transform:uppercase;font-family:Montserrat,sans-serif;font-weight:600;color:#E8B730;margin:18px 0 10px}
.hero .date{font-family:'Playfair Display',serif;font-size:44px;color:#fff;margin-bottom:6px}.hero .place{font-size:16px;letter-spacing:2px;color:#aab2d4;margin-bottom:32px}
.hero .cta{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
section{padding:90px 0;border-top:1px solid rgba(232,183,48,.15)}.sec-h{display:flex;align-items:baseline;gap:18px;margin-bottom:40px}
.sec-h .n{font-family:'Playfair Display',serif;color:#E8B730;font-size:20px}.sec-h h2{font-size:42px}
.about{display:grid;grid-template-columns:1.2fr 1fr;gap:50px;align-items:center}.about p{font-size:18px;line-height:1.75;margin:0}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:rgba(232,183,48,.25)}.fact{background:#0B1433;padding:26px}
.fact b{display:block;font-family:'Playfair Display',serif;color:#E8B730;font-size:30px;margin-bottom:6px}.fact span{font-size:14px;color:#aab2d4;line-height:1.5}
.noms{columns:2;column-gap:60px}.nom{break-inside:avoid;display:flex;justify-content:space-between;gap:20px;padding:18px 0;border-bottom:1px solid rgba(255,255,255,.08)}
.nom h3{font-size:24px}.nom p{margin:0;color:#8e96b8;font-size:14px;text-align:right}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}.step{border-left:2px solid #E8B730;padding-left:22px}.step .k{font-family:'Playfair Display',serif;font-style:italic;color:#E8B730;font-size:46px;line-height:1}
.step h3{font-size:24px;margin:10px 0}.step p{margin:0;line-height:1.6;color:#aab2d4}
.gal{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.gal .ph{aspect-ratio:3/4}.gal .ph:nth-child(2n){aspect-ratio:3/4;margin-top:40px}
.ph{background:linear-gradient(160deg,#1a2a63,#0f1b45);display:flex;align-items:center;justify-content:center;color:#6c76a3;font-size:13px}
footer{padding:60px 0 80px;text-align:center;border-top:1px solid rgba(232,183,48,.15)}footer p{margin:5px 0;color:#8e96b8;font-size:14px}footer .orgs{margin-top:26px;font-size:13px;color:#6c76a3}
@media(max-width:860px){.about,.steps,.facts{grid-template-columns:1fr}.noms{columns:1}.gal{grid-template-columns:1fr 1fr}.hero .date{font-size:32px}.sec-h h2{font-size:32px}}'''
    body = f'''<header><div class="wrap"><a class="brand" href="#">{mini_logo("#E8B730", 40)}</a>
<nav><div class="links">{nav_html()}</div><span class="lang"><b>UK</b> · EN · PL</span></nav></div></header>
<div class="hero"><div class="in">{logo_d("#fff", "#E8B730", "#c5cbe4", 300)}
<h1>{EDITION}</h1><div class="date">{DATES}</div><div class="place">{PLACE.upper()} · {DEADLINE.upper()}</div>
<div class="cta"><a class="btn fill" href="#">Подати заявку</a><a class="btn" href="#">Положення</a></div></div></div>
<section><div class="wrap"><div class="sec-h"><span class="n">I</span><h2>Про конкурс</h2></div>
<div class="about"><p>{ABOUT}</p><div class="facts">{"".join(f'<div class="fact"><b>{a}</b><span>{b}</span></div>' for a,b in FACTS)}</div></div></div></section>
<section><div class="wrap"><div class="sec-h"><span class="n">II</span><h2>Номінації</h2></div>
<div class="noms">{"".join(f'<div class="nom"><h3>{a}</h3><p>{b}</p></div>' for a,b in NOMS)}</div></div></section>
<section><div class="wrap"><div class="sec-h"><span class="n">III</span><h2>Як взяти участь</h2></div>
<div class="steps">{"".join(f'<div class="step"><div class="k">0{i+1}</div><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(STEPS))}</div></div></section>
<section><div class="wrap"><div class="sec-h"><span class="n">IV</span><h2>Галерея</h2></div>
<div class="gal">{photo("Концерт")}{photo("Учасники")}{photo("Журі")}{photo("Санок")}</div></div></section>
<footer><div class="wrap">{mini_logo("#E8B730", 56)}<p style="color:#fff;font-family:'Playfair Display',serif;font-size:20px;margin:12px 0">Talents of the World</p>
{"".join(f'<p>{x}</p>' for x in CONTACT)}<div class="orgs">{" · ".join(ORGS)}</div></div></footer>'''
    return page("Talents of the World · Варіант 2 · Концертний", css, body)


# ---------- Вариант 3: Світлий, Одеса и Санок (светлый, карточки, акценты UA/PL) ----------
def v3():
    css = '''body{font-family:Montserrat,sans-serif;color:#1d2545;background:#F6F4EE}
h1,h2,h3{font-family:'Playfair Display',serif;margin:0;color:#13235B}
.stripe{height:6px;background:linear-gradient(90deg,#0057B7 0 25%,#FFD700 25% 50%,#fff 50% 75%,#DC143C 75%)}
header .wrap{display:flex;align-items:center;height:78px;gap:20px}.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:700;color:#13235B}
nav{flex:1;display:flex;justify-content:flex-end;align-items:center;gap:16px}.links{background:#fff;border-radius:40px;padding:8px 10px}.links a{text-decoration:none;font-size:13.5px;font-weight:500;padding:8px 14px;border-radius:30px}
.links a:first-child{background:#13235B;color:#fff}.lang{font-size:12px;font-weight:600;background:#fff;border-radius:30px;padding:10px 14px}
.btn{display:inline-block;background:#13235B;color:#fff;text-decoration:none;padding:14px 26px;border-radius:14px;font-weight:600;font-size:14.5px}.btn.gold{background:#E8B730;color:#13235B}
.hero{padding:30px 0 50px}.hero .grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.card{background:#fff;border-radius:26px;padding:34px}.hero .main{grid-row:span 2;display:flex;flex-direction:column;justify-content:space-between;min-height:470px}
.hero h1{font-size:50px;line-height:1.08;margin:10px 0 16px}.hero h1 i{color:#E8B730}.pill{display:inline-block;background:#FFF5D6;color:#8a6400;font-weight:600;font-size:12.5px;padding:7px 12px;border-radius:20px}
.hero .lg{display:flex;align-items:center;justify-content:center;background:#13235B;border-radius:26px}.hero .lg .logo{width:280px;height:auto}
.date{display:grid;grid-template-columns:1fr 1fr;gap:20px}.date .card{padding:24px}.date b{display:block;font-family:'Playfair Display',serif;font-size:26px;color:#13235B}.date span{font-size:13.5px;color:#6a7190}
section{padding:40px 0}.sec-h{display:flex;justify-content:space-between;align-items:end;margin-bottom:22px}.sec-h h2{font-size:38px}.sec-h a{font-weight:600;font-size:14px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.facts .card{padding:24px}.facts b{font-family:'Playfair Display',serif;font-size:28px;color:#13235B;display:block}.facts span{font-size:13.5px;color:#6a7190;line-height:1.5}
.noms{display:flex;flex-wrap:wrap;gap:12px}.nom{background:#fff;border-radius:18px;padding:16px 20px;display:flex;gap:12px;align-items:center}
.nom .ic{width:42px;height:42px;border-radius:12px;background:#EEF2FF;display:flex;align-items:center;justify-content:center;font-size:20px}.nom h3{font-size:18px}.nom p{margin:2px 0 0;font-size:12.5px;color:#6a7190}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.steps .card h3{font-size:22px;margin:10px 0 8px}.steps .card p{margin:0;color:#4d5578;line-height:1.55;font-size:14.5px}.steps .n{font-weight:700;color:#E8B730}
.gal{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.ph{height:220px;border-radius:22px;background:#e9e6dc;display:flex;align-items:center;justify-content:center;color:#8d8a7d;font-size:13px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}.two ul{margin:12px 0 0;padding-left:18px;line-height:1.9}
footer{padding:30px 0 80px;text-align:center;font-size:13px;color:#6a7190}
@media(max-width:860px){.hero .grid,.facts,.steps,.gal,.two{grid-template-columns:1fr}.hero h1{font-size:36px}.hero .main{min-height:0}}'''
    icons = ["🎹", "🎻", "🪗", "🎸", "🪈", "🎺", "🎼"]
    body = f'''<div class="stripe"></div><header><div class="wrap"><a class="brand" href="#">{mini_logo("#E8B730", 40)}Talents of the World</a>
<nav><div class="links">{"".join(f'<a href="#">{n}</a>' for n in ["Головна"] + NAV)}</div><span class="lang">UK · EN · PL</span></nav></div></header>
<div class="hero"><div class="wrap grid"><div class="card main"><div><span class="pill">{EDITION}</span>
<h1>Talents <i>of the World</i></h1><p style="font-size:17px;line-height:1.6;color:#4d5578;margin:0">Міжнародний конкурс юних музикантів у рамках проєкту «Міжнародна творча майстерня». Одеса і Санок, Україна і Польща.</p></div>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn gold" href="#">Подати заявку</a><a class="btn" href="#">Положення</a></div></div>
<div class="lg">{logo_d("#fff", "#E8B730", "#c5cbe4", 280)}</div>
<div class="date"><div class="card"><span>Дати</span><b>{DATES}</b></div><div class="card"><span>Місце</span><b>{PLACE}</b></div></div></div></div>
<section><div class="wrap"><div class="facts">{"".join(f'<div class="card"><b>{a}</b><span>{b}</span></div>' for a,b in FACTS)}</div></div></section>
<section><div class="wrap"><div class="sec-h"><h2>Номінації</h2><a href="#">Вимоги до програми →</a></div>
<div class="noms">{"".join(f'<div class="nom"><div class="ic">{icons[i]}</div><div><h3>{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate(NOMS))}</div></div></section>
<section><div class="wrap"><div class="sec-h"><h2>Як взяти участь</h2><span class="pill">{DEADLINE}</span></div>
<div class="steps">{"".join(f'<div class="card"><span class="n">Крок {i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(STEPS))}</div></div></section>
<section><div class="wrap"><div class="sec-h"><h2>Галерея</h2><a href="#">Усі фото та відео →</a></div>
<div class="gal">{photo("Концерт")}{photo("Учасники")}{photo("Майстер-клас")}</div></div></section>
<section><div class="wrap two"><div class="card"><h3>Засновники</h3><ul>{"".join(f'<li>{o}</li>' for o in ORGS)}</ul></div>
<div class="card"><h3>Контакти</h3><ul style="list-style:none;padding:0">{"".join(f'<li>{x}</li>' for x in CONTACT)}</ul></div></div></section>
<footer>© Talents of the World · Міжнародна творча майстерня</footer>'''
    return page("Talents of the World · Варіант 3 · Світлий", css, body)


VARIANTS = [("variant-1-klasychnyi.html", "Варіант 1 · Класичний", "Білий фон, синій і золотий. Спокійно, чітко, як сайт консерваторії.", v1),
            ("variant-2-kontsertnyi.html", "Варіант 2 · Концертний", "Темно-синій із золотом, як вечірня концертна афіша. Урочисто.", v2),
            ("variant-3-svitlyi.html", "Варіант 3 · Світлий, Одеса і Санок", "Світлі картки, кольори України та Польщі. Сучасно й дружньо.", v3)]

if __name__ == "__main__":
    for fn, *_rest, f in VARIANTS:
        (OUT / fn).write_text(f(), encoding="utf-8")
    cards = "".join(f'<a class="c" href="{fn}"><img src="preview/{fn[:-5]}.png" alt=""><h2>{t}</h2><p>{d}</p></a>' for fn, t, d, _ in VARIANTS)
    (OUT / "index.html").write_text(f'''<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Talents of the World · варіанти сайту</title>{FONTS}<style>body{{font-family:Montserrat,sans-serif;background:#eef0f5;margin:0;padding:30px;color:#1b2340}}
h1{{font-family:'Playfair Display',serif}}.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:22px}}
.c{{background:#fff;border-radius:16px;overflow:hidden;text-decoration:none;color:inherit;box-shadow:0 2px 12px rgba(0,0,0,.06)}}.c img{{width:100%;display:block;border-bottom:1px solid #eee}}
.c h2{{font-size:18px;margin:16px 18px 6px}}.c p{{margin:0 18px 18px;font-size:14px;color:#555}}</style></head>
<body><h1>Talents of the World: варіанти нового сайту</h1><div class="g">{cards}</div></body></html>''', encoding="utf-8")
    print("ok")
