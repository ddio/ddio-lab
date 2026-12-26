#!/usr/bin/env python3
"""依各專案的 pages.json 產生社群分享圖（1200x630 PNG），放在每頁資料夾的 og.png。
用法：tools/og.py <專案代稱>；需要 google-chrome 或 chromium。"""
import html, json, os, shutil, subprocess, sys, tempfile
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug=sys.argv[1]; pages=json.load(open(os.path.join(ROOT,'projects',slug,'pages.json'),encoding='utf-8'))
chrome=shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser') or sys.exit('找不到 chrome')
TPL='''<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500&family=Noto+Serif+TC:wght@900&display=swap">
<style>*{box-sizing:border-box}html,body{margin:0;width:1200px;height:630px;background:#fff;color:#111;font-family:"Noto Sans TC",sans-serif}
.w{position:absolute;inset:0;padding:56px 72px;display:flex;flex-direction:column}
.top{border-top:6px solid #111;padding-top:20px;font-size:26px;color:#5f5f5f;letter-spacing:.08em}
h1{font-family:"Noto Serif TC",serif;font-weight:900;font-size:76px;line-height:1.25;margin:22px 0 0}
.stat{margin-top:auto;display:flex;align-items:flex-end;gap:36px;border-top:1px solid #d9d9d9;padding-top:26px}
.n{font-family:"Noto Serif TC",serif;font-weight:900;font-size:112px;line-height:1;color:#12324f;white-space:nowrap}
.t{font-size:28px;line-height:1.55;color:#111;padding-bottom:6px}
.foot{position:absolute;right:72px;top:62px;font-size:24px;color:#5f5f5f}</style></head><body><div class="w">
<div class="top">%(k)s</div><div class="foot">lab.ddio.io</div><h1>%(h)s</h1>
<div class="stat"><div class="n">%(n)s</div><div class="t">%(t)s</div></div></div></body></html>'''
for i,p in enumerate(pages):
    base=os.path.join(ROOT,'site') if slug=='_home' else os.path.join(ROOT,'site',slug); d=base if i==0 else os.path.join(base,p['id']); os.makedirs(d,exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        f=os.path.join(tmp,'og.html'); e=html.escape
        open(f,'w',encoding='utf-8').write(TPL%dict(k=e(p['og_kicker']),h=e(p['og_headline']),n=e(p['og_stat']),t=e(p['og_stat_text'])))
        subprocess.run([chrome,'--headless=new','--disable-gpu','--no-sandbox','--hide-scrollbars','--window-size=1200,630','--virtual-time-budget=5000','--screenshot='+os.path.join(d,'og.png'),'file://'+f],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    print('og',os.path.relpath(os.path.join(d,'og.png'),ROOT))
