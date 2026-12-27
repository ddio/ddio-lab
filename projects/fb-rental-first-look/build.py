import json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); DATA_DIR=os.path.join(HERE,'data')
D=json.load(open(''+DATA_DIR+'/viz.json'))
REL=json.load(open(''+DATA_DIR+'/rel.json'))
W591=json.load(open(''+DATA_DIR+'/who591.json'))
SP=json.load(open(''+DATA_DIR+'/split.json'))
data={'split':SP,'who591':W591,'rel':REL['rel'],'who':D['who'],'ops':{c:[[n,1 if k=='雅房' else 0] for n,k in v] for c,v in D['ops'].items()},'price':D['price']}
HTML=r'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>臉書租屋資料初探</title>
<meta name="claude:search" content="研究報告：誰在用臉書租屋社團招租。以一週的臉書貼文對照 591 租屋網，分成摘要、誰在貼、雙北共生宅、台中大戶、待驗證的現象、資料與方法六篇。以方格圖、分佈圖、對照圖等資訊圖表呈現，可切換分頁閱讀。">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;900&display=swap">
<style>
/* 版面：報導式單欄。細線分隔、無圓角、無色塊卡片；襯線標題＋黑體內文。來源對照色：591 灰、臉書墨藍；分類色：雅房業者 青綠、其他大量貼文者 藍、個人 橘、中間 淺灰 */
:root{
  color-scheme: light;
  --paper:#ffffff; --ink:#111111; --muted:#5f5f5f; --rule:#d9d9d9; --hair:#ececec;
  --b591:#9aa3ad; --fb:#12324f;
  --c-room:#00a383; --c-big:#2a6fc9; --c-one:#e8672a; --c-mid:#cfd3d7;
  --line:#b3261e; --band:#f3dcd8;
  --display:"Noto Serif TC","Songti TC",serif; --body:"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif;
}
*{box-sizing:border-box}
html,body{background:var(--paper)}
body{margin:0;color:var(--ink);font-family:var(--body);font-size:17px;line-height:1.85}
main{max-width:44rem;margin:0 auto;padding:2.5rem 1.25rem 5rem}
header{border-top:3px solid var(--ink);padding-top:.9rem}
header .kicker{font-size:.8rem;color:var(--muted);letter-spacing:.14em;margin:0}
h1{font-family:var(--display);font-weight:900;font-size:2.6rem;line-height:1.25;margin:.5rem 0 0;letter-spacing:.01em}
header .sub{color:var(--muted);margin:.7rem 0 0;font-size:.98rem;line-height:1.7}
h2{font-family:var(--display);font-weight:900;font-size:1.5rem;line-height:1.4;margin:0 0 .7rem}
h3{font-size:1rem;font-weight:700;margin:1.6rem 0 .4rem}
p{margin:0 0 1rem}
a{color:var(--ink);text-underline-offset:.2em;overflow-wrap:anywhere}
.tabs{display:flex;flex-wrap:wrap;gap:0 1.4rem;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);margin-top:1.6rem;padding:.55rem 0;position:sticky;top:0;background:var(--paper);z-index:3}
.tabs a{text-decoration:none;color:var(--muted);font-size:.92rem;padding:.15rem 0;border-bottom:2px solid transparent;white-space:nowrap}
.tabs a[aria-current="page"]{color:var(--ink);font-weight:700;border-bottom-color:var(--ink)}
.tabs a:focus-visible,.next:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.part{padding-top:2.2rem}
.part>section{margin-bottom:3rem}
.js .part{display:none} .js .part.on{display:block}
.q .label{font-size:.8rem;color:var(--muted);letter-spacing:.14em;margin:0 0 .3rem}
.q .ask{font-family:var(--display);font-size:1.5rem;font-weight:900;line-height:1.5;margin:0 0 .9rem}
.q ul{margin:0;padding:0;list-style:none;border-top:1px solid var(--rule)}
.q li{padding:.6rem 0;border-bottom:1px solid var(--hair)}
.say{font-family:var(--display);font-size:1.12rem;font-weight:600;line-height:1.7}
.how{color:var(--muted);font-size:.85rem;line-height:1.7;margin-top:.8rem}
.plain{margin:0 0 1rem;padding-left:1.2rem;font-size:.98rem;line-height:1.8}
.plain li{margin-bottom:.35rem}
figure{margin:1.6rem 0 0;border-top:1px solid var(--ink);padding-top:.7rem;counter-increment:fig}
.part{counter-reset:fig}
figcaption{font-size:1rem;font-weight:700;line-height:1.5}
figcaption::before{content:"圖 " counter(fig) "　";font-weight:400;color:var(--muted);font-size:.85rem;letter-spacing:.05em}
figure .cap2{font-size:.86rem;color:var(--muted);margin:.15rem 0 .8rem;line-height:1.6}
figure svg{display:block;width:100%;height:auto;overflow:visible}
figure svg text{font-family:var(--body);fill:var(--ink)}
.src{font-size:.78rem;color:var(--muted);margin:.7rem 0 0;border-top:1px solid var(--hair);padding-top:.4rem}
.legend{display:flex;flex-wrap:wrap;gap:.2rem 1.2rem;font-size:.84rem;color:var(--muted);margin:0 0 .8rem}
.legend span{display:inline-flex;align-items:center;gap:.4rem}
.legend i{width:.7rem;height:.7rem;display:inline-block;flex:none}
details{margin-top:.6rem;font-size:.84rem;color:var(--muted)}
details summary{cursor:pointer}
.tablewrap{overflow-x:auto;margin-top:.5rem}
table{border-collapse:collapse;width:100%;font-size:.88rem;font-variant-numeric:tabular-nums;color:var(--ink)}
th,td{padding:.4rem .6rem;text-align:right;border-bottom:1px solid var(--hair);white-space:nowrap}
th:first-child,td:first-child{text-align:left;padding-left:0}
thead th{font-weight:500;color:var(--muted);font-size:.8rem;border-bottom:1px solid var(--ink)}
.waffles{display:grid;grid-template-columns:repeat(auto-fit,minmax(17rem,1fr));gap:1.6rem 2.2rem}
.waffle .pair{display:grid;grid-template-columns:1fr 1fr;gap:.9rem}
.waffle .pair span{display:block;font-size:.78rem;color:var(--muted);margin-bottom:.25rem}
.waffle h4{margin:0 0 .35rem;font-size:.92rem;font-weight:700}
.waffle .grid{display:grid;grid-template-columns:repeat(10,11px);gap:2px}
.waffle .grid i{width:11px;height:11px;display:block}
@media (min-width:640px){.waffle .grid{grid-template-columns:repeat(10,13px)} .waffle .grid i{width:13px;height:13px}}
.waffle p{margin:.4rem 0 0;font-size:.78rem;color:var(--muted);line-height:1.5}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(13rem,1fr));gap:0 1.6rem;border-top:1px solid var(--ink)}
.card{padding:.9rem 0 1.1rem;border-bottom:1px solid var(--rule);display:flex;flex-direction:column;gap:.35rem}
.card h3{margin:0;font-family:var(--display);font-size:1.08rem;font-weight:900;line-height:1.5}
.card .big{font-family:var(--display);font-size:2.1rem;font-weight:900;line-height:1.15;font-variant-numeric:tabular-nums}
.card .big small{font-family:var(--body);font-size:.82rem;font-weight:400;color:var(--muted);margin-left:.35rem}
.card p{margin:0;font-size:.92rem;line-height:1.7}
.card .tag{font-size:.76rem;color:var(--muted);letter-spacing:.12em}
.card .tag::before{content:"";display:inline-block;width:.55rem;height:.55rem;margin-right:.4rem;background:var(--c-mid)}
.card.room .tag::before{background:var(--c-room)} .card.bigp .tag::before{background:var(--c-big)} .card.one .tag::before{background:var(--c-one)}
.card .but{font-size:.84rem;color:var(--muted)}
.card .but::before{content:"未定之處　";color:var(--ink);font-weight:700}
.next{display:inline-block;color:var(--ink);font-size:.95rem;font-weight:700;text-decoration:none;border-bottom:1px solid var(--ink);padding-bottom:.05rem}
.next::after{content:" →"}
.card .next{align-self:flex-start;margin-top:.2rem;font-size:.86rem}
.said{margin:.5rem 0 .2rem;padding:0 0 0 .9rem;border-left:1px solid var(--ink);color:var(--muted);font-size:.9rem;line-height:1.7}
.said::before{content:"作者：";color:var(--ink)}
.foot{margin-top:3rem;border-top:1px solid var(--ink);padding-top:.8rem;font-size:.8rem;color:var(--muted);line-height:1.7}
.caveat{border-top:1px solid var(--ink);padding-top:1rem}
@media (max-width:420px){body{font-size:16px} h1{font-size:2rem} .q .ask{font-size:1.25rem}}
</style>
</head>
<body>
<main>

