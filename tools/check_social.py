#!/usr/bin/env python3
"""規則檢查：site/ 底下每一個 index.html 都要有社群分享圖文和 GoatCounter 流量統計。缺任何一項就 exit 1。"""
import os, re, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE=os.path.join(ROOT,'site'); BASE='https://lab.ddio.io/'
NEED=['og:title','og:description','og:image','og:url','twitter:card']; bad=0; n=0
for d,_,fs in os.walk(SITE):
    if 'index.html' not in fs: continue
    n+=1; f=os.path.join(d,'index.html'); s=open(f,encoding='utf-8').read(); rel=os.path.relpath(f,SITE); errs=[]
    meta=dict(re.findall(r'<meta (?:property|name)="([^"]+)" content="([^"]*)"',s))
    errs+=['缺 '+k for k in NEED if not meta.get(k)]
    if not re.search(r'<title>[^<]+</title>',s): errs.append('缺 title')
    if not meta.get('description'): errs.append('缺 description')
    img=meta.get('og:image','')
    if img:
        if not img.startswith(BASE): errs.append('og:image 要是 '+BASE+' 開頭的絕對網址')
        elif not os.path.isfile(os.path.join(SITE,img[len(BASE):])): errs.append('分享圖檔不存在：'+img[len(BASE):])
    if meta.get('twitter:card') not in (None,'summary_large_image'): errs.append('twitter:card 要是 summary_large_image')
    if len(meta.get('og:description',''))>120: errs.append('og:description 超過 120 字')
    if 'data-goatcounter="https://ddio-lab.goatcounter.com/count"' not in s: errs.append('缺 GoatCounter')
    if errs: bad+=1; print('✗',rel,'｜','；'.join(errs))
print('%d 頁，%d 頁不合格'%(n,bad)); sys.exit(1 if bad else 0)
