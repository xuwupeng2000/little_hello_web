from pathlib import Path
from html import escape

lines = Path("copy.txt").read_text().splitlines()
languages = {}
for i in range(0,len(lines),10):
    row = list(map(escape,lines[i].split('|')))
    assert len(row)==34, row[0]
    blocks = [list(map(escape,p.split('|'))) for p in lines[i+1:i+10]]
    assert len(blocks)==9 and all(len(pair)==2 and all(pair) for pair in blocks), row[0]
    languages[row[0]] = row, blocks[:2], blocks[2:]

english_names = {
    'zh-Hans': 'Chinese (Simplified)', 'zh-Hant': 'Chinese (Traditional)',
    'da': 'Danish', 'en': 'English', 'id': 'Indonesian', 'ja': 'Japanese',
    'ko': 'Korean', 'ms': 'Malay', 'th': 'Thai', 'vi': 'Vietnamese',
}
menu_order = sorted(languages, key=english_names.__getitem__)

def filename(lang,policy):
    base = 'privacy' if policy else 'index'
    return base + ('' if lang=='zh-Hans' else '-'+lang) + '.html'

def render(lang, policy):
    t, questions, sections = languages[lang]
    reminder, social, nav_title, feature_title, link_title, accept, caption, free = t[22:30]
    home, privacy = filename(lang,False),filename(lang,True)
    options = []
    for code in menu_order:
        data = languages[code]
        current = ' aria-current="page"' if code == lang else ''
        options.append(f'<a href="{filename(code,policy)}" lang="{code}"{current}>{data[0][1]}</a>')
    options = ''.join(options)
    email = '<a href="mailto:jack.firewoods2026@gmail.com">jack.firewoods2026@gmail.com</a>'
    close = {'zh-Hans':'关闭','zh-Hant':'關閉','en':'Close','ko':'닫기','ja':'閉じる','vi':'Đóng','th':'ปิด','da':'Luk','ms':'Tutup','id':'Tutup'}[lang]
    hero = ""
    jump = ""
    if policy:
        parts = ''.join(f'<h2>{heading}</h2><p>{body}</p>' for heading,body in sections)
        main = f'<article><a href="{home}">← {t[21]}</a><h1>{t[3]}</h1><time datetime="2026-12-22">2026-12-22</time>{parts}{email}</article>'
    else:
        jump = f'<a class="jump" href="#features">{nav_title}</a><a class="jump" href="#family">{t[8]}</a>'
        hero = f"""
<div class="hero wrap"><div class="copy">
<h1>{t[5]}<br>{t[6]}</h1>
<p>{t[7]}</p>

<div class="actions"><a class="cta" href="#family">{t[8]} <span aria-hidden="true">↓</span></a>
<span class="version">iPhone · iOS 17+</span></div>
<strong class="privacy-promise">{t[9]}</strong>
</div></div>"""
        chapters = ['schedule', 'checkin', 'family', 'medicine']
        features = ''
        gallery = 'en' if lang == 'ms' else lang
        faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in questions)
        for step, screen in enumerate(chapters, 1):
            idx = 8 + step * 2
            label = t[29 + step]
            image = f'assets/screens/{gallery}/{screen}.jpg'
            assert Path(image).is_file(), image
            features += f"""
<div class="chapter {screen}">
  <div class="narrative"><span class="step"><span aria-hidden="true">{step:02}</span>{label}</span>
    <h3>{t[idx]}</h3><p>{t[idx+1]}</p>
  </div>
  <div class="scene">
    <a class="screen" href="{image}" aria-haspopup="dialog">
      <img loading="lazy" src="{image}" width="1206" height="2622" alt="{label}">
      <span class="zoom" aria-hidden="true">＋</span>
    </a>
  </div>
</div>"""
        main = f"""
<section id="features" class="wrap" aria-labelledby="story-heading">
<h2 id="story-heading">{feature_title}</h2>
<p class="caption">{caption}</p>
<div class="chapters">{features}</div>
<div class="invitation"><a class="cta" href="#family">{t[8]} <span aria-hidden="true">↓</span></a>
<p>{free}</p></div></section>
<dialog id="preview"><form method="dialog"><button aria-label="{close}">×</button></form><img alt=""></dialog>
<script src="screens.js" defer></script>
<section class="note" aria-labelledby="important"><div class="wrap">
<h2 id="important"><span class="mark" aria-hidden="true">!</span>{reminder}</h2><p>{t[20]}</p></div></section>
<section id="family" class="wrap"><h2>{t[8]}</h2>
<p class="pair-cost">{t[9]}</p>
<ol><li><h3>{link_title}</h3><p>{t[18]}</p></li>
<li><h3>{accept}</h3><p>{t[19]}</p></li></ol>
<div class="faq">{faq}</div></section>"""
    title=t[2]+' · '+(t[3] if policy else t[5]+' '+t[6])
    Path(filename(lang,policy)).write_text(f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{sections[0][1] if policy else t[7]}">
<link rel="icon" href="assets/icon.png?v=paperfam1"><link rel="stylesheet" href="style.css?v=fullscreens2">
<script defer src="https://cloud.umami.is/script.js" data-website-id="592c511d-7af7-4aef-a215-2c7a1019bbd2" data-tag="littleHello" data-domains="xuwupeng2000.github.io"></script>
</head>
<body class="{'policy' if policy else 'landing'}">
<div class="sky">
<nav class="social-links" aria-label="{social}">
<a href="https://www.instagram.com/coffee_paranoia/" aria-label="Instagram"><img src="assets/social/instagram.webp" width="26" height="26" alt=""></a>
<a href="https://www.youtube.com/@JackVo" aria-label="YouTube"><img src="assets/social/youtube.png" width="26" height="26" alt=""></a>
<a href="https://www.linkedin.com/in/xuwupeng2000/" aria-label="LinkedIn"><img src="assets/social/linkedin.png" width="26" height="26" alt=""></a>
</nav>
<header class="wrap"><a class="brand" href="{home}"><img src="assets/icon.png?v=paperfam1" width="86" alt="">{t[2]}</a>
<nav>{jump}<a href="{privacy if not policy else home}">{t[3] if not policy else t[21]}</a>
<details><summary>{t[1]}</summary><div>{options}</div></details></nav></header>
{hero}</div>
<main>{main}</main>
<footer><div class="wrap"><span>© 2026 火森林</span><a href="{privacy}">{t[3]}</a><a href="mailto:jack.firewoods2026@gmail.com">{t[4]}</a></div></footer>
</body></html>
""")
for code in languages:
    render(code,False)
    render(code,True)