<header>
  <p class="kicker">開放台灣民間租屋資料．初探報告</p>
  <h1>誰在用臉書招租？</h1>
  <p class="sub">以 26 個臉書租屋社團一週的貼文（2026/12/19–12/25），對照同一週 591 租屋網的新上架物件。</p>
</header>

<nav class="tabs" aria-label="篇章">
  <a href="#summary" data-tab="summary">摘要</a>
  <a href="#who" data-tab="who">一、誰在貼</a>
  <a href="#coliving" data-tab="coliving">二、雙北的共生宅</a>
  <a href="#taichung" data-tab="taichung">三、台中的大戶</a>
  <a href="#open" data-tab="open">四、還沒有答案的現象</a>
  <a href="#appendix" data-tab="appendix">附錄：資料與方法</a>
  <a href="#making-of" data-tab="making-of">附錄：製作過程</a>
</nav>

<!-- ============ 摘要 ============ -->
<div class="part" id="part-summary">
<section class="q">
  <p class="label">研究問題</p>
  <p class="ask">臉書租屋社團裡的房子，是誰貼出來的？他們和 591 上的刊登者是同一群人嗎？</p>
  <ul>
    <li><strong>多數是大量貼文的人，這點和 591 一樣。</strong>一週貼 5 間以上的人，貼出了六都臉書房間的四到八成；591 上是兩到七成。</li>
    <li><strong>臉書獨有的是專做雅房的業者。</strong>台北臉書每 100 間有 22 間來自他們，591 上不到 1 間。</li>
    <li><strong>每個城市是不同的行業。</strong>台北是很多家小的共生宅業者，台中是幾家手上有上百間房的仲介，高雄幾乎都掛著代管公司。</li>
    <li><strong>他們的房子和 591 的不是同一種。</strong>雙北臉書上的雅房多是整層租下再拆開的，加起來高過整層的租金；591 的雅房多半是一直在分租的房子，基礎不同。</li>
  </ul>
</section>

<section>
  <figure>
    <figcaption>每 100 間房，是誰貼的：臉書與 591</figcaption>
    <p class="cap2">一格代表 1%。兩邊都依同一個帳號一週貼出（591 為新上架）的房間數分類。</p>
    <div class="legend">
      <span><i style="background:var(--c-room)"></i>專做雅房的大量貼文者（一週 5 間以上）</span>
      <span><i style="background:var(--c-big)"></i>其他大量貼文者（套房、整層、混合）</span>
      <span><i style="background:var(--c-mid)"></i>貼 3–4 間的人</span>
      <span><i style="background:var(--c-one)"></i>只貼一兩間的人</span>
    </div>
    <div class="waffles" id="waffles"></div>
    <details><summary>看數字</summary><div class="tablewrap" id="waffle-table"></div></details>
    <p class="src">資料：臉書 26 個社團 12/20–12/26 日包；591 為 12/19–12/25 第一次出現的雅房、套房、整層住家。</p>
  </figure>
  <p style="margin-top:1.2rem">三件事從圖上看得出來。第一，591 同樣由大量刊登的帳號主導，台北和台中甚至和臉書差不多；591 的新上架物件有六到八成掛在房仲名下。第二，綠色那一塊只出現在雙北的臉書。第三，高雄和台南的 591 以只貼一兩間的人為主，臉書上卻是大量貼文者居多，方向相反。</p>
</section>

<section>
  <h2>三個發現</h2>
  <div class="cards">
    <div class="card room"><span class="tag">雙北</span><h3>很多家小的共生宅業者</h3><p>台北有 33 家專做雅房，一家一般只有 7 間。一半的雅房貼文自己寫了「共生」或「共居」。</p><a class="next" href="#coliving" data-go="coliving">讀第二篇</a></div>
    <div class="card bigp"><span class="tag">台中</span><h3>幾家大戶貼了大半</h3><p>11 家一週貼 50 間以上，最大一家 176 間。九成三的貼文提到服務費，看起來是仲介。</p><a class="next" href="#taichung" data-go="taichung">讀第三篇</a></div>
    <div class="card one"><span class="tag">桃園、台南</span><h3>個人貼的還占四成五</h3><p>大量貼文者各只有十來個。這兩個城市只收了兩個社團，樣貌可能不完整。</p><a class="next" href="#who" data-go="who">讀第一篇</a></div>
  </div>
</section>

<section>
  <h2>怎麼讀這份報告</h2>
  <ul class="plain">
    <li>591 在這裡是<strong>對照</strong>，不是標準答案。兩邊是各有特色的兩群房子，有多少是同一間，目前的資料答不了。</li>
    <li>只有一週的資料。第一到三篇是有數字支持的描述；第四篇是看到了、但還不能下結論的現象。</li>
    <li>「大量貼文者」是用一週貼出的房間數判斷的，不等於確認是業者。</li>
  </ul>
</section>
</div>

<!-- ============ 一、誰在貼 ============ -->
<div class="part" id="part-who">
<section class="q">
  <p class="label">第一篇的問題</p>
  <p class="ask">各城市在臉書上貼文的人，規模多大、專做什麼？</p>
  <ul>
    <li>台北、新北：家數多、規模小，沒有任何一家一週超過 50 間。</li>
    <li>台中：規模懸殊，前五家貼了全市三成。</li>
    <li>高雄：以整層住家為主，一家一般 13 間。</li>
  </ul>
</section>

<section>
  <figure>
    <figcaption>每一個大量貼文者，一週貼出幾間房</figcaption>
    <p class="cap2">一個點是一個人（或一家業者）。越往右，一週貼出的房間越多。橫軸是倍數刻度。</p>
    <div class="legend">
      <span><i style="background:var(--c-room)"></i>專做雅房</span>
      <span><i style="background:var(--c-big)"></i>套房、整層或混合</span>
    </div>
    <div id="strip"></div>
    <details><summary>看數字</summary><div class="tablewrap"><table>
      <thead><tr><th></th><th>台北</th><th>新北</th><th>台中</th><th>高雄</th><th>桃園</th><th>台南</th></tr></thead>
      <tbody>
        <tr><td>大量貼文者人數</td><td>69</td><td>54</td><td>68</td><td>33</td><td>12</td><td>14</td></tr>
        <tr><td>他們貼的房間占全市</td><td>61%</td><td>57%</td><td>80%</td><td>71%</td><td>40%</td><td>36%</td></tr>
        <tr><td>一週 50 間以上的家數</td><td>0</td><td>0</td><td>11</td><td>1</td><td>0</td><td>0</td></tr>
        <tr><td>最大一家（間）</td><td>41</td><td>47</td><td>176</td><td>58</td><td>27</td><td>20</td></tr>
        <tr><td>前五家占全市</td><td>12%</td><td>16%</td><td>30%</td><td>27%</td><td>25%</td><td>21%</td></tr>
      </tbody></table></div></details>
  </figure>
</section>

