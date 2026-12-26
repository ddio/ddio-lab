#!/usr/bin/env python3
"""替 site/ 底下每一個 HTML 加上 GoatCounter 流量統計（已經有就不重複加）。在分享圖產生之後才跑。"""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE=os.path.join(ROOT,'site')
TAG='<script data-goatcounter="https://ddio-lab.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'
n=0
for d,_,fs in os.walk(SITE):
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(d,f); s=open(p,encoding='utf-8').read()
        if 'data-goatcounter=' in s: continue
        assert '</body>' in s, p
        open(p,'w',encoding='utf-8').write(s.replace('</body>',TAG+'\n</body>',1)); n+=1
print('goatcounter 加入 %d 個檔案'%n)
