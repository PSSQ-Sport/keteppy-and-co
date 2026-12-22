"""Adds the sample ordering steps to the store page. Usage: python3 add-ordering.py STORE-PAGE.html OUT.html [SHOP.json]
The shop's chat and social media accounts are read from shop.json beside this file."""
import json,os,re,sys
shop=json.load(open(sys.argv[3] if len(sys.argv)>3 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'shop.json')))
# whatsapp: country code and number, digits only (63... for the Philippines). messenger: the name after m.me/ or facebook.com/
wa,ms=shop['whatsapp'],shop['messenger']
assert re.fullmatch(r'([1-9]\d{7,14})?',wa),'whatsapp must be the full number with country code, digits only'
assert re.fullmatch(r'[\w.-]*',ms,re.A),'messenger must be only the account name, not a link'
social={k:v for k,v in shop['social'].items() if v}
assert all(re.fullmatch(r'https://[^\s"<>]+',v) for v in social.values()),'social links must be full https:// addresses'
connected=bool(wa or ms)
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# id, sample price in pesos, has sizes
prices={'Everyday scent':350,'Evening scent':450,'Light body spray':200,'Printed dress':600,'Casual top':300,'Wide-leg pants':500,'Tote bag':250,'Sunglasses':200,'Hair clip':50}
# sample promo prices in pesos; these items also appear under Promotions
promos={'Evening scent':360,'Casual top':240,'Tote bag':200}
sized={'Printed dress','Casual top','Wide-leg pants'}
for n,p in prices.items():
    i=n.lower().replace(' ','-')
    size=f'<label for="size-{i}">Size</label><select id="size-{i}"><option>S<option selected>M<option>L<option>XL</select>' if n in sized else ''
    q=promos.get(n)
    price=f'<s aria-label="Old price ₱{p}">₱{p}</s> <strong>₱{q}</strong> sample promo price' if q else f'<strong>₱{p}</strong> sample price'
    was=f' data-was="{p}"' if q else ''
    r(f'<h3>{n}</h3><p>Sample item. Photo and price coming soon.</p>',f'<h3>{n}</h3><p>{price}</p><div class="buy">{size}<button class="btn add" data-n="{n}" data-p="{q or p}"{was} aria-label="Add {n} to basket">Add</button></div>')