<section>
  <h2>各城市的樣子</h2>
  <div class="cards">
    <div class="card room"><span class="tag">台北市</span><div class="big">33<small>家專做雅房</small></div><p>一家一般 7 間、最大 22 間，只跨 3 個行政區。一間房一週貼 6 次、貼到 4 個社團，是所有類型裡最勤的。另有 30 家仲介，八成以上同時在新北貼文。</p></div>
    <div class="card room"><span class="tag">新北市</span><div class="big">17<small>家專做雅房</small></div><p>比台北更典型：75% 的貼文寫共生，86% 寫可申請租金補貼，58% 的貼文一次貼好幾間。另有 20 家以整層住家為主的仲介。</p></div>
    <div class="card bigp"><span class="tag">台中市</span><div class="big">80%<small>的房間來自大量貼文者</small></div><p>11 家一週貼 50 間以上。沒有任何一家跨縣市，一般只貼一個社團。雅房幾乎不存在。</p></div>
    <div class="card bigp"><span class="tag">高雄市</span><div class="big">95%<small>的貼文提到代管或包租公司</small></div><p>33 個大量貼文者，25 個以整層住家為主。45% 的貼文寫可短租。</p></div>
    <div class="card one"><span class="tag">桃園市、台南市</span><div class="big">45%<small>的房間來自只貼一兩間的人</small></div><p>大量貼文者各十來個，以整層住家的仲介為主。幾乎沒有雅房，也沒有人寫共生。</p></div>
  </div>
  <p class="how">跨市的情形和房型有關：雙北以整層為主的大量貼文者，八成兩市都貼；專做雅房的只有三成五。</p>
</section>

<section>
  <figure>
    <figcaption>他們的貼文寫了什麼</figcaption>
    <p class="cap2">各類大量貼文者的貼文裡，出現這些字眼的比例。</p>
    <div id="words"></div>
  </figure>
  <p class="how">用關鍵字比對貼文文字。「服務費」包含各種寫法，另外單獨數了「免仲介費、免服務費」。</p>
</section>
<a class="next" href="#coliving" data-go="coliving">下一篇：雙北的共生宅</a>
</div>

<!-- ============ 二、雙北的共生宅 ============ -->
<div class="part" id="part-coliving">
<section class="q">
  <p class="label">第二篇的問題</p>
  <p class="ask">雙北臉書上的雅房，是共生宅業者在貼嗎？他們和 591 上的雅房有什麼不同？</p>
  <ul>
    <li>是。一半的貼文自己寫了共生或共居；個人貼的不到兩成。</li>
    <li>他們的雅房加起來多半高過整層出租的租金，位置和業者公開講的成本算法對得起來。</li>
    <li>591 上也有這群人，但只占兩成多；591 的雅房多半是另一種房子，一直在分租，不能用同一把尺比。</li>
  </ul>
</section>

<section>
  <h2>臉書上的雅房，加起來高過整層的租金</h2>
  <p class="say">整層租下再拆成雅房出租的，台北有七成七、新北有九成二，各房間的租金加起來高過整層出租的行情。</p>
  <p>共生宅業者常見的做法，是把原本會整層出租、但屋況差的公寓租下來，整理後拆成雅房。</p>
  <p>舉例：松山區一層三房公寓，整層出租的行情約 36,000 元，平均每房 12,000 元。拆成三間雅房，每間要開到 12,000 元以上，加起來才超過整層出租。</p>
  <figure>
    <figcaption>臉書上整層拆開的雅房，開價相對於「同區整層公寓平均每房的租金」</figcaption>
    <p class="cap2">黑線是一比一：在線的右邊，房間加起來高過整層出租。長條高度是占這群雅房的比例。</p>
    <div class="legend"><span><i style="background:var(--fb)"></i>臉書上整層拆開的雅房</span><span><i style="background:var(--ink);width:.15rem"></i>加起來等於整層租金</span><span><i style="background:var(--band)"></i>包租業者的承租成本（行情的六到八折）</span></div>
    <div id="hist"></div>
    <details><summary>看數字</summary><div class="tablewrap"><table>
      <thead><tr><th>以哪一種整層公寓當基準</th><th>台北 一般的雅房</th><th>台北 便宜的那一批</th><th>新北 一般的雅房</th><th>新北 便宜的那一批</th></tr></thead>
      <tbody>
        <tr><td>整層拆開的：各區一般的整層公寓（圖中畫法）</td><td>1.16 倍</td><td>0.89 倍</td><td>1.27 倍</td><td>1.02 倍</td></tr>
        <tr><td>整層拆開的：各區便宜那四分之一</td><td>1.36 倍</td><td>—</td><td>1.42 倍</td><td>—</td></tr>
        <tr><td>個人分租：各區一般的整層公寓</td><td>0.94 倍</td><td>0.65 倍</td><td>1.14 倍</td><td>0.74 倍</td></tr>
      </tbody></table></div></details>
    <p class="src">資料：591 十二月在架的整層公寓（三到四房、20–40 坪）算各區每房行情；臉書上整層拆開的雅房台北 391 間、新北 249 間。</p>
  </figure>
  <p style="margin-top:1.2rem">實際的差距比圖上更大。業者挑的是屋況差的房子，起始租金本來就低於一般行情；和各區便宜那四分之一的整層公寓相比，這群雅房一般是每房租金的 1.4 倍上下，九成以上高過整層租金。這和業者公開講的算法對得起來：用行情的六到八折租下整層，加上兩年攤完的裝修費（每房每月約 3,600 元），再留利潤。</p>
  <p>開價落在承租成本以下（圖中紅色區塊或更低）的，台北 5%，新北沒有。</p>
  <h3>臉書上另外兩成是個人分租</h3>
  <p>只貼一兩間、一則貼文只有一間、也沒寫共生的，台北 89 間、新北 46 間。它們比較便宜（台北一般 11,250 元，整層拆開的是 13,500 元），有四分之一左右開價不到每房行情的八折。這類房間多半是屋主或房客把多出來的一間租出去，沒有整層出租可以對照。</p>
  <h3>591 的雅房是另一種房子</h3>
  <p>591 上以雅房刊登的，多半是一直在分租的房子：屋主自住分出一間、長年隔間出租的老屋等等。它們的基礎和成本結構都和整層拆開的不同，沒有整層出租可以對照。</p>
  <p>同一週 591 新上架的雅房，台北一般的是 9,700 元，新北 8,800 元；臉書是 13,000 元和 10,900 元。兩邊差在房子和經營方式，不是同樣的房間在臉書賣得比較貴。</p>
  <p class="how">每房行情＝整層公寓月租除以房數，取各區正中間的值，各區不同：大安約 13,300 元，信義、內湖約 10,700 元，萬華約 8,500 元；永和約 9,300 元，板橋約 8,700 元。業者實際租下的是哪一間、付多少，資料看不到。「整層拆開的」是用三個跡象認定的：貼文者一週貼 5 間以上、貼文寫了共生或共居、或一則貼文同時貼出兩間以上雅房。符合任何一個就算，所以會把少數個人算進來，也會漏掉只貼一間的業者。</p>
</section>

<section>
  <h2>和 591 上的雅房比</h2>
  <p class="say">同樣的字眼，臉書出現的比例是 591 的兩倍以上；貼文者的規模相反。</p>
  <figure>
    <figcaption>台北市雅房：臉書與 591 的差別</figcaption>
    <p class="cap2">每一列是一個特徵，兩個點分別是 591 和臉書的比例。</p>
    <div class="legend"><span><i style="background:var(--b591)"></i>591</span><span><i style="background:var(--fb)"></i>臉書</span></div>
    <div id="dumb"></div>
  </figure>
  <p style="margin-top:.9rem">業者受訪時講的挑屋原則，在臉書的資料裡也看得到：挑沒有電梯的公寓、不租一樓和頂樓、挑市中心、避開基隆河以北和學生區。</p>
  <p class="how">樓層只有少數貼文有寫（臉書台北 65 間）。新北的型態相同，數字見附錄。</p>
</section>

<section>
  <h2>591 的雅房其實是兩群</h2>
  <p class="say">把 591 的台北雅房從九千元切開，貴的那群像臉書，便宜的那群是另一種房子。</p>
  <div class="cards">
    <div class="card room"><span class="tag">九千元以上．139 間</span><div class="big">39%<small>寫共生或共居</small></div><p>屋主自己貼的占 24%。說明文字一般 475 字。</p></div>
    <div class="card one"><span class="tag">九千元以下．102 間</span><div class="big">7%<small>寫共生或共居</small></div><p>屋主自己貼的占 55%，另外 45% 是房仲和代理人。說明文字一般 260 字。</p></div>
  </div>
  <p style="margin-top:.9rem">所以共生宅業者兩邊都貼。臉書的特色是幾乎只有這一群；591 則是這一群，再加上一大批便宜的、多半由個人貼出的雅房。便宜雅房裡屋主確實比較多，但只有一半左右，其餘是什麼情形，資料看不出來。</p>
