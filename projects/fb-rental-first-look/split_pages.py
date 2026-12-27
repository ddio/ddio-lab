"""把 build.py 產生的單頁報告拆成各篇的靜態頁，並寫入每頁的社群分享資訊。
輸出：site/fb-rental-first-look/[<篇>/]index.html；分享圖由 tools/og.py 依 pages.json 產生。"""
import json, os, re, html
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
SLUG='fb-rental-first-look'; OUT=os.path.join(ROOT,'site',SLUG); BASE='https://lab.ddio.io/%s/'%SLUG
PAGES=json.load(open(os.path.join(HERE,'pages.json'),encoding='utf-8'))
ids=[p['id'] for p in PAGES]
s=open(os.path.join(HERE,'_single.html'),encoding='utf-8').read()
head,rest=s.split('<nav class="tabs"',1)
body=rest[rest.index('</nav>')+6:]
parts={}
for i,pid in enumerate(ids):
    a=body.index('<div class="part" id="part-%s">'%pid)
    b=body.index('<div class="part" id="part-%s">'%ids[i+1]) if i+1<len(ids) else body.index('<footer class="foot">')
    parts[pid]=body[a:b]
footer=re.search(r'<footer class="foot">.*?</footer>',body,re.S).group(0)
script=re.search(r'<script>(.*)</script>',body,re.S).group(1)
script=script[:script.index('// 分頁')]
script=re.sub(r'\n\(function\(\)\{',r'\ntry{(function(){',script)
script=re.sub(r'\n\}\)\(\);',r'\n})()}catch(e){}',script)
script=script.replace('function dumbbell(id,rows,max,unit){','function dumbbell(id,rows,max,unit){ if(!document.getElementById(id)) return;')
head=re.sub(r'<title>.*?</title>\n','',head); head=re.sub(r'<meta name="claude:search"[^>]*>\n','',head)
head=head.replace('.js .part{display:none} .js .part.on{display:block}','')
def href(cur,to):
    base='' if cur==ids[0] else '../'
    return (base or './') if to==ids[0] else base+to+'/'
for p in PAGES:
    pid=p['id']; url=BASE if pid==ids[0] else BASE+pid+'/'
    e=lambda x: html.escape(x,quote=True)
    meta='''<title>%(t)s</title>
<meta name="description" content="%(d)s">
<link rel="canonical" href="%(u)s">
<meta property="og:type" content="article">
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
'''%dict(t=e(p['title']),d=e(p['description']),u=url)
    h=head.replace('<link rel="stylesheet"',meta+'<link rel="stylesheet"',1)
    nav='<nav class="tabs" aria-label="篇章">\n'+'\n'.join('  <a href="%s"%s>%s</a>'%(href(pid,q['id']),' aria-current="page"' if q['id']==pid else '',q['nav']) for q in PAGES)+'\n</nav>'
    part=parts[pid].replace('<div class="part" id="part-%s">'%pid,'<div class="part on">')
    part=re.sub(r'href="#([\w-]+)" data-go="[\w-]+"',lambda m:'href="%s"'%href(pid,m.group(1)),part)
    d=OUT if pid==ids[0] else os.path.join(OUT,pid); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(h+nav+'\n'+part+'\n'+footer+'\n</main>\n<script>'+script+'</script>\n</body>\n</html>\n')
print('wrote',len(PAGES),'pages to',OUT)
