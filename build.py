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
    nav_title, feature_title, morning, wake, link_title, accept = {
        "zh-Hans": ("功能介绍", "小小安能做什么？", "每天一声早安", "选个时间，点开提醒就能报平安。用 iOS 26 或更高版本，还可以设成停闹钟时报平安。", "发出邀请", "家人确认"),
        "zh-Hant": ("功能介紹", "小小安能做什麼？", "每天一聲早安", "選個時間，點開通知就能報平安。使用 iOS 26 或更新版本，也可以設定關掉鬧鐘時報平安。", "送出邀請", "家人確認"),
        "en": ("Features", "How Little Hello helps", "A morning hello", "Pick a time and tap the notification to check in. On iOS 26 or later, you can also check in by stopping a Little Hello alarm.", "Send an invitation", "Accept the invitation"),
        "ja": ("機能紹介", "ちいさな便りでできること", "毎朝のごあいさつ", "好きな時刻に通知を設定。タップすると便りが届きます。iOS 26以降ではアラームを止めて送ることもできます。", "招待を送る", "家族が承認する"),
        "ko": ("기능 소개", "작은 안부로 할 수 있는 일", "매일 아침 인사", "원하는 시간에 알림을 눌러 안부를 전하세요. iOS 26 이상에서는 앱의 알람을 끌 때도 보낼 수 있어요.", "초대 보내기", "가족이 초대 수락하기"),
    }[lang]
    home, privacy = filename(lang,False),filename(lang,True)
    options = ''.join(f'<a href="{filename(code,policy)}" lang="{code}">{data[0][1]}</a>' for code,data in languages.items())
    email = '<a href="mailto:jack.firewoods2026@gmail.com">jack.firewoods2026@gmail.com</a>'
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
</div></div>"""
        cards = [(morning,wake), (t[12],t[13]), (t[14],t[15]), (t[16],t[17])]
        features = ''.join(f'<div class="feature"><div aria-hidden="true" class="art scene{i}"></div><h3>{label}</h3><p>{text}</p></div>' for i,(label,text) in enumerate(cards))
        main = f"""
<section id="features" class="wrap"><h2>{feature_title}</h2>
<div class="features">{features}</div></section>
<section class="note" aria-labelledby="important"><div class="wrap">
<h2 id="important">{reminder}</h2><p>{t[20]}</p></div></section>
<section id="family" class="wrap"><h2>{t[8]}</h2>
<ol><li><h3>{link_title}</h3><p>{t[18]}</p></li>
<li><h3>{accept}</h3><p>{t[19]}</p></li></ol></section>"""
    title=t[2]+' · '+(t[3] if policy else t[5]+' '+t[6])
    Path(filename(lang,policy)).write_text(f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{sections[0][1] if policy else t[7]}">
<link rel="icon" href="assets/icon.png?v=paperfam1"><link rel="stylesheet" href="style.css?v=paper1">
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