</section>
<a class="next" href="#taichung" data-go="taichung">下一篇：台中的大戶</a>
</div>

<!-- ============ 三、台中的大戶 ============ -->
<div class="part" id="part-taichung">
<section class="q">
  <p class="label">第三篇的問題</p>
  <p class="ask">台中臉書上的套房，為什麼集中在少數幾個人手上？他們是誰？</p>
  <ul>
    <li>68 個大量貼文者貼了全市八成的房間，最大一家一週 176 間。</li>
    <li>貼文九成三提到服務費，看起來是仲介，不是自己承租再轉租的業者。</li>
    <li>他們貼的套房，租金落在比 591 同區高三成多的位置。</li>
  </ul>
</section>

<section>
  <figure>
    <figcaption>臉書上的台中套房，和同一區 591 套房的租金差距</figcaption>
    <p class="cap2">先各自和同一個行政區的 591 套房比，再取正中間的差距。</p>
    <div id="tcbar"></div>
  </figure>
  <p style="margin-top:.9rem">臉書上台中一般的套房是 12,500 元，591 是 9,500 元。差距幾乎都來自大量貼文的人；其他人貼的套房，和 591 差不多。</p>
</section>

<section>
  <h2>這群人的樣子</h2>
  <div class="cards">
    <div class="card bigp"><div class="big">93%<small>的貼文提到服務費</small></div><p>寫免仲介費的只有 2%。沒有任何一則寫共生。</p></div>
    <div class="card bigp"><div class="big">71%<small>提到電梯</small></div><p>11% 直接寫整棟。房號七成是「201」「3F-2」這種，一則貼文最多貼 19 間。</p></div>
    <div class="card bigp"><div class="big">0<small>家跨縣市</small></div><p>一般只貼一個社團，一間房一週貼 2 次左右。和雙北業者到處貼的做法相反。</p></div>
  </div>
  <p style="margin-top:.9rem">在 591 上，台中套房同樣集中：七成三來自一週貼 5 間以上的刊登者。但 591 的台中套房近半在透天裡，臉書這群多在有電梯的整棟建物裡，看起來是不同的產品。</p>
  <p class="how">他們是代屋主招租，還是自己擁有或包下整棟，從貼文分不出來。做公寓雅房的業者說，整棟是另一門生意：裝修是幾百萬的規模，一個地址幾十間房，空著的壓力大得多。台中收了四個社團，也可能剛好收到大戶集中的社團。</p>
</section>
<a class="next" href="#open" data-go="open">下一篇：還沒有答案的現象</a>
</div>

<!-- ============ 四、還沒有答案的現象 ============ -->
<div class="part" id="part-open">
<section class="q">
  <p class="label">第四篇</p>
  <p class="ask">看到了，但還不能下結論的現象</p>
  <ul><li>以下每一則都只有一週的資料，或樣本很小，或有別的解釋還沒排除。列出來是因為值得往下查。</li></ul>
</section>

<section>
  <div class="cards">
    <div class="card open"><span class="tag">賣點</span><h3>租金補貼像是共生宅的標準賣點</h3><div class="big">58–86%</div><p>雙北專做雅房的業者，六到八成的貼文寫「可申請租補」。</p><p class="but">還沒和 591 的「接受租金補貼」欄對照，不知道是不是臉書特有。</p></div>
    <div class="card open"><span class="tag">賣點</span><h3>可短租很常見</h3><div class="big">41–45%</div><p>台北的共生雅房和高雄的整層住家，四成多的貼文寫可短租。</p><p class="but">業者受訪時說空置壓力會逼出彈性租期，但這裡沒有空置的資料可以驗證。</p></div>
    <div class="card open"><span class="tag">貼文行為</span><h3>台北的雅房貼得最勤</h3><div class="big">6 次<small>／每間每週</small></div><p>台中的套房只有 2 次左右，大戶反而貼得少。</p><p class="but">可能和社團數量有關（雙北收了 13 個社團），不一定是業者的做法不同。</p></div>
    <div class="card open"><span class="tag">價格</span><h3>台北的整層住家，臉書便宜兩成多</h3><div class="big">32,000<small>對 591 的 43,500</small></div><p>其他城市的整層住家兩邊幾乎同價。</p><p class="but">比較像 591 的高價物件沒有出現在臉書，而不是同樣的房子比較便宜。沒有驗證。</p></div>
    <div class="card open"><span class="tag">地點</span><h3>雅房業者集中在特定幾區</h3><div class="big">松山 19%<small>591 是 7%</small></div><p>新北的永和是 27% 對 6%。士林加北投在臉書只有 3%，591 是 13%。</p><p class="but">和業者說的「挑市中心」一致，但一兩家業者就能改變一個區的比例。</p></div>
    <div class="card open"><span class="tag">重疊</span><h3>兩邊有多少是同一間</h3><div class="big">18<small>／每 100 間，找得到相似的</small></div><p>臉書每 100 間裡，73 間沒寫坪數無從比對，9 間找不到，18 間在 591 有條件相近的。</p><p class="but">相似不等於同一間。臉書沒有地址，也沒有共通的編號。</p></div>
    <div class="card open"><span class="tag">高雄</span><h3>幾乎每則都掛代管公司</h3><div class="big">95%</div><p>以整層住家為主的大量貼文者，貼文都提到包租、代管或物業公司。</p><p class="but">可能只是法規要求揭露公司名稱，不代表經營方式不同。</p></div>
  </div>
</section>

<section>
  <h2>值得往下做的研究</h2>
  <ul class="plain">
    <li><strong>每家業者的房間多久租掉？</strong>熱度追蹤資料會記錄貼文何時標示已出租，可以對照業者說的「兩週內租出」。</li>
    <li><strong>591 上的雅房是哪幾種房子？</strong>用坪數、樓層、說明文字分辨屋主自住分租、長年隔間出租、頂樓加蓋和共生宅，各占多少。</li>
    <li><strong>一家業者手上有幾層公寓、增減多快？</strong>需要累積幾個月。</li>
    <li><strong>台中那幾家大戶是誰？</strong>需要看貼文內容或公司登記。</li>
    <li><strong>同一家業者在臉書和 591 的開價一樣嗎？</strong>需要能把兩邊的房間對起來。</li>
  </ul>
</section>
<a class="next" href="#appendix" data-go="appendix">附錄：資料與方法</a>
</div>

<!-- ============ 附錄 ============ -->
<div class="part" id="part-appendix">
<section>
  <h2>資料</h2>
  <ul class="plain">
    <li><strong>臉書</strong>：26 個租屋社團一週的貼文，共 19,385 則，其中出租 17,096 則。由程式讀出地區、房型、租金；一則貼好幾間的拆開算。去掉重複後，六都約 6,100 間。</li>
    <li><strong>591</strong>：同一週第一次出現的物件。雅房和套房另外讀了標題與說明文字（四個城市，8,762 筆）。</li>
    <li>只看臉書社團有涵蓋的縣市。各縣市收的社團數不同：雙北 13 個、台中 4 個、高雄、台南、桃園各 2 個。</li>
  </ul>
</section>

<section>
  <h2>兩邊的基本輪廓</h2>
  <figure>
    <figcaption>一週的量：591 新上架與臉書（去掉重複後）</figcaption>
    <div class="legend"><span><i style="background:var(--b591)"></i>591</span><span><i style="background:var(--fb)"></i>臉書</span></div>
    <div id="vol"></div>
  </figure>
  <figure style="margin-top:1rem">
    <figcaption>房型組成與資料完整度</figcaption>
    <div class="legend"><span><i style="background:var(--b591)"></i>591</span><span><i style="background:var(--fb)"></i>臉書</span></div>
    <div id="mix"></div>
  </figure>
  <p class="how">兩邊的量不是同一件事的大小比較：臉書的量取決於收了哪些社團。臉書的坪數只有三分之一的貼文有寫；套房有八成分不出獨立或分租。</p>
