from pathlib import Path
from html import escape

lines = Path("copy.txt").read_text().splitlines()
languages = {}
for i in range(0,len(lines),6):
    row = list(map(escape,lines[i].split('|')))
    assert len(row)==22
    languages[row[0]] = row, [list(map(escape,p.split('|'))) for p in lines[i+1:i+6]]

def filename(lang,policy):
    base = 'privacy' if policy else 'index'
    return base + ('' if lang=='zh-Hans' else '-'+lang) + '.html'

def render(lang, policy):
    t, sections = languages[lang]
    reminder, social = {
        'zh-Hans': ('重要提示', '社交媒体'),
        'zh-Hant': ('重要提示', '社群媒體'),
        'en': ('Important information', 'Social media'),
        'ja': ('大切なお知らせ', 'ソーシャルメディア'),
        'ko': ('꼭 알아두세요', '소셜 미디어'),
    }[lang]
    home, privacy = filename(lang,False),filename(lang,True)
    options = ''.join(f'<a href="{filename(code,policy)}" lang="{code}">{data[0][1]}</a>' for code,data in languages.items())
    email = '<a href="mailto:jack.firewoods2026@gmail.com">jack.firewoods2026@gmail.com</a>'
    if policy:
        parts = ''.join(f'<h2>{heading}</h2><p>{body}</p>' for heading,body in sections)
        main = f'<article><a href="{home}">← {t[21]}</a><h1>{t[3]}</h1><time>2026-12-22</time>{parts}{email}</article>'
    else:
        features = ''.join(f'<div><img src="assets/{icon}.svg" width="60" alt=""><h2>{t[i]}</h2><p>{t[i+1]}</p></div>' for i,icon in [(12,"Letter"),(14,"Clock"),(16,"Calendar")])
        main = f"""
<section class="sky"><div class="hero">
<div><strong>iPhone · iOS 17+</strong>
<h1>{t[5]}<br>{t[6]}</h1><p>{t[7]}</p>
<a class="cta" href="#family">{t[8]} ↓</a></div>
<div class="demo" aria-hidden="true">
<img class="cloud" src="assets/Puff.svg" alt=""><img class="cloud second" src="assets/Puff.svg" alt="">
<div class="phone"><b><img src="assets/icon.png?v=fam" width="54" alt="">{t[2]}</b>
<div><img src="assets/Morning.svg" alt="">07:00 <small>{t[10]}</small></div>
<div><img src="assets/Night.svg" alt="">22:00 <small>{t[11]}</small></div></div>
<div class="notice"><img src="assets/Letter.svg" width="54" alt=""><div><small>{t[2]} · 07:01</small>{t[9]}</div></div>
</div></div></section>
<section class="features">{features}</section>
<section class="note" aria-labelledby="important">
<h2 id="important">{reminder}</h2>
<p>{t[20]}</p></section>
<section id="family"><img src="assets/House.svg" width="74" alt=""><h2>{t[8]}</h2>
<ol><li>{t[18]}</li><li>{t[19]}</li></ol></section>"""
    title=t[2]+' · '+(t[3] if policy else t[5]+' '+t[6])
    Path(filename(lang,policy)).write_text(f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{sections[0][1] if policy else t[7]}">
<link rel="icon" href="assets/icon.png?v=fam"><link rel="stylesheet" href="style.css?v=fam2">
<script defer src="https://cloud.umami.is/script.js" data-website-id="592c511d-7af7-4aef-a215-2c7a1019bbd2" data-tag="littleHello" data-domains="xuwupeng2000.github.io"></script>
</head>
<body>
<nav class="social-links" aria-label="{social}">
<a href="https://www.instagram.com/coffee_paranoia/" aria-label="Instagram"><img src="assets/social/instagram.webp" width="26" height="26" alt=""></a>
<a href="https://www.youtube.com/@JackVo" aria-label="YouTube"><img src="assets/social/youtube.png" width="26" height="26" alt=""></a>
<a href="https://www.linkedin.com/in/xuwupeng2000/" aria-label="LinkedIn"><img src="assets/social/linkedin.png" width="26" height="26" alt=""></a>
</nav>
<header><a class="brand" href="{home}"><img src="assets/icon.png?v=fam" width="86" alt="">{t[2]}</a>
<nav><a href="{privacy if not policy else home}">{t[3] if not policy else t[21]}</a>
<details><summary>{t[1]}</summary><div>{options}</div></details></nav></header>
<main>{main}</main>
<footer><span>© 2026 {t[2]}</span><a href="{privacy}">{t[3]}</a><a href="mailto:jack.firewoods2026@gmail.com">{t[4]}</a></footer>
</body></html>
""")
for code in languages:
    render(code,False)
    render(code,True)
