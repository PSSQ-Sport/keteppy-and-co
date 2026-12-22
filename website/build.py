"""Builds index.html for the Keteppy & Co. store page. Usage: python3 build.py LOGO.svg OUT.html"""
import re,sys
d=list(dict.fromkeys(re.findall(r'<path[^>]* d="([^"]+)"',open(sys.argv[1]).read())))
assert len(d)==3
K,W,C=sorted(d,key=len)[0],max(d,key=len),None
C=[x for x in d if x not in(K,W)][0]
petals=lambda f='':'<g%s><circle cx="50" cy="21" r="19"/><circle cx="75" cy="35.500" r="19"/><circle cx="75" cy="64.500" r="19"/><circle cx="50" cy="79" r="19"/><circle cx="25" cy="64.500" r="19"/><circle cx="25" cy="35.500" r="19"/><circle cx="50" cy="50" r="26"/></g>'%f
# 100x100 drawings: p pink, a aqua, k black, w white
art={
'round':'<rect class="k" x="43" y="14" width="14" height="13" rx="2"/><rect class="w" x="40" y="26" width="20" height="7" rx="2"/><circle class="w" cx="50" cy="60" r="28"/><path class="p" d="M23.500 56q13-7 26.500 0t26.500 0a27 27 0 0 1-53 8z"/><circle class="k" cx="50" cy="65" r="8"/><path class="w" d="M31 50a22 22 0 0 1 9-11l2 3a18 18 0 0 0-7 9z" opacity=".8"/>',
'tall':'<rect class="p" x="40" y="8" width="20" height="20" rx="3"/><rect class="w" x="43" y="27" width="14" height="6"/><rect class="w" x="29" y="32" width="42" height="58" rx="7"/><path class="a" d="M34 50h32v31a4 4 0 0 1-4 4H38a4 4 0 0 1-4-4z"/><rect class="k" x="39" y="58" width="22" height="16" rx="2"/>',
'spray':'<path class="k" d="M44 18h16v10H44zM60 20h9v5h-9z"/><rect class="w" x="42" y="27" width="16" height="6"/><path class="p" d="M38 33h24q14 10 14 30T64 90H36Q24 83 24 63t14-30z"/><path class="w" d="M36 46h28v26H36z"/><path class="k" d="M41 54h18v3H41zM44 61h12v3H44z"/>',
'dress':'<path class="p" d="M38 10h5q7 10 14 0h5l3 20-5 14q15 20 20 44-30 8-60 0 5-24 20-44l-5-14z"/><path class="k" d="M39 41h22l1 6H38z"/><path class="w" d="M36 62a3 3 0 1 0 .1 0M52 58a3 3 0 1 0 .1 0M64 70a3 3 0 1 0 .1 0M46 75a3 3 0 1 0 .1 0M30 79a3 3 0 1 0 .1 0"/>',
'top':'<path class="a" d="M36 18q14 11 28 0l24 14-9 20-11-5v38H32V47l-11 5-9-20z"/><path class="k" d="M36 18q14 11 28 0l3 2q-17 15-34 0z"/><g transform="translate(37 47) scale(.26)" class="p">'+petals()+'</g>',
'pants':'<path class="k" d="M30 12h40l9 76H56l-6-44-6 44H21z"/><path class="p" d="M30 12h40l1 8H29z"/><path class="w" d="M34 25l-2 12 8-3 1-9zM66 25l2 12-8-3-1-9z" opacity=".9"/>',
'tote':'<path fill="none" stroke="#111" stroke-width="5" d="M35 42V28a15 15 0 0 1 30 0v14"/><path class="w" d="M20 36h60l6 52H14z"/><g transform="translate(33 45) scale(.35)" class="p">'+petals()+'</g>',
'shades':'<path class="k" d="M6 36h88v8h-4q0 26-19 26-16 0-18-22h-6q-2 22-18 22Q10 70 10 44H6z"/><path class="p" d="M16 44h25q0 20-12 20-13 0-13-20zM59 44h25q0 20-13 20-12 0-12-20z"/><path class="w" d="M20 47h7l-6 9zM63 47h7l-6 9z"/>',
'clip':'<path class="a" d="M14 60q0-28 36-28t36 28q-6 6-10 0-4 8-10 0-5 8-10 0-6 8-12 0-5 8-10 0-6 8-10 0-4 6-10 0z"/><path class="k" d="M40 32l-6-14h9l7 11 7-11h9l-6 14z"/><path class="w" d="M26 48q8-9 20-10l1 4q-10 1-17 8z"/>',
}
sections=[
('perfumes','Perfumes','Scents for every day and for dressing up. The first bottles will be shown here.',[('round','Everyday scent'),('tall','Evening scent'),('spray','Light body spray')]),
('clothes','<span>Ready-to-wear</span> clothes','Pieces you can put on and go. Sizes and colors will be listed with each one.',[('dress','Printed dress'),('top','Casual top'),('pants','Wide-leg pants')]),
('more','Other finds','Bags, accessories and other extras to finish a look.',[('tote','Tote bag'),('shades','Sunglasses'),('clip','Hair clip')]),
]
def item(a,n): return f'<li><svg viewBox="0 0 100 100" aria-hidden="true"><use href="#fl" class="petal"/><g class="pop"><use href="#{a}" x="15" y="15" width="70" height="70"/></g></svg><div><h3>{n}</h3><p>Sample item. Photo and price coming soon.</p></div></li>'
secs=''.join(f'<section id="{i}" class="band"><div class="in"><header><h2>{t}</h2><p>{p}</p></header><ul>{"".join(item(*x) for x in it)}</ul></div></section>' for i,t,p,it in sections)
syms=''.join(f'<symbol id="{k}" viewBox="0 0 100 100">{v}</symbol>' for k,v in art.items())
word=''.join(f'<use href="#wd" x="{i}" y="{i}" class="p"/>' for i in range(14,0,-1))
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Keteppy &amp; Co.</title>
<meta name="claude:search" content="Opening-soon storefront page for Keteppy &amp; Co., a small online shop for the Philippines. Visitors browse sample perfumes, ready-to-wear clothes and other finds; ordering is not open yet. Bold aqua, black and pink with a flower logo and flat drawings. Also: shop landing page, online store, boutique website.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&family=Shrikhand&display=swap">
<style>
:root{{color-scheme:light;--a:#5ce1e0;--p:#ff3d94;--k:#111}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--a);color:var(--k);font:17px/1.5 Figtree,system-ui,sans-serif;overflow-x:clip}}
.p{{fill:var(--p)}}.a{{fill:var(--a)}}.k{{fill:var(--k)}}.w{{fill:#fff}}
.band{{padding:clamp(44px,6vw,84px) max(5vw,16px)}}.in{{max-width:1240px;margin:auto}}
h1,h2,h3,p,ul{{margin:0;padding:0}}
h2{{font:400 clamp(34px,5vw,52px)/1.05 Shrikhand,Georgia,serif;text-wrap:balance}}
h2 span{{white-space:nowrap}}h3{{font-size:21px;line-height:1.2;font-weight:700}}
a{{color:inherit}}a:focus-visible{{outline:3px solid var(--k);outline-offset:3px}}
nav{{background:var(--k);color:#fff;padding:4px max(5vw,16px)}}
nav .in{{display:flex;flex-wrap:wrap;justify-content:center;column-gap:clamp(18px,4vw,40px)}}
nav a{{display:flex;align-items:center;min-height:44px;text-decoration:none;font-weight:600}}nav a:hover{{color:var(--a)}}nav a:focus-visible{{outline-color:var(--a)}}
.hero{{padding-block:clamp(28px,4vw,56px);overflow:clip}}
.hero .in{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:center}}
h1 svg,.scene{{display:block;width:100%;height:auto;overflow:visible}}
.hero p{{font-size:clamp(18px,2vw,21px);margin:26px 0 22px;max-width:32em}}
.btn{{display:inline-flex;align-items:center;min-height:52px;padding:10px 26px;background:var(--k);color:#fff;font-weight:700;text-decoration:none;border-radius:99px;box-shadow:5px 5px 0 var(--p)}}.btn:hover{{transform:translate(2px,2px);box-shadow:3px 3px 0 var(--p)}}
#perfumes{{background:var(--p)}}#clothes{{background:#fff}}#more{{background:var(--a)}}
section header{{display:grid;grid-template-columns:auto minmax(0,24em);justify-content:space-between;align-items:end;gap:12px 40px;margin-bottom:clamp(24px,4vw,44px)}}
ul{{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(18px,3vw,48px)}}
li svg{{display:block;width:100%;height:auto;margin-bottom:16px}}
.petal{{fill:var(--a)}}#clothes li:nth-child(even) .petal,#more .petal{{fill:var(--p)}}
.pop{{filter:drop-shadow(1.6px 1.6px 0 #111)}}
#open{{background:var(--k);color:#fff}}#open .in{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px 56px;align-items:center}}#open h2{{color:var(--a)}}#open p+p{{margin-top:12px}}
footer{{background:var(--p);padding:22px max(5vw,16px)}}footer .in{{display:flex;flex-wrap:wrap;gap:4px 24px;justify-content:space-between;align-items:center}}footer b{{font:400 24px/1.3 Shrikhand,Georgia,serif}}
@media(max-width:620px){{.hero .in,#open .in,section header{{grid-template-columns:minmax(0,1fr)}}.scene{{width:88%;margin:auto}}
ul{{grid-template-columns:minmax(0,1fr);gap:14px}}li{{display:grid;grid-template-columns:42% minmax(0,1fr);gap:18px;align-items:center}}li svg{{margin:0}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><symbol id="fl" viewBox="0 0 100 100">{petals()}</symbol>{syms}<path id="wd" d="{W}"/></defs></svg>
<nav aria-label="Shop sections"><div class="in"><a href="#perfumes">Perfumes</a><a href="#clothes">Clothes</a><a href="#more">Other finds</a></div></nav>
<main><div class="band hero"><div class="in"><div>
<h1><svg viewBox="110 765 1262 455" role="img" aria-label="Keteppy &amp; Co.">{word}<use href="#wd" class="k"/><path class="k" d="{C}"/></svg></h1>
<p>Perfumes, ready-to-wear clothes and other pretty finds, for shoppers in the Philippines. Opening soon.</p>
<a class="btn" href="#perfumes">See what’s coming</a></div>
<svg class="scene" viewBox="0 0 100 100" role="img" aria-label="A dress, a perfume bottle and a tote bag on a pink flower">
<use href="#fl" class="k" x="2.500" y="2.500"/><use href="#fl" class="p"/>
<g class="pop"><use href="#top" x="8" y="14" width="44" height="44"/></g>
<g class="pop"><use href="#tote" x="54" y="38" width="42" height="42"/></g>
<g class="pop"><use href="#round" x="18" y="34" width="56" height="56"/></g></svg>
</div></div>
{secs}
<section id="open" class="band"><div class="in"><h2>The shop opens soon</h2><div><p>Ordering and payment are not switched on yet, and the items above are samples to show how the shelves will look.</p><p>Real photos, prices, delivery details and a way to message the shop will be added here before opening.</p></div></div></section></main>
<footer><div class="in"><b>keteppy &amp; co.</b><span>Perfumes, clothes and other finds</span></div></footer>
</body></html>'''.replace('A dress, a perfume','A top, a perfume')
open(sys.argv[2],'w').write(html)