</section>

<section>
  <h2>新北市雅房的對照數字</h2>
  <div class="tablewrap"><table>
    <thead><tr><th></th><th>臉書</th><th>591</th></tr></thead>
    <tbody>
      <tr><td>寫明共生、共居</td><td>49%</td><td>19%</td></tr>
      <tr><td>提到公共空間、客廳共用</td><td>68%</td><td>30%</td></tr>
      <tr><td>提到定期打掃</td><td>29%</td><td>10%</td></tr>
      <tr><td>來自一週貼 5 間以上的人</td><td>59%</td><td>26%</td></tr>
      <tr><td>來自只貼 1 間的人</td><td>18%</td><td>49%</td></tr>
      <tr><td>591 較貴／較便宜的雅房寫共生的比例</td><td>—</td><td>24%／7%</td></tr>
    </tbody></table></div>
</section>

<section>
  <h2>用詞</h2>
  <ul class="plain">
    <li><strong>大量貼文者</strong>：一週內貼出 5 間以上房間的人。<strong>專做雅房</strong>：他貼的房間六成以上是雅房。</li>
    <li><strong>去掉重複</strong>：同一人在同一區貼同一種房型、同一個房號（沒有房號就看租金），只算一間。這是這次分析用的簡單做法。</li>
    <li><strong>一般的</strong>：從便宜排到貴，正中間那一間。<strong>便宜的那一批</strong>：排在最前面一成到四分之一。</li>
    <li><strong>和同一區的 591 比</strong>：每間房先和同行政區、同房型的 591 比，再取正中間的差距。</li>
  </ul>
</section>

<section class="caveat">
  <h2>限制</h2>
  <ul class="plain">
    <li>只有一週，而且這週有週末和 12/25 假日。</li>
    <li>大量貼文者是用貼文數量判斷的。一家業者實際的規模，要累積幾個月才看得出來。</li>
    <li>城市之間的差異，有一部分可能來自收了哪些社團。</li>
    <li>臉書的租金是程式從貼文讀出來的，貼文把管理費或水電算進去時會偏高。</li>
    <li>關鍵字比對會漏掉沒寫那些字的貼文，比例是偏低的估計。</li>
    <li>底線的解釋，是拿個別業者公開講的算法去對價格，沒有直接看到這些貼文者的成本。</li>
  </ul>
</section>

<section>
  <h2>參考的業者說法</h2>
  <ul class="plain">
    <li>Tody 陶迪〈想當包租公 一張表教你老房挑出黃金屋〉，天下雜誌書摘，2021：<a href="https://www.cw.com.tw/article/5115555">cw.com.tw/article/5115555</a></li>
    <li>〈另類包租婆淘金術 職業二房東擁30屋月賺45萬〉，鏡週刊，2023：<a href="https://www.mirrormedia.mg/story/20230510money002">mirrormedia.mg/story/20230510money002</a></li>
    <li>〈從上班族到包租公 高材生靠3祕訣月收6位數〉，鏡週刊，2025：<a href="https://www.mirrormedia.mg/story/20250423money001">mirrormedia.mg/story/20250423money001</a></li>
    <li>租寓〈包租代管費用有多少〉：<a href="https://www.zuyou.com.tw/blog/landlordknowhow/chartered-hosting-fee/">zuyou.com.tw</a></li>
    <li>Ddio〈以租代買，需要更多元的二房東模式〉，2019：<a href="https://medium.com/rentea-tuesday/imaging-coop-rental-house-b60efce35b6b">medium.com/rentea-tuesday</a></li>
  </ul>
</section>
</div>

<!-- ============ 附錄：製作過程 ============ -->
<div class="part" id="part-making-of">
<section>
  <h2>這份報告是怎麼做出來的</h2>
  <p>分析和撰寫由 Claude（Anthropic 的 AI 模型）執行，作者 Ddio 提問、審閱、糾正。從第一個問題到上線約兩小時二十分鐘，初版之後作者提了 16 次意見，報告每次都跟著改。這一頁記下改了什麼、為什麼改，並附上作者當時的原話。</p>
  <figure>
    <figcaption>兩個多小時裡的 16 次意見</figcaption>
    <div id="timeline"><svg viewBox="0 0 660 132" role="img" aria-label="12:28 提出第一個問題，12:50 初版，13:40 改成研究報告，14:47 上線；其間作者提了 16 次意見" style="width:100%;height:auto;display:block;font-family:var(--body)"><line x1="20" y1="84" x2="640" y2="84" stroke="#111" stroke-width="1"/><line x1="76.4" y1="84" x2="76.4" y2="89" stroke="#111" stroke-width="1"/><text x="76.4" y="104" font-size="11" fill="#5f5f5f" text-anchor="middle">12:30</text><line x1="189.1" y1="84" x2="189.1" y2="89" stroke="#111" stroke-width="1"/><text x="189.1" y="104" font-size="11" fill="#5f5f5f" text-anchor="middle">13:00</text><line x1="301.8" y1="84" x2="301.8" y2="89" stroke="#111" stroke-width="1"/><text x="301.8" y="104" font-size="11" fill="#5f5f5f" text-anchor="middle">13:30</text><line x1="414.5" y1="84" x2="414.5" y2="89" stroke="#111" stroke-width="1"/><text x="414.5" y="104" font-size="11" fill="#5f5f5f" text-anchor="middle">14:00</text><line x1="527.2" y1="84" x2="527.2" y2="89" stroke="#111" stroke-width="1"/><text x="527.2" y="104" font-size="11" fill="#5f5f5f" text-anchor="middle">14:30</text><line x1="639.9" y1="84" x2="639.9" y2="89" stroke="#111" stroke-width="1"/><text x="639.9" y="104" font-size="11" fill="#5f5f5f" text-anchor="middle">15:00</text><rect x="210.7" y="58" width="2" height="26" fill="#b3261e"/><rect x="218.1" y="58" width="2" height="26" fill="#b3261e"/><rect x="225.7" y="58" width="2" height="26" fill="#b3261e"/><rect x="233.2" y="58" width="2" height="26" fill="#b3261e"/><rect x="240.7" y="58" width="2" height="26" fill="#b3261e"/><rect x="270.8" y="58" width="2" height="26" fill="#b3261e"/><rect x="274.5" y="58" width="2" height="26" fill="#b3261e"/><rect x="282" y="58" width="2" height="26" fill="#b3261e"/><rect x="338.4" y="58" width="2" height="26" fill="#b3261e"/><rect x="372.2" y="58" width="2" height="26" fill="#b3261e"/><rect x="387.2" y="58" width="2" height="26" fill="#b3261e"/><rect x="421.1" y="58" width="2" height="26" fill="#b3261e"/><rect x="424.7" y="58" width="2" height="26" fill="#b3261e"/><rect x="443.5" y="58" width="2" height="26" fill="#b3261e"/><rect x="484.9" y="58" width="2" height="26" fill="#b3261e"/><rect x="507.4" y="58" width="2" height="26" fill="#b3261e"/><line x1="68.8" y1="36" x2="68.8" y2="84" stroke="#111" stroke-width="1"/><text x="68.8" y="14" font-size="13" font-weight="700" fill="#111" text-anchor="middle">第一個問題</text><text x="68.8" y="29" font-size="11" fill="#5f5f5f" text-anchor="middle">12:28</text><line x1="151.5" y1="36" x2="151.5" y2="84" stroke="#111" stroke-width="1"/><text x="151.5" y="14" font-size="13" font-weight="700" fill="#111" text-anchor="middle">初版</text><text x="151.5" y="29" font-size="11" fill="#5f5f5f" text-anchor="middle">12:50</text><line x1="339.3" y1="36" x2="339.3" y2="84" stroke="#111" stroke-width="1"/><text x="339.3" y="14" font-size="13" font-weight="700" fill="#111" text-anchor="middle">改成研究報告</text><text x="339.3" y="29" font-size="11" fill="#5f5f5f" text-anchor="middle">13:40</text><line x1="591.1" y1="36" x2="591.1" y2="84" stroke="#111" stroke-width="1"/><text x="591.1" y="14" font-size="13" font-weight="700" fill="#111" text-anchor="middle">上線</text><text x="591.1" y="29" font-size="11" fill="#5f5f5f" text-anchor="middle">14:47</text><rect x="20" y="118" width="2" height="12" fill="#b3261e"/><text x="28" y="128" font-size="11" fill="#5f5f5f">作者的一次意見</text></svg></div>
    <p class="src">2026/12/26 下午，依對話紀錄的時間。</p>
  </figure>
  <p class="how">能這麼快，是因為資料已經備好：臉書貼文的收集和欄位整理在之前十天做完，591 用的是公開的月資料。</p>