# the Promotions section repeats the promo items' cards, with their own ids for the size boxes
cards=[next(c for c in re.findall(r'<li>.*?</li>',s) if f'<h3>{n}</h3>' in c) for n in promos]
cards=''.join(c.replace('"size-','"promo-size-').replace('<div><h3>','<div><span class="tag">Promo</span><h3>') for c in cards)
r('<section id="perfumes"',f'<section id="promotions" class="band"><div class="in"><header><h2>Promotions</h2><p>Sample promos to show how this will look. The promo price is used in your basket.</p></header><ul>{cards}</ul></div></section><section id="perfumes"')
r('<a href="#perfumes">Perfumes</a>','<a href="#promotions">Promotions</a><a href="#perfumes">Perfumes</a>')
r('<title>Keteppy &amp; Co.</title>','<title>Keteppy &amp; Co. order preview</title>')
s=re.sub(r'(<meta name="claude:search" content=")[^"]*','\\1Preview of how ordering could work at Keteppy &amp; Co., a small online shop. Tap sample perfumes, clothes and accessories, see a basket with a peso total, fill in delivery details and walk through a GCash step. No order is sent and no payment is taken. Bold aqua, black and pink. Also: checkout demo, shopping cart mock-up.',s)
r('Opening soon.</p>','</p>')
r('See what’s coming','Start choosing')
r('<nav aria','<p class="note">Preview only. Prices are samples'+(', so please don’t order or pay yet.' if connected else ', no order is sent and no payment is taken.')+'</p><nav aria')
r('Other finds</a></div></nav>','Other finds</a><button id="open-basket" type="button">Basket <b id="count">0</b></button></div></nav>')
a=s.index('<section id="open"');b=s.index('</section>',a)
s=s[:a]+'''<section id="open" class="band"><div class="in"><h2>How ordering works</h2><ol><li><b>Choose.</b> Tap the items you like and send your order to the shop by Messenger or WhatsApp.</li><li><b>Pay.</b> Send the total by GCash.</li><li><b>Receive.</b> The shop prepares your delivery.</li></ol></div>'''+s[b:]
links=''.join(f'<a class="btn" href="{v.replace('&','&amp;')}" target="_blank" rel="noopener">{k}</a>' for k,v in social.items()) or ''.join(f'<span class="btn soon">{k}</span>' for k in shop['social'])
follow='See new arrivals and promos on our pages.' if social else 'The shop’s social media links will go here. They are not added yet.'
r('</main>',f'<section id="follow" class="band"><div class="in"><header><h2>Follow us</h2><p>{follow}</p></header><div class="links">{links}</div></div></section></main>')
r('</style>','''
.note{background:#fff;text-align:center;padding:8px 16px;font-size:15px;font-weight:600}
nav{position:sticky;top:0;z-index:2}section{scroll-margin-top:52px}@media(max-width:620px){section{scroll-margin-top:92px}}
#promotions{background:#fff}#promotions li:nth-child(n+2) .petal{fill:var(--p)}
#follow{background:var(--a)}.links{display:flex;flex-wrap:wrap;gap:16px}.soon{background:#fff;color:var(--k);border:2px dashed var(--k);box-shadow:none}.soon:hover{box-shadow:none}
.tag{display:inline-block;background:var(--k);color:#fff;font-size:14px;font-weight:700;line-height:1.4;padding:3px 12px;border-radius:99px;margin-bottom:8px}
button,select,input,textarea{font:inherit;color:inherit}button{cursor:pointer}
#open-basket{border:0;background:var(--p);color:var(--k);font-weight:700;min-height:36px;padding:4px 14px;margin-block:4px;border-radius:99px}
.buy{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:10px}
.btn{border:0}.btn:hover{transform:none;box-shadow:3px 3px 0 var(--p)}.add{min-height:44px;padding:6px 22px;box-shadow:none}.add:hover{box-shadow:none}
select,input,textarea{background:#fff;color:var(--k);border:2px solid var(--k);border-radius:10px;min-height:44px;padding:8px 10px;font-size:16px}
:is(button,select,input,textarea):focus-visible{outline:3px solid var(--k);outline-offset:3px}nav button:focus-visible{outline-color:var(--a)}
#open ol{margin:0;padding-left:1.3em}#open ol li{display:list-item;margin-bottom:10px}#open ol li::marker{color:var(--p);font-weight:700}#open ol b{color:var(--a)}
dialog{border:0;padding:0;margin:0 0 0 auto;width:min(480px,100vw);max-width:none;height:100dvh;max-height:none;background:#fff;color:var(--k)}dialog::backdrop{background:#111a}
dialog .top{display:flex;justify-content:space-between;align-items:center;gap:12px;background:var(--a);padding:14px 20px;position:sticky;top:0;z-index:1}dialog h2{font-size:30px}
.x{border:0;background:none;font-weight:700;min-height:44px;padding:0 6px;text-decoration:underline}
#body{padding:20px}#body h3{margin:24px 0 8px}#body h3:first-child{margin-top:0}
.row{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:12px;align-items:center;padding:10px 0;border-bottom:1px solid #ccc}.row small{display:block;font-size:14px}
.qty{display:flex;align-items:center;gap:4px}.qty button{width:44px;height:44px;border:2px solid var(--k);border-radius:50%;background:#fff;font-weight:700;font-size:20px;line-height:1}.qty span{min-width:1.6em;text-align:center}
.sum{display:flex;justify-content:space-between;gap:12px;padding:6px 0}.total{font-size:24px;font-weight:700;border-top:3px solid var(--k);margin-top:6px;padding-top:10px}
#body label{display:block;font-weight:600;margin-top:12px}#body :is(input,textarea){width:100%}
.wide{width:100%;justify-content:center;margin-top:20px}
.pay{background:var(--p);padding:20px;border-radius:14px}.pay strong{display:block;font-size:40px;line-height:1.1}
.blank{background:#fff;border:2px dashed var(--k);border-radius:10px;padding:16px;margin-top:12px}
.msg{background:var(--a);border-radius:14px;padding:16px;white-space:pre-wrap;overflow-wrap:anywhere}.copy{border:2px solid var(--k);background:#fff;border-radius:99px;min-height:44px;padding:6px 20px;font-weight:700;margin-top:12px}.err{font-weight:700;margin-top:12px}
</style>''')
r('</body>','''<dialog id="panel" aria-labelledby="ttl"><div class="top"><h2 id="ttl" tabindex="-1">Your basket</h2><button class="x" type="button" data-do="close">Close</button></div><div id="body"></div></dialog>
<script>{
const FEE=80, WA=__WA__, MS=__MS__, LIVE=!!(WA||MS), $=i=>document.getElementById(i), peso=n=>'₱'+n.toLocaleString('en-PH');
const esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const blank=()=>({cart:[],step:'basket',open:false,name:'',phone:'',address:'',note:''});
let S=blank();
const sub=()=>S.cart.reduce((t,i)=>t+i.p*i.q,0), total=()=>sub()+FEE;
const label=i=>i.n+(i.s?', size '+i.s:'');
const promo=i=>i.was?`, promo price (was ${peso(i.was)})`:'';
const sums=()=>`<div class="sum"><span>Items</span><span>${peso(sub())}</span></div><div class="sum"><span>Delivery (sample fee)</span><span>${peso(FEE)}</span></div><div class="sum total"><span>Total</span><span>${peso(total())}</span></div>`;
const message=()=>['Sample order for Keteppy & Co.','',...S.cart.map(i=>`${i.q} x ${label(i)}: ${peso(i.p*i.q)}${i.was?' (promo price)':''}`),`Delivery: ${peso(FEE)}`,`Total: ${peso(total())}`,'',`Name: ${S.name}`,`Mobile: ${S.phone}`,`Address: ${S.address}`,...(S.note?[`Note: ${S.note}`]:[])].join('\\n');
const chat={WhatsApp:WA&&(()=>`https://wa.me/${WA}?text=${encodeURIComponent(message())}`),Messenger:MS&&(()=>`https://m.me/${MS}?text=${encodeURIComponent(message())}`)};
const copy=async()=>{const t=document.createElement('textarea');t.value=message();t.readOnly=true;t.style.cssText='position:fixed;top:0;opacity:0';$('panel').append(t);t.select();let ok=false;try{ok=document.execCommand('copy')}catch{}t.remove();
 if(!ok)try{await navigator.clipboard.writeText(message());ok=true}catch{}return ok};
const views={
basket:()=>['Your basket',!S.cart.length?'<p>Your basket is empty. Close this and tap Add on anything you like.</p>':
 S.cart.map((i,k)=>`<div class="row"><div><b>${esc(i.n)}</b><small>${i.s?'Size '+esc(i.s)+', ':''}${peso(i.p)} each${promo(i)}</small></div><div class="qty"><button type="button" data-do="less" data-k="${k}" aria-label="One less ${esc(label(i))}">−</button><span>${i.q}</span><button type="button" data-do="more" data-k="${k}" aria-label="One more ${esc(label(i))}">+</button></div><b>${peso(i.p*i.q)}</b></div>`).join('')+sums()+'<button class="btn wide" type="button" data-do="details">Continue</button>'],
details:()=>['Delivery details',`<form id="form" novalidate><p>This is a preview, so you can type made-up details. ${LIVE?'They reach the shop only if you press Send in the chat app.':'They are not sent to anyone.'}</p>
<label for="name">Name</label><input id="name" autocomplete="name" value="${esc(S.name)}"><label for="phone">Mobile number</label><input id="phone" type="tel" autocomplete="tel" value="${esc(S.phone)}">
<label for="address">Delivery address</label><textarea id="address" rows="3" autocomplete="street-address">${esc(S.address)}</textarea><label for="note">Note for the shop (optional)</label><input id="note" value="${esc(S.note)}">
${sums()}<p class="err" id="err" role="alert"></p><button class="btn wide">Place order</button></form><button class="x" type="button" data-do="basket">Back to basket</button>`],
send:()=>['Send your order',`<p>Choose a chat app. Your order opens there as a message, and you press Send.</p>
${Object.entries(chat).filter(([,u])=>u||!LIVE).map(([n,u])=>u?`<a class="btn wide" data-app="${n}" href="${esc(u())}" target="_blank" rel="noopener">Send with ${n}</a>`:`<button class="btn wide" type="button" data-soon="${n}">Send with ${n}</button>`).join('')}
<p class="err" id="sent" role="status"></p><h3>Your order message</h3><div class="msg">${esc(message())}</div><button class="copy" type="button" data-copy>Copy message</button>
<button class="btn wide" type="button" data-do="pay">Continue to payment</button><button class="x" type="button" data-do="details">Back to details</button>`],
pay:()=>['Pay with GCash',`<div class="pay"><span>Amount to send</span><strong>${peso(total())}</strong><div class="blank"><b>The shop’s GCash name, number and QR code go here.</b><br>Not added yet, so please don’t send money.</div></div>
<h3>What the customer does</h3><p>Open GCash, send the total, then send the receipt screenshot in the same chat.</p>
<button class="btn wide" type="button" data-do="paid">Continue as if paid</button><button class="x" type="button" data-do="send">Back to order message</button>`],
done:()=>['Order summary',`<p>In the real shop, the payment is checked against the GCash receipt and then the delivery is prepared.</p><h3>Items</h3>${S.cart.map(i=>`<div class="sum"><span>${i.q} × ${esc(label(i))}</span><span>${peso(i.p*i.q)}</span></div>`).join('')}${sums()}
<h3>Deliver to</h3><p>${esc(S.name)}<br>${esc(S.phone)}<br>${esc(S.address)}</p>${S.note?`<h3>Note</h3><p>${esc(S.note)}</p>`:''}<p class="err">${LIVE?'Preview only: no payment was taken.':'Preview only: no order was sent and no payment was taken.'}</p><button class="btn wide" type="button" data-do="reset">Start again</button>`]};
const draw=()=>{const [t,h]=views[S.step]();$('ttl').textContent=t;$('body').innerHTML=h;$('count').textContent=S.cart.reduce((t,i)=>t+i.q,0);
 if(S.open&&!$('panel').open)$('panel').showModal();if(!S.open&&$('panel').open)$('panel').close()};
const go=step=>{S.step=step;S.open=true;draw();$('panel').scrollTop=0;$('ttl').focus()};
$('panel').addEventListener('close',()=>{S.open=false});
$('panel').addEventListener('input',e=>{if(['name','phone','address','note'].includes(e.target.id))S[e.target.id]=e.target.value});
$('panel').addEventListener('submit',e=>{e.preventDefault();
 const miss=[['name','your name'],['phone','a mobile number'],['address','a delivery address']].find(([k])=>!S[k].trim());
 if(miss){$('err').textContent='Please add '+miss[1]+'.';$(miss[0]).focus();return}go('send')});
$('open-basket').addEventListener('click',()=>go('basket'));
$('panel').addEventListener('click',async e=>{const b=e.target.closest('[data-app],[data-soon],[data-copy]');if(!b)return;const {app,soon}=b.dataset;
 if(soon)return void($('sent').textContent=`The shop’s ${soon} is not connected yet, so nothing was sent.`);
 const ok=await copy(),m=$('sent');if(!m)return;
 if(app)m.textContent=app==='Messenger'?(ok?'Your order is copied. If the Messenger chat opens empty, hold the message box and tap Paste, then press Send.':'If the Messenger chat opens empty, copy the message below and paste it there.'):'Press Send in WhatsApp, then come back here to pay.';
 else b.textContent=ok?'Copied':'Hold the message above to copy it'});
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.matches('.add')){const n=b.dataset.n,z=b.parentElement.querySelector('select'),s=z?z.value:'',f=S.cart.find(i=>i.n===n&&i.s===s);
  f?f.q++:S.cart.push({n,s,p:+b.dataset.p,was:+b.dataset.was||0,q:1});S.step='basket';draw();b.textContent='Added';clearTimeout(b.t);b.t=setTimeout(()=>b.textContent='Add',1200);return}
 const a=b.dataset.do,k=+b.dataset.k;
 if(a==='close')$('panel').close();
 else if(a==='more'||a==='less'){S.cart[k].q+=a==='more'?1:-1;if(!S.cart[k].q)S.cart.splice(k,1);draw();(document.querySelector(`[data-do="${a}"][data-k="${k}"]`)||$('ttl')).focus()}
 else if(a==='paid')go('done');else if(a==='reset'){S=blank();draw()}else if(a)go(a)});
const start=d=>{if(d&&d.cart)S={...blank(),...d};draw()};
const hot=window.claude?.hot;hot?.snapshot?.(()=>S);hot?.ready?hot.ready(start):start(hot?.data);
}</script></body>'''.replace('__WA__',json.dumps(wa)).replace('__MS__',json.dumps(ms)))
open(sys.argv[2],'w').write(s)
