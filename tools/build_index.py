#!/usr/bin/env python3
"""產生 site/index.html：列出 projects/ 底下每個專案（取各專案 pages.json 的第一頁）。"""
import html, json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE='https://lab.ddio.io/'
home=json.load(open(os.path.join(ROOT,'projects','_home','pages.json'),encoding='utf-8'))[0]; e=lambda x: html.escape(x,quote=True)
items=''
for slug in sorted(os.listdir(os.path.join(ROOT,'projects'))):
    f=os.path.join(ROOT,'projects',slug,'pages.json')
    if slug.startswith('_') or not os.path.isfile(f): continue
    p=json.load(open(f,encoding='utf-8'))[0]
    items+='<li><a href="%s/">%s</a><p>%s</p></li>\n'%(slug,e(p['title']),e(p['description']))
open(os.path.join(ROOT,'site','index.html'),'w',encoding='utf-8').write('''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(t)s</title>
<meta name="description" content="%(d)s">
<link rel="canonical" href="%(u)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ddio lab">
<meta property="og:locale" content="zh_TW">
<meta property="og:title" content="%(t)s">
<meta property="og:description" content="%(d)s">
<meta property="og:url" content="%(u)s">
<meta property="og:image" content="%(u)sog.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(t)s">
<meta name="twitter:description" content="%(d)s">
<meta name="twitter:image" content="%(u)sog.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;700&family=Noto+Serif+TC:wght@900&display=swap">
<style>
body{margin:0;background:#fff;color:#111;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif;font-size:17px;line-height:1.8}
main{max-width:44rem;margin:0 auto;padding:2.5rem 1.25rem 5rem}
header{border-top:3px solid #111;padding-top:.9rem}
h1{font-family:"Noto Serif TC",serif;font-weight:900;font-size:2.6rem;margin:.3rem 0 0}
header p{color:#5f5f5f;margin:.5rem 0 0}
ul{list-style:none;margin:2.2rem 0 0;padding:0;border-top:1px solid #111}
li{padding:1rem 0;border-bottom:1px solid #d9d9d9}
li a{font-family:"Noto Serif TC",serif;font-weight:900;font-size:1.3rem;color:#111;text-underline-offset:.2em}
li p{margin:.3rem 0 0;color:#5f5f5f;font-size:.95rem}
footer{margin-top:3rem;font-size:.8rem;color:#5f5f5f}
footer a{color:#111}
</style>
</head>
<body>
<main>
<header><h1>ddio lab</h1><p>%(d)s</p></header>
<ul>
%(items)s</ul>
<footer>內容以 <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hant">CC BY-SA 4.0</a> 授權分享。原始碼：<a href="https://github.com/ddio/ddio-lab">github.com/ddio/ddio-lab</a></footer>
</main>
</body>
</html>
'''%dict(t=e(home['title']),d=e(home['description']),u=BASE,items=items))
print('wrote site/index.html')