</section>

<section>
  <h2>一、問題換了</h2>
  <p>初版回答的是「臉書和 591 差多少」，結論有四句：量約 591 的三成、地點相同而房型不同、套房和雅房貴兩成多、屋主沒有比較多。</p>
  <ul class="plain">
    <li><strong>「屋主沒有比較多」反駁的是一個沒有人提出的說法。</strong>作者的懷疑一直是「臉書上現在都是共生宅業者」。直接去查，雙北臉書的雅房有一半的貼文自己寫了共生或共居。
      <blockquote class="said">其實我也沒說臉書房東多，我本來就懷疑現在都是共生宅業者</blockquote></li>
    <li><strong>主問題改成「誰在用臉書招租」。</strong>作者先提議把各城市經營臉書的業者寫成一條獨立的軸線，接著把它定為主問題。量和租金的比較退到附錄。
      <blockquote class="said">改一下目前的寫法，讓他更像研究報告，主要問題意識是，誰在用臉書招租。比較接近敘述統計的部分，可以有，但不用是主角。也可以提到幾個有趣，但還沒有嚴謹推論的現象。</blockquote></li>
  </ul>
</section>

<section>
  <h2>二、臉書和 591 不是同一群房子</h2>
  <ul class="plain">
    <li><strong>初版把兩邊當成同一群房子來比價格。</strong>作者指出兩邊未必是同一個母體，可能只有部分交集。
      <blockquote class="said">感覺你假設臉書和 591 都代表同一個母體，但其實不是，我也不確定兩者是否其實只有部分交集</blockquote></li>
    <li><strong>重疊的估計講過頭了。</strong>Claude 接著估出「五到七成在 591 找得到幾乎一樣的」，但這只是有寫坪數的少數貼文裡的比例。換算回全部，每 100 間只有 18 間找得到相似的，而且換一個行政區去找也有兩成配得到。重疊多少，現在放在「還沒有答案的現象」。
      <blockquote class="said">從統計上，雙方各有特色，而且你真的能從資料對到的有限吧</blockquote></li>
    <li><strong>591 的便宜雅房，被說成房東把閒置房間拿出來租。</strong>作者說有，但不是全部。資料裡這些雅房由屋主刊登的只占一半左右。
      <blockquote class="said">591 不一定是房東閒置雅房，有，但不是全部</blockquote></li>
    <li><strong>只讀了一邊的文字。</strong>臉書看的是貼文內容，591 只看了欄位，等於拿臉書的關鍵字去比 591 的空白。補讀 591 的標題和說明後，591 的雅房也有寫共生的：新北是 19%，臉書是 49%。
      <blockquote class="said">你有去分析 591 的物件說明嗎</blockquote></li>
    <li><strong>摘要的圖原本只畫臉書。</strong>當時第一句結論是「多數是大量貼文的人，不是個人」。作者要求加上 591 對照，結果 591 也一樣：一週貼 5 間以上的帳號，台北臉書占 61%，591 占 63%。這句改成「這點和 591 一樣」，臉書真正不同的是專做雅房的業者。
      <blockquote class="said">摘要視覺化很棒，可以做和 591 對照嗎</blockquote></li>
  </ul>
</section>

<section>
  <h2>三、「拆成雅房有沒有比較貴」改了七次</h2>
  <ul class="plain">
    <li><strong>起點是一個詮釋。</strong>臉書連便宜的雅房都比 591 貴。作者指出這表示業者開價有門檻，和營運成本有關。
      <blockquote class="said">方法論詮釋不對，p25 雅房臉書高比較多，應該表示臉書的業者，開價有基本門檻？應該和營運成本有關</blockquote></li>
    <li><strong>成本的假設錯了。</strong>起初假設業者用市價承租、再賺兩成，算出來的門檻和實際價格對不上。作者要 Claude 去讀業者公開的說法；業者講的是用市價六到八折承租，照這個算就對得起來。</li>
    <li><strong>門檻畫成一個固定金額。</strong>作者指出業者付給房東的租金跟著地段走。改成各行政區整層公寓平均每房的租金。
      <blockquote class="said">賠錢線為何是固定的？應該是相對於原本的租金？</blockquote></li>
    <li><strong>「行情的幾折」太抽象。</strong>作者的說法是：房間加起來應該高過整層原本的租金，誰來做都一樣。圖改成一條一比一的線，文字用松山區的例子說明。
      <blockquote class="said">這個概念有點抽象，原則上分租雅房加起來，應該要高過那層公寓原本租金才對，不管是什麼業者或屋主都是如此</blockquote></li>
    <li><strong>基準偏高。</strong>圖用的是各區一般的整層公寓，但作者指出共生宅通常拿屋況差的房子，起始租金本來就低。所以圖上的差距是低估的，另外用便宜那一批當基準算了一次。
      <blockquote class="said">共生宅的特點是，通常會拿狀況差的房子，起始租金就會低</blockquote></li>
    <li><strong>同一條線被拿去量 591 的雅房。</strong>得出「591 台北有六成做不到」，還附了三個解釋。作者指出出租整層和出租雅房的不是同一種屋主：591 上本來就以雅房刊登的，多半是一直在分租的房子，成本結構不同。這個比較和三個解釋都刪掉，591 的雅房只另外描述。
      <blockquote class="said">你的方法有問題，會出租整層的，和出租雅房的，本來就不是同一種屋主，無法直接比較</blockquote></li>
    <li><strong>臉書的雅房也不全是整層拆開的。</strong>再分成「整層拆開的」和「個人分租」，只有前者和整層租金比。這個分類靠三個跡象判斷，沒有人工抽查過。</li>
  </ul>
</section>

<section>
  <h2>四、寫法</h2>
  <ul class="plain">
    <li><strong>先講發現，再講怎麼比。</strong>初版每一節都先交代方法。作者要求反過來，讀者才能判斷這一節要不要讀。
      <blockquote class="said">不夠白話，你都先講方法論，才講發現，應該要反過來，才能讓讀者判斷這節他想不想讀</blockquote></li>
    <li><strong>版面。</strong>第一版圖表用了圓角和粗框線，作者說這是 AI 常見的樣子，改成接近報導的樣式。
      <blockquote class="said">你出現了 AI 常用的圓角 + 粗 border，給我更接近專業報導的樣式風格</blockquote></li>
    <li><strong>不寫分析者的考量。</strong>文中有六處像「這個比法不適用於 591 的雅房」這樣的句子，講的是怎麼比、為什麼這樣比。作者指出這不是對讀者說話的方式，都改成直接講結果。
      <blockquote class="said">你把自己的思考過程寫進去了，這個不是對讀者說話的方式</blockquote></li>
  </ul>
</section>

<section>
  <h2>這些修改的共同點</h2>
  <ul class="plain">
    <li><strong>多數是資料裡沒有寫的前提。</strong>誰會把房子整層出租、共生宅拿什麼樣的房子、業者用幾折承租，這些都不在欄位裡。模型拿到數字就照字面比；知道這個行業怎麼運作的人，才看得出哪兩個數字不能放在一起。</li>
    <li><strong>其餘是漏做的對照。</strong>只讀一邊的文字、只畫一邊的圖。補上之後，兩個原本像是臉書特色的結論，變成兩邊都有。</li>
    <li><strong>沒有變的。</strong>台中大量貼文者的套房比同區 591 貴，這個發現從第一輪分析到最後都在。</li>
  </ul>
