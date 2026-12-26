#!/usr/bin/env python3
"""依各專案的 pages.json 產生社群分享圖（1200x630 PNG），放在每頁資料夾的 og.png。
有 og_figure（頁面上圖表的 CSS 選擇器）就用該頁的圖表當主視覺，優先採用；沒有圖表的頁才用大數字版。
og_keep 可只留圖表容器的前 N 個子元素（小倍數圖太多格時用）。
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

INJECT='''<script>
addEventListener('load',()=>{
  const sel=%(sel)s, keep=%(keep)s, node=document.querySelector(sel), fig=node.closest('figure');
  if(keep) [...node.children].slice(keep).forEach(c=>c.remove());
  fig.querySelectorAll('details,.src').forEach(c=>c.remove());
  const cap=fig.querySelector('figcaption'); const capText=cap?cap.textContent:''; if(cap) cap.remove();
  document.body.innerHTML='<div id="ogw"><div id="ogk"></div><div id="ogs">lab.ddio.io</div><h1 id="ogh"></h1><div id="ogc"></div><div id="ogf"></div></div>';
  document.getElementById('ogk').textContent=%(k)s; document.getElementById('ogh').textContent=%(h)s; document.getElementById('ogc').textContent=capText;
  const box=document.getElementById('ogf'); box.appendChild(fig);
  const st=document.createElement('style'); st.textContent='html,body{margin:0;width:1200px;height:630px;overflow:hidden;background:#fff}#ogw{position:absolute;inset:0;padding:44px 72px 0}#ogk{border-top:6px solid #111;padding-top:16px;font-size:24px;color:#5f5f5f;letter-spacing:.08em}#ogs{position:absolute;right:72px;top:64px;font-size:22px;color:#5f5f5f}#ogh{font-size:54px;line-height:1.25;margin:10px 0 6px}#ogc{font-size:22px;color:#5f5f5f;margin-bottom:14px}#ogf figure{margin:0;border:0;padding:0;width:704px;transform-origin:0 0}#ogf .cap2{display:none}';
  document.head.appendChild(st);
  const avail=630-box.getBoundingClientRect().top-28, h=fig.getBoundingClientRect().height; let z=Math.min(1.5,avail/h); if(z>=1) z=Math.floor(z*2)/2;  // 整數或半倍，格子圖的間距才會一致
  fig.style.transform='scale('+z+')';
});
</script>'''
for i,p in enumerate(pages):
    base=os.path.join(ROOT,'site') if slug=='_home' else os.path.join(ROOT,'site',slug); d=base if i==0 else os.path.join(base,p['id']); os.makedirs(d,exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        f=os.path.join(tmp,'og.html'); e=html.escape
        if p.get('og_figure'):
            page=open(os.path.join(d,'index.html'),encoding='utf-8').read()
            js=INJECT%dict(sel=json.dumps(p['og_figure']),keep=json.dumps(p.get('og_keep')),k=json.dumps(p['og_kicker']),h=json.dumps(p['og_headline']))
            open(f,'w',encoding='utf-8').write(page.replace('</body>',js+'</body>'))
        else:
            open(f,'w',encoding='utf-8').write(TPL%dict(k=e(p['og_kicker']),h=e(p['og_headline']),n=e(p['og_stat']),t=e(p['og_stat_text'])))
        subprocess.run([chrome,'--headless=new','--disable-gpu','--no-sandbox','--hide-scrollbars','--window-size=1200,630','--virtual-time-budget=5000','--screenshot='+os.path.join(d,'og.png'),'file://'+f],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    print('og',os.path.relpath(os.path.join(d,'og.png'),ROOT))
