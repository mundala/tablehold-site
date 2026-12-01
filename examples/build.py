#!/usr/bin/env python3
"""Builds the five example booking pages (examples/<slug>/index.html) and examples/index.html.
Venues are fictional. Photos are from Wikimedia Commons, credited on each page.
Run: python3 examples/build.py"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
C = {  # photo credits
 'cafe04': ("Interior of Floral Cafe", "Andy Li", "CC0", "https://commons.wikimedia.org/wiki/File:Interior_of_Floral_Cafe_2026-02-25.jpg"),
 'cafe23': ("Flat white, Cafe Route", "Acabashi", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Flat_white_Cafe_Route_Kingsland_Basin_Haggerston_London_England.jpg"),
 'cafe24': ("Flat white coffee, Central Bar & Kitchen", "Acabashi", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Flat_white_coffee_Central_Bar_%26_Kitchen_Subscription_Rooms_Stroud_Gloucestershire_England.jpg"),
 'cafe28': ("Bakery products, Jacob's Bakery + Cafe", "Andy Li", "CC0", "https://commons.wikimedia.org/wiki/File:Bakery_products_on_the_counter_of_Jacob%27s_Bakery_%2B_Cafe_2024-04-15.jpg"),
 'cafe21': ("Almond croissant and flat white", "Andy Li", "CC0", "https://commons.wikimedia.org/wiki/File:Almond_Croissant_and_Flat_White_-_Olea_Grove_2026-08-11.jpg"),
 'cafe22': ("Croissant, cookie, flat white, latte", "Andy Li", "CC0", "https://commons.wikimedia.org/wiki/File:Coffee_Caramel_Croissant,_Nutella_Cookie,_Flat_White,_Latte_-_Bee_May_Bakery_2026-09-29.jpg"),
 'rest05': ("Restaurant room, Luang Prabang", "Basile Morin", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Restaurant_room_of_Amantaka_luxury_Resort_%26_Hotel_in_Luang_Prabang_Laos.jpg"),
 'rest17': ("Restaurant dish, New Orleans", "Jeff Marquis", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:Restaurant_R%27Evolution,_New_Orleans_dish_2017.jpg"),
 'rest00': ("Bistro interior dining room", "George Ho", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Bistro_Nas_restaurant_interior_dining_room_southwest_angle.jpg"),
 'rest13': ("Chicken quesadilla", "Tomwsulcer", "CC0", "https://commons.wikimedia.org/wiki/File:Chicken_Quesadilla_dish_at_Latin_Bistro_restaurant_Summit_NJ.JPG"),
 'bar05': ("Cocktail bar, New Orleans", "Chelsea Marie Hicks", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:Cure_cocktail_bar_New_Orleans_2011.jpg"),
 'bar11': ("Bartender pouring", "Ann Larie Valentine", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Bartender_at_Luke.jpg"),
 'bar04': ("Cocktail bar, Hamburg", "Achim Schleuning", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Cocktail-Bar_(Kleines_Phi)_in_Hamburg.jpg"),
}

V = [
 dict(slug='little-wren', kind='Cafe', layout='split', name='Little Wren Coffee',
  tag='Small-batch coffee and toasties on the corner of Dight Street.',
  intro="Eight tables, one grinder and a very good almond croissant. Walk-ins welcome, but weekends fill up, so book if you're bringing a group.",
  hero='cafe04', gallery=['cafe23', 'cafe24'],
  font='DM+Serif+Display&family=DM+Sans:wght@400;500;700', serif="'DM Serif Display'", sans="'DM Sans'",
  vars='--bg:#f6f1e7;--ink:#26301f;--muted:#6b7461;--accent:#4f6b45;--on:#fff;--card:#fffdf8;--line:#ddd5c3',
  address='14 Dight Street, Collingwood VIC', phone='(03) 5550 0142', closed=[1],
  hours=[('Tue to Fri', '7:00am to 3:00pm'), ('Sat and Sun', '8:00am to 3:30pm'), ('Monday', 'Closed')],
  sittings=['8:00', '8:30', '9:00', '9:30', '10:00', '10:30', '11:00', '11:30', '12:00', '12:30', '1:00', '1:30'], maxp=8,
  menu=[('Almond croissant', '$7.50'), ('Flat white', '$5.00'), ('Ham, cheese and tomato toastie', '$13'), ('Shakshuka with sourdough', '$19')],
  note='Tables are held for 15 minutes. Dogs welcome on the footpath.'),
 dict(slug='saltbush-bakehouse', kind='Cafe', layout='overlay', name='Saltbush Bakehouse',
  tag='Bakery, brunch and long Saturday coffees.',
  intro="Everything on the counter is baked here before 6am. We take bookings for brunch tables only, the counter is first come, first served.",
  hero='cafe28', gallery=['cafe21', 'cafe22'],
  font='Fraunces:opsz,wght@9..144,500;9..144,700&family=Nunito+Sans:wght@400;600;800', serif="'Fraunces'", sans="'Nunito Sans'",
  vars='--bg:#fbf3ea;--ink:#2b1c14;--muted:#7a6558;--accent:#c24f2b;--on:#fff;--card:#fffaf4;--line:#ecd9c8',
  address='3 Mill Lane, Yarraville VIC', phone='(03) 5550 0377', closed=[],
  hours=[('Mon to Fri', '6:30am to 2:00pm'), ('Sat and Sun', '7:00am to 3:00pm')],
  sittings=['9:00', '9:30', '10:00', '10:30', '11:00', '11:30', '12:00', '12:30', '1:00'], maxp=10,
  menu=[('Cardamom bun', '$6.50'), ('Pastel de nata', '$5.50'), ('Egg and bacon roll', '$14'), ('Sourdough, ricotta and honey', '$12')],
  note='Brunch bookings run 75 minutes. Groups of 11 or more, please phone.'),
 dict(slug='ottoline', kind='Restaurant', layout='stack', name='Ottoline',
  tag='Seasonal dining in a quiet room, Wednesday to Sunday.',
  intro="A short menu that changes with the market. Tasting menu is available for the whole table. Tell us about allergies when you book and we will plan around them.",
  hero='rest05', gallery=['rest17'],
  font='Cormorant+Garamond:wght@400;500;600&family=Jost:wght@400;500', serif="'Cormorant Garamond'", sans="'Jost'",
  vars='--bg:#f8f5ef;--ink:#1c2230;--muted:#6a6f7c;--accent:#9a7b3f;--on:#fff;--card:#fffefb;--line:#e1dacb',
  address='88 Collins Place, Melbourne VIC', phone='(03) 5550 0821', closed=[1, 2],
  hours=[('Wed to Sat', '5:30pm to 10:30pm'), ('Sunday', '12:00pm to 8:00pm'), ('Mon and Tue', 'Closed')],
  sittings=['5:30', '6:00', '6:30', '7:00', '7:30', '8:00', '8:30'], maxp=8,
  menu=[('Three courses', '$95'), ('Tasting menu', '$145'), ('Matched wines', '+$85'), ('Children under 10', 'By request')],
  note='A credit card is held for parties of 6 or more. Cancel up to 48 hours before at no charge.'),
 dict(slug='lumbre-cantina', kind='Restaurant', layout='split', name='Lumbre Cantina',
  tag='Wood-fired Mexican, big tables, loud on a Friday.',
  intro="Tacos, grilled corn and a lot of lime. Good for groups and birthdays. Book ahead from Thursday to Sunday, midweek we keep tables free for walk-ins.",
  hero='rest00', gallery=['rest13'],
  font='Bricolage+Grotesque:opsz,wght@12..96,500;12..96,800&family=Public+Sans:wght@400;600', serif="'Bricolage Grotesque'", sans="'Public Sans'",
  vars='--bg:#1d1411;--ink:#f6ead9;--muted:#b9a592;--accent:#e2432a;--on:#fff;--card:#271b17;--line:#3d2c25',
  address='210 Smith Street, Fitzroy VIC', phone='(03) 5550 0956', closed=[1],
  hours=[('Tue to Thu', '5:00pm to 10:00pm'), ('Fri and Sat', '12:00pm to 11:00pm'), ('Sunday', '12:00pm to 9:00pm'), ('Monday', 'Closed')],
  sittings=['5:00', '5:30', '6:00', '6:30', '7:00', '7:30', '8:00', '8:30', '9:00'], maxp=12,
  menu=[('Chicken quesadilla', '$18'), ('Three tacos', '$21'), ('Charred corn', '$11'), ('Share feast, per person', '$55')],
  note='Large groups of 9 or more get the share feast. We will email you to confirm.'),
 dict(slug='the-brass-hour', kind='Bar', layout='overlay', name='The Brass Hour',
  tag='Cocktails and a long back bar, up the stairs on Flinders Lane.',
  intro="Forty seats, one back bar, no queue-jumping. Book a table for the evening, or walk up and take a stool. Bar snacks until midnight.",
  hero='bar05', gallery=['bar11', 'bar04'],
  font='Barlow+Condensed:wght@500;600;700&family=Barlow:wght@400;500;600', serif="'Barlow Condensed'", sans="'Barlow'",
  vars='--bg:#110e0c;--ink:#f2e8d8;--muted:#a89a85;--accent:#c9a15a;--on:#16110c;--card:#1b1613;--line:#33291f',
  address='Level 1, 52 Flinders Lane, Melbourne VIC', phone='(03) 5550 0613', closed=[0, 1, 2],
  hours=[('Wed and Thu', '5:00pm to 12:00am'), ('Fri and Sat', '5:00pm to 2:00am'), ('Sun to Tue', 'Closed')],
  sittings=['5:00', '5:30', '6:00', '6:30', '7:00', '7:30', '8:00', '8:30', '9:00', '9:30', '10:00'], maxp=10,
  menu=[('Old Fashioned', '$24'), ('Gimlet, house lime cordial', '$22'), ('Seasonal highball', '$20'), ('Bar snacks', 'From $9')],
  note='Tables are held for 20 minutes. Over 18s only after 9pm.'),
]

def credit(keys):
    out = []
    for k in keys:
        t, a, l, u = C[k]
        out.append(f'<a href="{u}">{html.escape(t)}</a> by {html.escape(a)} ({l})')
    return '; '.join(out)

PAGE = '''<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Book a table: %(name)s</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=%(font)s&display=swap" rel="stylesheet">
<style>
:root{%(vars)s;--serif:%(serif)s,Georgia,serif;--sans:%(sans)s,system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 var(--sans);-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:var(--serif);font-weight:500;line-height:1.05;margin:0;letter-spacing:-.01em}
a{color:inherit}img{display:block;max-width:100%%}
.demo{background:#111;color:#eee;font:13px/1.4 system-ui,sans-serif;padding:8px 16px;text-align:center}
.demo a{color:#f0b06c}
.wrap{width:min(1120px,100%% - 40px);margin-inline:auto}
.bar{display:flex;align-items:center;justify-content:space-between;padding:20px 0}
.logo{font-family:var(--serif);font-size:1.5rem;text-decoration:none}
.bar nav{display:flex;gap:22px;font-size:.92rem;color:var(--muted)}.bar nav a{text-decoration:none}
.eyebrow{font-size:.74rem;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);font-weight:600;margin:0 0 12px}
.lede{color:var(--muted);max-width:46ch}
/* booking card */
.book{min-width:0;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:26px}
.book h2{font-size:1.7rem;margin-bottom:4px}.book .sub{color:var(--muted);font-size:.92rem;margin:0 0 20px}
.f{margin-bottom:18px}.f>label,.f>.l{display:block;font-size:.78rem;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.party{display:flex;align-items:center;gap:0;border:1px solid var(--line);border-radius:4px;width:max-content}
.party button{width:44px;height:44px;border:0;background:none;color:var(--ink);font-size:1.3rem;cursor:pointer}
.party output{min-width:92px;text-align:center;font-weight:600}
.days{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;scrollbar-width:thin;scrollbar-color:var(--muted) transparent}
.day,.slot{border:1px solid var(--line);background:none;color:var(--ink);border-radius:4px;cursor:pointer;font:inherit}
.day{min-width:64px;padding:8px 6px;text-align:center;line-height:1.25;flex:none}.day b{display:block;font-size:1.15rem}.day small{font-size:.72rem;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
.day[disabled],.slot[disabled]{opacity:.38;cursor:not-allowed;text-decoration:line-through}
.slots{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.slot{min-height:44px;font-weight:500}
.day[aria-pressed=true],.slot[aria-pressed=true]{background:var(--accent);border-color:var(--accent);color:var(--on)}.day[aria-pressed=true] small{color:inherit}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
input,textarea{width:100%%;background:none;color:var(--ink);border:1px solid var(--line);border-radius:4px;padding:12px;font:inherit}
input:focus,textarea:focus,button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.go{width:100%%;min-height:52px;border:0;border-radius:4px;background:var(--accent);color:var(--on);font:600 1rem var(--sans);cursor:pointer;margin-top:4px}
.go:active{transform:translateY(1px)}.fine{font-size:.82rem;color:var(--muted);margin:12px 0 0}
.done{display:none;text-align:left}.done h2{margin-bottom:10px}.done dl{margin:16px 0;display:grid;grid-template-columns:auto 1fr;gap:6px 16px}.done dt{color:var(--muted)}.done dd{margin:0;font-weight:600}
/* info */
.info{padding:56px 0}.cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:40px;border-top:1px solid var(--line);padding-top:32px}
.cols h3{font-size:1.25rem;margin-bottom:12px}.cols p,.cols li{color:var(--muted);font-size:.95rem}
.cols ul{list-style:none;margin:0;padding:0}.cols li{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-bottom:1px solid var(--line)}.cols li b{color:var(--ink);font-weight:600}
.gal{display:grid;gap:12px;margin-top:40px}.gal img{width:100%%;height:100%%;object-fit:cover;border-radius:4px;aspect-ratio:4/3}
footer{border-top:1px solid var(--line);padding:26px 0 40px;color:var(--muted);font-size:.8rem}footer a{color:var(--muted)}
/* layout: split */
.split .hero{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:48px;align-items:start;padding:12px 0 24px}
.split h1{font-size:clamp(2.6rem,5.4vw,4.4rem);margin-bottom:18px}.split .photo{border-radius:4px;aspect-ratio:4/3;object-fit:cover;width:100%%;margin-top:28px}
.split .book{position:sticky;top:20px}
/* layout: overlay */
.overlay .stage{position:relative;min-height:min(86vh,760px);display:grid;align-items:end;color:#fff;background:#000}
.overlay .stage>img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;opacity:.62}
.overlay .stage::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0) 35%%,rgba(0,0,0,.65))}
.overlay .stage{padding-top:84px}.overlay .stage .wrap{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,420px);gap:48px;align-items:end;padding:0 0 48px}
.overlay .top{position:absolute;top:0;left:0;right:0;z-index:3;color:#fff}.overlay .top nav{color:#ffffffcc}
.overlay h1{font-size:clamp(3rem,7vw,6rem);text-transform:none}.overlay .lede{color:#ffffffd0}.overlay .eyebrow{color:#fff}
.overlay .book{min-width:0;background:var(--card);color:var(--ink)}
/* layout: stack */
.stack .masthead{text-align:center;padding:12px 0 44px}.stack h1{font-size:clamp(3rem,7vw,5.4rem);font-weight:400;letter-spacing:.01em;margin:6px 0 14px}
.stack .masthead .lede{margin:0 auto}.stack .banner{width:100%%;height:min(54vh,520px);object-fit:cover}
.stack .main{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,440px);gap:64px;padding:56px 0 8px}.stack .book{border-radius:0}
.stack .eyebrow{letter-spacing:.3em}
@media(max-width:900px){.split .hero,.stack .main{grid-template-columns:1fr;gap:32px}.overlay .stage .wrap{grid-template-columns:1fr;padding-bottom:24px}.overlay .stage{min-height:0;padding-top:120px}.split .book{position:static}.cols{grid-template-columns:1fr;gap:28px}.bar nav{display:none}.slots{grid-template-columns:repeat(3,1fr)}}
</style></head>
<body class="%(layout)s">
<div class="demo">Example booking page for a fictional venue, made with <a href="../../">Tablehold</a>. Not a real business. <a href="../">All examples</a></div>
%(body)s
<footer><div class="wrap">Booking page powered by Tablehold. Example only: this form does not send anything.<br>Photos from Wikimedia Commons: %(credits)s.</div></footer>
<script>
const CFG=%(cfg)s;
const $=s=>document.querySelector(s),ymd=d=>d.toISOString().slice(0,10);
let party=2,date=null,time=null;
const pOut=$('#party-out');function setP(n){party=Math.max(1,Math.min(CFG.maxp,n));pOut.textContent=party+(party===1?' guest':' guests');$('#minus').disabled=party===1;$('#plus').disabled=party===CFG.maxp}
$('#minus').onclick=()=>setP(party-1);$('#plus').onclick=()=>setP(party+1);setP(2);
const days=$('#days');const today=new Date();today.setHours(12);
for(let i=0;i<14;i++){const d=new Date(today);d.setDate(d.getDate()+i);const b=document.createElement('button');b.type='button';b.className='day';b.setAttribute('aria-pressed','false');
 b.innerHTML='<small>'+d.toLocaleDateString('en-AU',{weekday:'short'})+'</small><b>'+d.getDate()+'</b><small>'+d.toLocaleDateString('en-AU',{month:'short'})+'</small>';
 if(CFG.closed.includes(d.getDay())||(i===0&&new Date().getHours()>=CFG.lastHour))b.disabled=true;
 b.onclick=()=>{date=d;time=null;[...days.children].forEach(x=>x.setAttribute('aria-pressed','false'));b.setAttribute('aria-pressed','true');drawSlots()};days.appendChild(b)}
const slotsEl=$('#slots');
function drawSlots(){slotsEl.innerHTML='';if(!date){slotsEl.innerHTML='<p class="fine" style="grid-column:1/-1;margin:0">Pick a day to see times.</p>';return}
 CFG.sittings.forEach((t,i)=>{const b=document.createElement('button');b.type='button';b.className='slot';b.textContent=t;b.setAttribute('aria-pressed','false');
  const full=((date.getDate()*7+i*5+CFG.seed)%%11<3);if(full)b.disabled=true;
  b.onclick=()=>{time=b.textContent;[...slotsEl.children].forEach(x=>x.setAttribute('aria-pressed','false'));b.setAttribute('aria-pressed','true')};slotsEl.appendChild(b)})}
drawSlots();
$('#form').onsubmit=e=>{e.preventDefault();if(!date||!time){slotsEl.scrollIntoView({block:'center'});$('#err').textContent='Choose a day and a time first.';return}
 $('#err').textContent='';const n=new FormData(e.target).get('name');
 $('#form').style.display='none';const d=$('#done');d.style.display='block';
 d.querySelector('[data-n]').textContent=n;d.querySelector('[data-p]').textContent=party+(party===1?' guest':' guests');
 d.querySelector('[data-d]').textContent=date.toLocaleDateString('en-AU',{weekday:'long',day:'numeric',month:'long'});d.querySelector('[data-t]').textContent=time}
</script></body></html>'''

def widget(v):
    return f'''<div class="book" id="book"><div id="form-wrap">
<form id="form" novalidate><h2>Book a table</h2><p class="sub">{html.escape(v['name'])}, {html.escape(v['address'])}</p>
<div class="f"><span class="l">Party size</span><div class="party"><button type="button" id="minus" aria-label="Fewer guests">&minus;</button><output id="party-out" aria-live="polite">2 guests</output><button type="button" id="plus" aria-label="More guests">+</button></div></div>
<div class="f"><span class="l">Day</span><div class="days" id="days"></div></div>
<div class="f"><span class="l">Time</span><div class="slots" id="slots"></div></div>
<div class="row2 f"><div><label for="n">Name</label><input id="n" name="name" autocomplete="name" required></div><div><label for="ph">Mobile</label><input id="ph" name="phone" type="tel" autocomplete="tel"></div></div>
<div class="f"><label for="em">Email</label><input id="em" name="email" type="email" autocomplete="email"></div>
<div class="f"><label for="no">Allergies or occasion (optional)</label><textarea id="no" name="notes" rows="2"></textarea></div>
<p id="err" class="fine" style="color:var(--accent);margin:0 0 8px" role="alert"></p>
<button class="go" type="submit">Request booking</button><p class="fine">{html.escape(v['note'])}</p></form>
<div class="done" id="done"><h2>You're booked in</h2><p>Thanks <span data-n></span>. A confirmation email with a cancel button is on its way.</p>
<dl><dt>Table for</dt><dd data-p></dd><dt>Date</dt><dd data-d></dd><dt>Time</dt><dd data-t></dd><dt>Where</dt><dd>{html.escape(v['address'])}</dd></dl><p class="fine">Example only. Nothing was sent.</p></div></div></div>'''

def info(v):
    hrs = ''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in v['hours'])
    mnu = ''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in v['menu'])
    g = ''.join(f'<img src="../img/{k}.jpg" alt="" loading="lazy">' for k in v['gallery'])
    cols = len(v['gallery'])
    return f'''<section class="info"><div class="wrap"><div class="cols">
<div><h3>Opening hours</h3><ul>{hrs}</ul></div><div><h3>On the menu</h3><ul>{mnu}</ul></div>
<div><h3>Find us</h3><p>{html.escape(v['address'])}</p><p>{html.escape(v['phone'])}</p><p>Questions about a large group? Call, or reply to your confirmation email.</p></div></div>
<div class="gal" style="grid-template-columns:repeat({cols},1fr)">{g}</div></div></section>'''

def topbar(v, cls=''):
    return f'<div class="{cls}"><div class="wrap bar"><a class="logo" href="#">{html.escape(v["name"])}</a><nav><a href="#book">Book</a><a href="#info">Hours</a><a href="tel:">{html.escape(v["phone"])}</a></nav></div></div>'

def body(v):
    L = v['layout']; hero = f'../img/{v["hero"]}.jpg'
    if L == 'split':
        return f'''{topbar(v)}<main class="wrap"><div class="hero"><div><p class="eyebrow">{v['kind']} &middot; Book online</p><h1>{html.escape(v['name'])}</h1><p class="lede">{html.escape(v['tag'])} {html.escape(v['intro'])}</p><img class="photo" src="{hero}" alt=""></div>{widget(v)}</div></main><div id="info">{info(v)}</div>'''
    if L == 'overlay':
        return f'''<header class="stage"><img src="{hero}" alt=""><div class="top">{topbar(v)}</div><div class="wrap"><div><p class="eyebrow">{v['kind']} &middot; Book online</p><h1>{html.escape(v['name'])}</h1><p class="lede">{html.escape(v['tag'])} {html.escape(v['intro'])}</p></div>{widget(v)}</div></header><div id="info">{info(v)}</div>'''
    return f'''{topbar(v)}<header class="masthead wrap"><p class="eyebrow">{v['kind']} &middot; Reservations</p><h1>{html.escape(v['name'])}</h1><p class="lede">{html.escape(v['tag'])}</p></header><img class="banner" src="{hero}" alt=""><main class="wrap main"><div><p class="eyebrow">The room</p><h2 style="font-size:2.2rem;margin-bottom:16px">Come hungry</h2><p class="lede" style="max-width:52ch">{html.escape(v['intro'])}</p></div>{widget(v)}</main><div id="info">{info(v)}</div>'''

def label(t, kind):
    h, m = t.split(':'); h = int(h)
    am = kind == 'Cafe' and 6 <= h <= 11
    return f"{h}:{m}{'am' if am else 'pm'}"

for i, v in enumerate(V):
    d = ROOT / v['slug']; d.mkdir(exist_ok=True)
    labs = [label(t, v['kind']) for t in v['sittings']]
    h = int(v['sittings'][-1].split(':')[0]); last = h if (v['kind'] == 'Cafe' and 6 <= h <= 11) or h == 12 else h + 12
    cfg = json.dumps(dict(maxp=v['maxp'], closed=v['closed'], sittings=labs, seed=i * 3, lastHour=last))
    (d / 'index.html').write_text(PAGE % dict(name=html.escape(v['name']), font=v['font'], vars=v['vars'], serif=v['serif'], sans=v['sans'],
        layout=v['layout'], body=body(v), credits=credit([v['hero']] + v['gallery']), cfg=cfg))

cards = ''.join(f'''<a class="c" href="{v['slug']}/"><img src="img/{v['hero']}.jpg" alt="" loading="lazy"><div><small>{v['kind']} &middot; {v['layout']}</small><h2>{html.escape(v['name'])}</h2><p>{html.escape(v['tag'])}</p></div></a>''' for v in V)
(ROOT / 'index.html').write_text(f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Tablehold examples: five booking pages</title><meta name="robots" content="noindex">
<style>body{{margin:0;background:#15110e;color:#f6ede2;font:17px/1.6 system-ui,sans-serif}}.w{{width:min(1120px,100%% - 40px);margin:0 auto;padding:48px 0 80px}}h1{{font:400 clamp(2.2rem,5vw,3.6rem)/1.05 Georgia,serif;margin:0 0 12px}}p.l{{color:#cdbbac;max-width:56ch}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:28px;margin-top:40px}}.c{{color:inherit;text-decoration:none;border-top:1px solid #3a2e28;padding-top:16px}}.c img{{width:100%%;aspect-ratio:4/3;object-fit:cover;border-radius:4px}}.c small{{display:block;margin-top:14px;color:#e9a45e;letter-spacing:.14em;text-transform:uppercase;font-size:.72rem}}.c h2{{font:400 1.7rem/1.1 Georgia,serif;margin:4px 0 6px}}.c p{{color:#cdbbac;margin:0;font-size:.95rem}}.c:hover h2{{text-decoration:underline}}a.b{{color:#e9a45e}}</style></head>
<body><div class="w"><a class="b" href="../">&larr; Tablehold</a><h1 style="margin-top:24px">Five ways your booking page can look</h1><p class="l">Fictional venues: two cafes, two restaurants and a bar. Same booking flow underneath, different colours, type and layout. Photos are real, from Wikimedia Commons, credited on each page.</p><div class="g">{cards}</div></div></body></html>''')
print('built', len(V))