</section>

<section class="caveat">
  <h2>沒有放進報告的</h2>
  <ul class="plain">
    <li><strong>把雙北依行政區分成幾個次市場。</strong>試算過，一週的資料不夠把分組定下來。</li>
    <li><strong>分析程式。</strong>程式讀的是臉書貼文原文，原文不公開，外人無法重跑；其中一半是上面被放棄的比法。報告用到的彙總數字在<a href="https://github.com/ddio/ddio-lab/tree/main/projects/fb-rental-first-look/data">倉庫</a>裡。</li>
  </ul>
</section>

<section>
  <h2>這一頁是怎麼寫的</h2>
  <p>這一頁也是 Claude 寫的：從當天的對話紀錄找出作者的每一次意見，整理成上面的轉折，再由作者審閱。做法寫成了一份可以重複使用的說明，和這次整理出來的幾條分析檢查，都放在倉庫裡。</p>
  <ul class="plain">
    <li><a href="https://github.com/ddio/ddio-lab/blob/main/.claude/skills/making-of/SKILL.md">製作過程頁的寫法（making-of skill）</a></li>
    <li><a href="https://github.com/ddio/ddio-lab/blob/main/CLAUDE.md">分析前與分析中的檢查（CLAUDE.md）</a></li>
  </ul>
</section>
</div>

<footer class="foot">本報告以 <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hant">CC BY-SA 4.0</a> 授權分享。資料來自<a href="https://rentalhouse.g0v.ddio.io/">開放台灣民間租屋資料</a>。原始碼：<a href="https://github.com/ddio/ddio-lab">github.com/ddio/ddio-lab</a></footer>
</main>
<script>
const DATA=__DATA__;
const CITIES=['台北市','新北市','台中市','高雄市','桃園市','台南市'];
const css=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const NS='http://www.w3.org/2000/svg';
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!=null)e.textContent=text;return e}
function svg(w,h){return el('svg',{viewBox:`0 0 ${w} ${h}`,role:'img'})}
function tip(node,t){node.appendChild(el('title',{},t));return node}

// 1. 方格圖：臉書與 591 並排
(function(){
  const keys=[['room','--c-room','專做雅房的大量貼文者'],['big','--c-big','其他大量貼文者'],['mid','--c-mid','貼 3–4 間的人'],['one','--c-one','只貼一兩間的人']];
  const box=document.getElementById('waffles'); let rows='';
  function split(w){const raw=keys.map(k=>w[k[0]]); const fl=raw.map(Math.floor); const rest=100-fl.reduce((a,b)=>a+b,0);
    raw.map((v,i)=>[v-fl[i],i]).sort((a,b)=>b[0]-a[0]).slice(0,rest).forEach(x=>fl[x[1]]++); return fl}
  function grid(c,src,fl){let cells=''; keys.forEach((k,i)=>{for(let j=0;j<fl[i];j++)cells+=`<i style="background:var(${k[1]})" title="${c} ${src}｜${k[2]} ${fl[i]}%"></i>`}); return `<div class="grid">${cells}</div>`}
  CITIES.forEach(c=>{
    const f=DATA.who[c], b=DATA.who591[c]; const ff=split(f), bf=split(b);
    const d=document.createElement('div'); d.className='waffle';
    d.innerHTML=`<h4>${c}</h4><div class="pair"><div><span>臉書</span>${grid(c,'臉書',ff)}<p>${f.people.toLocaleString()} 人貼出 ${f.n.toLocaleString()} 間</p></div><div><span>591</span>${grid(c,'591',bf)}<p>${b.people.toLocaleString()} 人貼出 ${b.n.toLocaleString()} 間</p></div></div>`; box.appendChild(d);
    rows+=`<tr><td>${c} 臉書</td>${ff.map(v=>`<td>${v}%</td>`).join('')}<td>${f.people.toLocaleString()}</td><td>${f.n.toLocaleString()}</td></tr><tr><td>${c} 591</td>${bf.map(v=>`<td>${v}%</td>`).join('')}<td>${b.people.toLocaleString()}</td><td>${b.n.toLocaleString()}</td></tr>`;
  });
  document.getElementById('waffle-table').innerHTML=`<table><thead><tr><th></th><th>專做雅房的大量貼文者</th><th>其他大量貼文者</th><th>貼 3–4 間</th><th>只貼一兩間</th><th>帳號數</th><th>房間數</th></tr></thead><tbody>${rows}</tbody></table>`;
})();

// 2. 每個大量貼文者的規模（點狀圖，對數橫軸）
(function(){
  const W=720,L=64,R=24,rowH=86,T=8,H=T+rowH*CITIES.length+34; const s=svg(W,H);
  const x=v=>L+(Math.log(v)-Math.log(5))/(Math.log(200)-Math.log(5))*(W-L-R);
  [5,10,20,50,100,200].forEach(t=>{s.appendChild(el('line',{x1:x(t),x2:x(t),y1:T,y2:H-30,stroke:css('--rule'),'stroke-width':1}));s.appendChild(el('text',{x:x(t),y:H-12,'text-anchor':'middle','font-size':12,fill:css('--muted')},t+' 間'))});
  CITIES.forEach((c,i)=>{
    const cy=T+rowH*i+rowH/2; s.appendChild(el('text',{x:0,y:cy+4,'font-size':13,'font-weight':500},c));
    const cols={}; DATA.ops[c].slice().sort((a,b)=>a[0]-b[0]).forEach(o=>{
      const px=Math.round(x(o[0])/9)*9; const k=cols[px]=(cols[px]||0)+1; const off=(k%2?1:-1)*Math.floor(k/2)*7.6;
      tip(s.appendChild(el('circle',{cx:px,cy:cy+off*0.62,r:3.4,fill:css(o[1]?'--c-room':'--c-big'),stroke:'#fff','stroke-width':1.5})),`${c}｜一週 ${o[0]} 間｜${o[1]?'專做雅房':'套房、整層或混合'}`);
    });
  });
  const top=DATA.ops['台中市'][0][0]; s.appendChild(el('text',{x:x(top)-8,y:T+rowH*2+rowH/2-14,'text-anchor':'end','font-size':12},'最大一家 '+top+' 間'));
  document.getElementById('strip').appendChild(s);
})();

// 共用：對照點圖（591 vs 臉書）
function dumbbell(id,rows,max,unit){
  const W=720,L=250,R=46,rowH=34,T=6,H=T+rowH*rows.length+26; const s=svg(W,H); const x=v=>L+34+v/max*(W-L-R-34);
  for(let t=0;t<=max;t+=max/4){s.appendChild(el('line',{x1:x(t),x2:x(t),y1:T,y2:H-24,stroke:css('--rule')}));s.appendChild(el('text',{x:x(t),y:H-8,'text-anchor':'middle','font-size':12,fill:css('--muted')},t+unit))}
  rows.forEach((r,i)=>{const y=T+rowH*i+rowH/2; const [name,fb,b5]=r;
    s.appendChild(el('text',{x:L-12,y:y+4,'text-anchor':'end','font-size':13},name));
    s.appendChild(el('line',{x1:x(Math.min(fb,b5)),x2:x(Math.max(fb,b5)),y1:y,y2:y,stroke:css('--rule'),'stroke-width':2}));
    tip(s.appendChild(el('circle',{cx:x(b5),cy:y,r:6,fill:css('--b591'),stroke:'#fff','stroke-width':2})),`${name}｜591 ${b5}${unit}`);
    tip(s.appendChild(el('circle',{cx:x(fb),cy:y,r:6,fill:css('--fb'),stroke:'#fff','stroke-width':2})),`${name}｜臉書 ${fb}${unit}`);
    const fbRight=fb>=b5;
    s.appendChild(el('text',{x:x(fb)+(fbRight?10:-10),y:y+4,'text-anchor':fbRight?'start':'end','font-size':12,'font-weight':700},fb+unit));
    s.appendChild(el('text',{x:x(b5)+(fbRight?-10:10),y:y+4,'text-anchor':fbRight?'end':'start','font-size':12,fill:css('--muted')},b5+unit));
  });
  document.getElementById(id).appendChild(s);
}
dumbbell('dumb',[['貼文寫明共生、共居',50,25],['提到公共空間、客廳共用',67,20],['提到定期打掃',28,5],['來自一週貼 5 間以上的人',53,24],['來自只貼 1 間的人',18,54],['位在中間樓層（非一樓、頂樓）',82,47],['位在松山區',19,7],['位在士林、北投',3,13]],100,'%');
dumbbell('mix',[['整層住家占比',37,58],['套房占比',33,39],['雅房占比',12,2],['有寫租金',98.5,100],['有寫行政區',96,100],['有寫坪數',35,100]],100,'%');

// 3. 貼文字樣（小倍數橫條）
(function(){
  const groups=[['台北 專做雅房（33 家）','--c-room',[['服務費',59],['租金補貼',58],['共生、共居',47],['可短租',41],['電梯',34],['免仲介費',29],['可養寵物',25],['限女',10]]],
                ['台中 套房為主（28 家）','--c-big',[['服務費',93],['電梯',71],['租金補貼',56],['可養寵物',34],['代管、包租公司',31],['整棟',11],['免仲介費',2],['共生、共居',0]]],
                ['高雄 整層為主（25 家）','--c-big',[['代管、包租公司',95],['電梯',55],['服務費',54],['租金補貼',49],['可短租',45],['可養寵物',27],['免仲介費',2],['共生、共居',0]]]];
  const wrap=document.getElementById('words'); wrap.style.display='grid'; wrap.style.gridTemplateColumns='repeat(auto-fit,minmax(13.5rem,1fr))'; wrap.style.gap='1rem 1.2rem';
  groups.forEach(g=>{const W=260,L=104,rowH=24,H=rowH*g[2].length+4; const s=svg(W,H); const d=document.createElement('div');
    d.innerHTML=`<div style="font-size:.88rem;font-weight:700;margin-bottom:.3rem">${g[0]}</div>`;
    g[2].forEach((r,i)=>{const y=i*rowH+4; s.appendChild(el('text',{x:L-8,y:y+13,'text-anchor':'end','font-size':12},r[0]));
      const w=Math.max(1,r[1]/100*(W-L-40)); tip(s.appendChild(el('rect',{x:L,y:y+2,width:w,height:14,fill:css(g[1])})),`${g[0]}｜${r[0]} ${r[1]}%`);
      s.appendChild(el('text',{x:L+w+6,y:y+13,'font-size':12,fill:css('--muted')},r[1]+'%'))});
    d.appendChild(s); wrap.appendChild(d)});
})();

// 4. 臉書雅房開價相對同區整層公寓每房租金
(function(){
  const box=document.getElementById('hist'); box.style.display='grid'; box.style.gridTemplateColumns='repeat(auto-fit,minmax(17rem,1fr))'; box.style.gap='1.2rem 2rem';
  const B1={'台北市':77,'新北市':92};
  ['台北市','新北市'].forEach(c=>{
    const b=DATA.split[c+'|整層拆開的']; const W=360,L=6,R=6,half=110,T=24,H=T+half+22; const s=svg(W,H);
    const n=b.hist.length, bw=(W-L-R)/n; const x=v=>L+(v-0.4)/0.1*bw; const mx=Math.max(...b.hist.map(v=>v/b.n));
    s.appendChild(el('rect',{x:x(0.6),y:T,width:x(0.8)-x(0.6),height:half,fill:css('--band')}));
    b.hist.forEach((v,i)=>{const h=v/b.n/mx*(half-6); tip(s.appendChild(el('rect',{x:L+i*bw+1,y:T+half-h,width:bw-2,height:Math.max(h,0.5),fill:css('--fb')})),`${c} 臉書｜每房租金的 ${(0.4+i*0.1).toFixed(1)}–${(0.5+i*0.1).toFixed(1)} 倍：${(100*v/b.n).toFixed(0)}%`)});
    s.appendChild(el('line',{x1:L,x2:W-R,y1:T+half,y2:T+half,stroke:css('--rule')}));
    [[0.5,'0.5 倍'],[1.0,'1 倍'],[1.5,'1.5 倍']].forEach(t=>s.appendChild(el('text',{x:x(t[0]),y:T+half+16,'text-anchor':'middle','font-size':11,fill:css('--muted')},t[1])));
    s.appendChild(el('line',{x1:x(1.0),x2:x(1.0),y1:T-6,y2:T+half,stroke:css('--ink'),'stroke-width':2}));
    s.appendChild(el('text',{x:L,y:12,'font-size':13,'font-weight':700},c));
    s.appendChild(el('text',{x:W-R,y:12,'text-anchor':'end','font-size':11,fill:css('--muted')},'高過整層租金 '+B1[c]+'%'));
    const d=document.createElement('div'); d.appendChild(s); box.appendChild(d);
  });
})();

// 5. 台中套房的租金差距
(function(){
  const rows=[['一週貼 20 間以上的人（占 68%）',39,'--c-big'],['其他貼文者（占 32%）',8,'--c-mid']]; const W=720,L=250,rowH=40,H=rowH*rows.length+26; const s=svg(W,H); const x=v=>L+v/50*(W-L-60);
  [0,10,20,30,40,50].forEach(t=>{s.appendChild(el('line',{x1:x(t),x2:x(t),y1:0,y2:H-24,stroke:css('--rule')}));s.appendChild(el('text',{x:x(t),y:H-8,'text-anchor':'middle','font-size':12,fill:css('--muted')},(t?'+':'')+t+'%'))});
  rows.forEach((r,i)=>{const y=i*rowH+8; s.appendChild(el('text',{x:L-12,y:y+16,'text-anchor':'end','font-size':13},r[0]));
    tip(s.appendChild(el('rect',{x:x(0),y:y,width:x(r[1])-x(0),height:24,fill:css(r[2])})),`${r[0]}｜比同區 591 高 ${r[1]}%`);
    s.appendChild(el('text',{x:x(r[1])+8,y:y+17,'font-size':13,'font-weight':700},'高 '+r[1]+'%'))});
  document.getElementById('tcbar').appendChild(s);
})();

// 6. 量
(function(){
  const rows=[['台中市',9625,3187],['新北市',4814,1225],['台北市',4673,1444],['桃園市',3268,347],['高雄市',1785,725],['台南市',1124,348]]; const W=720,L=64,rowH=40,H=rowH*rows.length; const s=svg(W,H); const x=v=>v/10000*(W-L-70);
  rows.forEach((r,i)=>{const y=i*rowH+4; s.appendChild(el('text',{x:0,y:y+20,'font-size':13,'font-weight':500},r[0]));
    [[r[1],'--b591',0,'591'],[r[2],'--fb',16,'臉書']].forEach(q=>{tip(s.appendChild(el('rect',{x:L,y:y+q[2],width:Math.max(2,x(q[0])),height:13,fill:css(q[1])})),`${r[0]}｜${q[3]} ${q[0].toLocaleString()} 間`);
      s.appendChild(el('text',{x:L+x(q[0])+6,y:y+q[2]+11,'font-size':12,fill:css('--muted')},q[0].toLocaleString()))})});
  document.getElementById('vol').appendChild(s);
})();

// 分頁
(function(){
  const ids=['summary','who','coliving','taichung','open','appendix','making-of']; document.documentElement.classList.add('js');
  function show(){let h=(location.hash||'').slice(1); if(ids.indexOf(h)<0)h='summary';
    ids.forEach(i=>{document.getElementById('part-'+i).classList.toggle('on',i===h); const a=document.querySelector('.tabs a[data-tab="'+i+'"]'); if(i===h)a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current')})}
  document.addEventListener('click',e=>{const a=e.target.closest('a[data-tab],a[data-go]'); if(!a)return; e.preventDefault(); location.hash=a.dataset.tab||a.dataset.go; show(); window.scrollTo(0,0)});
  addEventListener('hashchange',show); show();
})();
</script>
</body>
</html>
'''
open(os.path.join(HERE,'_single.html'),'w',encoding='utf-8').write(HTML.replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
print(len(HTML))
