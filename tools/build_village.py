"""Build village.html: the Les Carroz village guide (logistics, passes, rental, food, things to do).

Facts come from research/village_*.json (live checks 16 Dec 2026); this file curates and lays them out.
Prices show pounds first at FX £/€ = 0.835, euros in brackets.
"""
from __future__ import annotations

import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FX = 0.835
CHECKED = 'Wednesday 16 December 2026'
TRIP_URL = 'trip.html'


def R(name: str) -> dict:
    """Load a research JSON file."""
    with open(os.path.join(ROOT, 'research', name), encoding='utf-8') as fh:
        return json.load(fh)


E = html.escape


def gbp(eur: float, dp: int = 0) -> str:
    """'≈ £x (€y)' with pounds first."""
    e = f"€{eur:,.2f}".replace('.00', '') if dp or eur % 1 else f"€{eur:,.0f}"
    return f"≈ £{eur * FX:,.{dp}f} <span class=\"muted\">({e})</span>"


def link(url: str, label: str) -> str:
    return f'<a class="go" href="{E(url)}" target="_blank" rel="noopener">{E(label)} ↗</a>' if url else ''


def card(title: str, body: str, meta: list[str] | None = None, extra: str = '', cls: str = '', pill: str = '') -> str:
    m = ''.join(f'<span>{x}</span>' for x in (meta or []) if x)
    p = f'<span class="pill ok">{E(pill)}</span>' if pill else ''
    return (f'<article class="card {cls}">{p}<h4>{E(title)}</h4><p class="tagline">{body}</p>'
            f'{f"<p class=meta>{m}</p>" if m else ""}{extra}</article>')


def section(id_: str, kj: str, label: str, h2: str, lead: str, inner: str, alt: bool = False, dark: bool = False) -> str:
    cls = 'slide' + (' alt' if alt else '') + (' dark' if dark else '')
    return (f'<section class="{cls}" id="{id_}"><div class="wrap"><div class="head"><p class="label"><span class="kj" lang="zh-Hant">{kj}</span>{E(label)}</p>'
            f'<h2>{E(h2)}</h2><p class="lead">{lead}</p></div>{inner}</div></section>')


def photo(url: str, page: str, subject: str, author: str, lic: str) -> str:
    return (f'<figure class="photo" style="margin:0"><img src="{E(url)}" alt="{E(subject)}" loading="lazy">'
            f'<figcaption>{E(subject)} · <a href="{E(page)}" target="_blank" rel="noopener">{E(author)}, {E(lic)}</a></figcaption></figure>')


LIFTS, FOOD, FUN = R('village_lifts.json'), R('village_food.json'), R('village_fun_rental.json')
IMG = R('images.json')
HERO = {'url': 'https://upload.wikimedia.org/wikipedia/commons/9/96/Lescarroz.jpg', 'page': 'https://commons.wikimedia.org/wiki/File:Lescarroz.jpg',
        'subject': "Les Carroz d'Arâches in winter", 'author': 'Jabou', 'license': 'CC BY-SA 3.0'}
FONDUE, FLAINE = IMG['mood_fondue'][0], IMG['flaine'][0]

# ---------- map pins (OpenStreetMap / Nominatim geocodes, 16 Dec) ----------
GOLD, RED, BLUE, GREEN, GREY = '#C8963E', '#E0482B', '#2A6FDB', '#2E9E5B', '#585D69'
PINS = [
    {'name': 'Our chalet (place des Aravis)', 'lat': 46.0250, 'lng': 6.6380, 'color': RED, 'big': True, 'note': 'Skiset rental downstairs'},
    {'name': 'Ski-bus stop · tourist office', 'lat': 46.0260, 'lng': 6.63826, 'color': BLUE, 'big': True, 'note': '08:33 bus → gondola 08:36. Pass kiosk opposite (08:30–20:00)'},
    {'name': 'Kédeuze gondola · ESF meeting point', 'lat': 46.0249, 'lng': 6.6437, 'color': GOLD, 'big': True, 'note': 'Private-lesson signs at the bottom station · ticket office · heated ski lockers · alpine coaster'},
    {'name': 'ESF office', 'lat': 46.02532, 'lng': 6.6432, 'color': GOLD, 'note': '569 route de la Télécabine · +33 4 50 90 02 38'},
    {'name': 'Le Refuge 1110 m', 'lat': 46.02549, 'lng': 6.63655, 'color': GREEN, 'note': 'Fondue & raclette · book by phone'},
    {'name': 'Le Carnotzet', 'lat': 46.02621, 'lng': 6.63871, 'color': GREEN, 'note': 'Modern Savoyard · apéro downstairs'},
    {'name': 'Aux Petits Oignons', 'lat': 46.0267, 'lng': 6.63819, 'color': GREEN, 'note': 'Bistro + cheese dishes'},
    {'name': 'Bistro Grill du Gron', 'lat': 46.02487, 'lng': 6.64088, 'color': GREEN, 'note': 'Wood-fire grill · closed Mon'},
    {'name': 'Le Névé', 'lat': 46.02635, 'lng': 6.63826, 'color': GREEN, 'note': 'Fondue in a mini gondola car'},
    {'name': 'Le Tire-Fesses', 'lat': 46.02564, 'lng': 6.64324, 'color': GREEN, 'note': 'Pizza & burgers by the gondola'},
    {'name': 'Le Marlow (après)', 'lat': 46.02556, 'lng': 6.63624, 'color': GREEN, 'note': 'Big bar on the square'},
    {'name': 'Pub Le Carpediem', 'lat': 46.0262, 'lng': 6.6389, 'color': GREEN, 'note': 'Live band Fri 29 Jan, 22:00'},
    {'name': 'Le Four du Moulin (bakery)', 'lat': 46.02522, 'lng': 6.64083, 'color': GREY, 'note': 'On the way to the gondola'},
    {'name': 'Carrefour Montagne', 'lat': 46.02676, 'lng': 6.63764, 'color': GREY, 'note': 'Supermarket'},
    {'name': 'Ice rink', 'lat': 46.0268, 'lng': 6.6376, 'color': BLUE, 'note': '€8.50 with skates'},
    {'name': 'Aquacîme pool & spa', 'lat': 46.0291, 'lng': 6.6328, 'color': BLUE, 'note': '€21 · Thursdays 16+ only'},
    {'name': 'Carroz Sports (rental)', 'lat': 46.02414, 'lng': 6.6418, 'color': GREY, 'note': 'Best-rated shop near the gondola'},
]

# ---------- sections ----------
hero = f'''<section class="slide hero" id="top">
  <img src="{HERO['url']}" alt="{E(HERO['subject'])}">
  <div class="seal" lang="zh-Hant" aria-hidden="true">雪村</div>
  <div class="wrap">
    <p class="label">Village guide · checked {CHECKED}</p>
    <h1>Les Carroz.</h1>
    <p class="tag">A real Savoyard village at 1,140 m, with chalets around a pedestrian square, two bakeries and a gondola straight into the Grand Massif. Here’s how the mornings work, what everything costs, where to eat and what to do after skiing.</p>
    <div class="count"><span><b>3 min</b>bus to the gondola</span><span><b>265 km</b>of pistes</span><span><b>1,754 m</b>top of the gondola</span></div>
  </div>
</section>'''

intro = section('village', '村', 'The village', 'Small, sunny and walkable',
    'Les Carroz is the friendly front door to the Grand Massif, France’s fourth-largest linked ski area: Flaine, Samoëns, Morillon and Sixt are all on one pass. Unlike Flaine’s purpose-built blocks, it is a lived-in village with a Tuesday market, bakeries and bars around place de l’Ambiance. Our chalet is on that square, so everything here is a few minutes on foot. Late January falls outside French school holidays: short queues, quiet pistes, lower prices on rental.',
    photo(FLAINE['url'], FLAINE['page'], 'Flaine, the high end of the Grand Massif, 30 minutes by lift from Les Carroz', FLAINE['author'], FLAINE['license']))

essentials = '''<ol class="essentials">
<li><div><b>Bus, not boots.</b> The free ski bus leaves the tourist office (2 min from the chalet) at <b>08:33</b> and reaches the Kédeuze gondola at 08:36. Backup 08:45. Walking is 10–12 min, uphill, and miserable in ski boots.</div></li>
<li><div><b>Meet the instructor at the bottom of the gondola.</b> ESF private lessons meet at the red “Leçons particulières” signs next to the gondola departure, by the ticket hall. Be there by <b>08:45</b>. Total beginners usually ride up to the beginner zone at the top (1,754 m); the instructor decides.</div></li>
<li><div><b>Girls: beginner pass, €28 a day.</b> The Les Carroz Débutant pass includes two gondola round trips a day plus the beginner lifts at the top. Buy day 1 on Wednesday evening at the kiosk opposite the tourist office (08:30–20:00) so nobody queues at 08:45. +€2 for the card, once.</div></li>
<li><div><b>Boys: Grand Massif, €63 a day.</b> €189 for 3 days, all five resorts including Flaine. Online at skipass-grand-massif.com, collect at the kiosks. No online discount this season.</div></li>
<li><div><b>Lunch where the lesson ends.</b> Le K sits at the top of the gondola, next to the beginner carpet. The boys ski back to it; nobody needs to go down for lunch.</div></li>
<li><div><b>Leave skis at the lift.</b> Heated lockers in the gondola station hold 4 pairs of skis and boots overnight (about €35 for 3 nights after the late-January 20% discount). Then you walk or bus over in trainers and boot up at the lift.</div></li>
<li><div><b>Getting home.</b> Buses back to the tourist office leave the gondola about every 20–30 min until 19:00 (12:23, 12:28, 12:50, 12:53, 13:08 …). The gondola runs about 09:00–16:15; check the last ride down on the day.</div></li>
</ol>'''

morning = '''<div class="grid2" style="margin-top:2rem">
<div class="card"><h4>A lesson morning</h4><div class="timeline">
<div><span class="t">07:45</span><span>Breakfast. Croissants from Le Four du Moulin (opens 06:30), on the way to the gondola.</span></div>
<div><span class="t">08:16</span><span><b>Day 1 only:</b> early bus, to collect passes and find the signs.</span></div>
<div><span class="t">08:33</span><span>Bus from the tourist office (days 2–3).</span></div>
<div><span class="t">08:36</span><span>At the gondola. Skis and boots out of the locker.</span></div>
<div><span class="t">08:45</span><span>ESF private-lesson signs, bottom station.</span></div>
<div><span class="t">09:00</span><span>Lesson, 3 hours.</span></div>
<div><span class="t">12:00</span><span>Lunch together at Le K, top of the gondola.</span></div>
</div></div>
<div class="card"><h4>The gondola</h4><p class="tagline">Télécabine de la Kédeuze: 8-seat cabins from 1,160 m to 1,754 m in about five and a half minutes. At the top: the beginner zone (a 120 m covered carpet, a gentle drag lift and the green Coin Coin and Molliachets runs), Le K restaurant, and the lift route via Tête des Saix to Flaine and Samoëns.</p>
<p class="meta"><span>Open daily 12 Dec – 11 Apr</span><span>About 09:00–16:15</span><span>Non-skier return £8 (€9)</span></p>
<div class="callout">Wednesday and Sunday: the free <b>Figaro</b> carpet and green slope in the village need no pass at all. Good for a first slide on arrival day or a last one before the minibus.</div></div>
</div>'''

ess = section('essentials', '要', 'The essentials', 'How the mornings work',
              'Seven things that make the lesson mornings easy. Everything here was checked against the official 2026/27 sites on 16 December.', essentials + morning, alt=True)

# passes
P = {p['name']: p for p in LIFTS['passes']}
rows = [
    ('Les Carroz Débutant (beginner)', 'Girls, all 3 days', 28, 'Gondola ×2 round trips, Crêtes and Plein Soleil lifts, Figaro'),
    ('Grand Massif, 3 days', 'Boys', 189, 'All five resorts, 265 km. €63 a day; no multi-day discount'),
    ('Grand Massif, 1 day', '', 63, '4 consecutive hours: €56.70'),
    ('Flaine only, 1 day', '', 60.70, 'Only €2.30 less than Grand Massif'),
    ('Villages (no Flaine), 1 day', '', 58.50, 'Les Carroz, Morillon, Samoëns, Sixt'),
    ('Pedestrian gondola, return', 'Non-skiers', 9, 'Up for lunch at Le K and the view'),
    ('Ski card', 'Everyone, once', 2, 'Reloadable; keep it for all 3 days'),
    ('Ski insurance (Mon Assurance Ski)', 'Optional', 3.90, 'Per day; rescue, medical, unused lessons and pass. Price from the 2026/27 ski-bus flyer'),
]
trs = ''.join(f'<tr><td><b>{E(n)}</b>{f"<br><span class=small muted>{E(w)}</span>" if w else ""}</td><td class="small">{E(c)}</td><td class="r num">£{e * FX:,.2f}<br><span class="small muted">€{e:,.2f}</span></td></tr>' for n, w, e, c in rows)
passes_inner = f'''<div class="tw"><table><thead><tr><th>Pass</th><th>Covers</th><th class="r">Price</th></tr></thead><tbody>{trs}</tbody></table></div>
<div class="grid2" style="margin-top:1.2rem">
<div class="card pick"><span class="pill ok">Our plan</span><h4>About £606 for all six</h4><p class="tagline">Girls: beginner pass each day, £72 each for 3 days incl. the card (€86). Boys: 3-day Grand Massif, £159 each (€191). Total €726.</p></div>
<div class="card"><h4>Where to buy</h4><p class="tagline">Online at <a href="https://www.skipass-grand-massif.com/" target="_blank" rel="noopener">skipass-grand-massif.com</a>, then collect cards at the kiosks. In person: kiosk opposite the tourist office (08:30–20:00) or the gondola ticket hall, 10 windows (08:30–16:45). The beginner pass is sold one day at a time.</p></div>
</div>'''
passes = section('passes', '票', 'Lift passes', 'What the lifts cost',
                 'Official 2026/27 prices. The rate card is flat this season: no low-season discount and no online discount, so buying at the kiosk costs the same.', passes_inner)

# rental
shops = sorted(FUN['rental_shops'], key=lambda s: float(str(s['group_total_3d_eur']).split()[0].replace('about', '').strip() or 9999) if str(s['group_total_3d_eur'])[0].isdigit() else 9999)
LABELS = {'Easy Ski 1200': 'Cheapest', 'Intersport Les Carroz': 'Best rated', 'Skiset Les Carroz by Rossignol (Alain Sport)': 'In our building', 'Carroz Sports': 'Best by the gondola'}
SHORT = {'Skiset Les Carroz by Rossignol (Alain Sport)': 'Skiset (our building)', 'Adventure Ski / Skilimandjaro': 'Sport 2000 (Skilimandjaro)', 'Intersport Les Carroz': 'Intersport'}


def first_num(s: str) -> float | None:
    import re
    m = re.search(r'\d+(?:\.\d+)?', str(s))
    return float(m.group()) if m else None


# curated from research/village_fun_rental.json (live 16 Dec): name, network, walk chalet, walk gondola, beginner pack €, group €, rating, label
SHOPS = [
    ('Easy Ski 1200', 'Skimium · same square', '1', '9', 52.00, 421.20, '4.4 (5)', 'Cheapest'),
    ('Intersport', 'next to the tourist office', '2', '8', 59.50, 459.00, '4.7 (1,264)', 'Best rated'),
    ('Sport 2000 Skilimandjaro', 'route du Serveray', '2', '10', 59.20, 460.80, '4.7 (6)', ''),
    ('Carroz Sports', 'Skimium · by the Figaro slope', '5', '4', 63.00, 483.00, '4.8 (49)', 'Best by the gondola'),
    ('Skiset (our building)', 'Rossignol · place des Aravis', '0', '9', 74.20, 549.70, '4.2 (61)', 'Zero walking'),
    ('Ski Plus', 'independent · at the gondola', '7', '1', 76.00, 555.00, 'no reviews', ''),
]
rtrs = ''
for name, net, wc, wg, beg, tot, rat, lab in SHOPS:
    lab_html = f" <span class='pill ok'>{E(lab)}</span>" if lab else ''
    rtrs += (f'<tr><td><b>{E(name)}</b>{lab_html}<br><span class="small muted">{E(net)}</span></td>'
             f'<td class="r num">{wc} min</td><td class="r num">{wg} min</td>'
             f'<td class="r num">£{beg * FX:,.0f}</td><td class="r num">£{tot * FX:,.0f}<br><span class="small muted">€{tot:,.0f}</span></td><td class="small">{E(rat)}</td></tr>')
rental_inner = f'''<div class="tw"><table><thead><tr><th>Shop</th><th class="r">From chalet</th><th class="r">From gondola</th><th class="r">Beginner pack, 3 days</th><th class="r">All six, 3 days*</th><th>Google</th></tr></thead><tbody>{rtrs}</tbody></table></div>
<p class="small muted" style="margin-top:.5rem">* 4 beginner packs with helmets + 2 advanced packs, online prices for Thu 28 – Sat 30 Jan, checked live 16 Dec. Walking minutes in shoes. Ski Plus total includes an estimated helmet price.</p>
<div class="grid3" style="margin-top:1.2rem">
<div class="card pick"><span class="pill ok">Best balance</span><h4>Intersport, 2 min away</h4><p class="tagline">Rated 4.7 from 1,264 reviews, about £75 cheaper than the Skiset downstairs for the group. Fit everyone on Wednesday afternoon.</p>{link('https://www.intersport-rent.fr/en/booking/2027-01-28/2027-01-30/1502', 'Intersport booking')}</div>
<div class="card"><h4>Zero walking: Skiset downstairs</h4><p class="tagline">In the chalet building. Dearest (about £459 for six), but you can try boots on in your socks.</p>{link('https://www.skiset.co.uk/ski-resort/les-carroz/shops/alain-sport', 'Skiset booking')}</div>
<div class="card"><h4>Rent 28–30 Jan only</h4><p class="tagline">Adding Sunday drops Skiset’s online discount from 30% to 25%. Pick everything up Wednesday afternoon; most shops let you collect the evening before day 1.</p></div>
</div>
<p class="sub-h">Heated ski lockers at the gondola</p>
<div class="grid2">
<div class="card"><h4>Leave the skis at the lift</h4><p class="tagline">Run by the lift company in and beside the gondola ticket hall. A 4-pair locker with boot dryer is €22 for 1 night, €30 for 2; bookings starting 2 Jan – 5 Feb get 20% off. For the girls, Wed 27 to Sat 30 is about €35 in total. Bookings can’t be changed or refunded; empty by 15:00 on the last day.</p>{link('https://lescarroz.navic.fr/', 'Book a locker')}</div>
<div class="card"><h4>Or keep it simple</h4><p class="tagline">No locker: carry boots in a bag and take the 3-minute bus with skis (allowed on board). Carroz Sports, 4 min from the gondola, also lists its own slope-side storage.</p></div>
</div>'''
rental = section('rental', '具', 'Ski rental', 'Where to rent, and what it costs',
                 'Seven shops within a few minutes of the chalet. The shop’s location matters less than where the boots spend the night.', rental_inner, alt=True)

# map
mapsec = section('map', '地', 'The map', 'Everything within ten minutes',
                 'Tap a pin for details. Red is the chalet, gold the gondola and ESF, green food and drink, blue the bus stop and activities.',
                 f'<div id="map" role="region" aria-label="Map of Les Carroz village"></div><div class="legend"><span><i style="background:{RED}"></i>Chalet</span><span><i style="background:{GOLD}"></i>Gondola · ESF</span><span><i style="background:{GREEN}"></i>Eat · drink</span><span><i style="background:{BLUE}"></i>Bus stop · activities</span><span><i style="background:{GREY}"></i>Shops</span></div>')

# food
D = {d['name']: d for d in FOOD['dinner']}


def rating_short(r) -> str:
    txt = r[0] if isinstance(r, list) and r else str(r)
    import re
    m = re.search(r'(\d\.\d) \(([\d,]+)\)', txt)
    return f'Google {m.group(1)} ({m.group(2)})' if m else ''


PLAN = [('Wed 27', 'Arrival night, easy', 'L’Agora (pizza) or Le Névé (fondue in a mini gondola car), both on the square.'),
        ('Thu 28', 'The big fondue night', 'Le Refuge 1110 m, the village’s best-rated cheese house. Phone only; book 1–2 weeks ahead.'),
        ('Fri 29', 'Steak, then music', 'Grill du Gron (wood-fire grill), then the free live band at Le Carpediem at 22:00.'),
        ('Sat 30', 'Last big dinner', 'Le Carnotzet (book online) or, to splurge, La Table des Dames with the valley view.')]
plan = '<div class="grid2">' + ''.join(f'<div class="card"><p class="label">{E(d)}</p><h4>{E(h)}</h4><p class="tagline">{E(t)}</p></div>' for d, h, t in PLAN) + '</div>'

PRICE_NOTE = {'Le Refuge 1110 m': 'Fondue ≈ £21–25 pp (€25–30, estimate)', 'Le Carnotzet': 'Fondue £22 pp (€26)', 'Aux Petits Oignons (A.P.O.)': 'Cheese dishes £20–24 (€24–29)',
              'Bistro Grill du Gron': 'Mains ≈ £23–33 (€28–40)', 'La Table des Dames par La Croix de Savoie': '≈ £46–89 pp before wine (€55–106)',
              "Restaurant Les Servages d'Armelle": 'Mains ≈ £29–42 (€35–50)', 'Le Névé': '≈ £17–25 pp (€20–30)', "L'Agora": '≈ £17–25 pp (€20–30)',
              'Le Tire-Fesses': 'Pizza/burger ≈ £12–17 (€14–20)', 'Sushi Les Carroz': '≈ £8–17 pp (€10–20)'}
dcards = ''
for d in FOOD['dinner']:
    bk = d['booking']
    url = next((w for w in bk.replace(';', ' ').split() if w.startswith('http')), '')
    how = 'Book online' if url else ('Phone ' + d['phone'].split(';')[0] if d.get('phone') else '')
    dcards += card(d['name'].replace(' par La Croix de Savoie', '').replace(' (A.P.O.)', ''), E(d['pitch']),
                   [E(d['cuisine'].split(':')[0].split(',')[0].split(';')[0][:40]), E(PRICE_NOTE.get(d['name'], '')), f"{E(str(d['walk_min']))} min walk", E(rating_short(d['rating'])), E(how)],
                   link(url, 'Book'), cls='pick' if d['name'] in ('Le Refuge 1110 m', 'Le Carnotzet') else '')
lcards = ''.join(card(m['name'].replace(" (Restaurant Lounge Bar d'altitude)", ''), E(m['pitch']), [E(m['for'].split(';')[0]), E(rating_short(m['rating'])), E(m['how_to_reach'].split('.')[0])]) for m in FOOD['mountain_lunch'])
acards = ''.join(card(a['name'], E(a['why']), [E(a['type'].split(':')[0]), f"{E(str(a['walk_min']))} min", E(rating_short(a['rating']))]) for a in FOOD['apres'])
gcards = ''.join(card(g['name'], E(g.get('note', '')), [E(g['type'].split(',')[0].split(':')[0]), f"{E(str(g['walk_min']))} min" if str(g.get('walk_min', '')).isdigit() else '', E(str(g.get('hours', ''))[:60])])
                 for g in FOOD['breakfast_groceries'] if g['name'] not in ('Sherpa / Super U', 'SPAR Les Carroz', 'Boulangerie-Pâtisserie des Campanules'))
eat_inner = (photo(FONDUE['url'], FONDUE['page'], FONDUE['subject'], FONDUE['author'], FONDUE['license'])
             + '<p class="sub-h">Four nights, four dinners</p>' + plan
             + '<p class="sub-h">Dinner in the village</p><div class="grid3">' + dcards + '</div>'
             + '<p class="sub-h">Lunch on the mountain</p><div class="grid3">' + lcards + '</div>'
             + '<p class="sub-h">Après-ski</p><div class="grid3">' + acards + '</div>'
             + '<p class="sub-h">Breakfast, groceries, a raclette night in</p><div class="grid3">' + gcards + '</div>'
             + '<div class="callout" style="margin-top:1.2rem"><b>Raclette night in the chalet:</b> Terre d’Alpage (cheese shop, 3 min) lends the raclette machine for free; Le Boeuf Carroz’te makes the meat platter to order. No market during our stay (it’s on Tuesdays).</div>')
eat = section('eat', '食', 'Eat and drink', 'Cheese, mostly. Some steak.',
              'Every restaurant below is a 2–8 minute walk from the chalet unless marked. Six at one table fills small rooms fast, so book the big dinners now.', eat_inner)

# fun
fcards = ''
for f in FUN['fun'][:11]:
    price = str(f['price_eur_pp'])
    fcards += card(f['name'].split(' (')[0].replace('Aquacime', 'Aquacîme').replace('Platieres', 'Platières'), E(f['what'].split('. ')[0] + '.'),
                   [f"€{E(price.split(' ')[0])}" + (' pp' if price.split(' ')[0].replace('.', '').isdigit() else '') if price[0].isdigit() else E(price[:40]),
                    E(str(f['walk_min_from_place_des_aravis']).split(':')[0][:40]) + (' min walk' if str(f['walk_min_from_place_des_aravis']).isdigit() else ''),
                    'When: ' + E(f['best_slot'].split(';')[0].split(',')[0][:70])],
                   link(f.get('booking_url', ''), 'Details'), cls='pick' if int(f['rank']) <= 3 else '')
on_now = ''.join(f'<li>{E(x)}</li>' for x in FOOD['market']['events_during_stay'])
fun_inner = (photo(IMG['mood_apres'][0]['url'], IMG['mood_apres'][0]['page'], IMG['mood_apres'][0]['subject'], IMG['mood_apres'][0]['author'], IMG['mood_apres'][0]['license'])
             + '<p class="sub-h">Ranked for our group</p><div class="grid3">' + fcards + '</div>'
             + '<p class="sub-h">On while we’re there</p><div class="card"><ul class="small" style="margin:0;padding-left:1.1rem;display:grid;gap:.4rem">' + on_now + '</ul></div>'
             + '<div class="callout" style="margin-top:1.2rem"><b>Sunday morning before the 14:00 minibus:</b> ice rink 10:00–12:00, the gondola up for coffee and the view (£8 return), or the free Figaro slope. Annecy and Samoëns don’t fit the time.</div>')
fun = section('do', '遊', 'After skiing', 'Things to do in the afternoons',
              'The lessons end at noon, so afternoons and evenings are free. Ranked for a mixed group: no skiing needed for the top five.', fun_inner, alt=True)

nav = '''<header class="bar" id="bar"><div class="wrap">
  <a class="brand" href="trip.html" lang="zh-Hant">滑雪團</a>
  <nav aria-label="Sections"><a href="#essentials">Essentials</a><a href="#passes">Passes</a><a href="#rental">Rental</a><a href="#map">Map</a><a href="#eat">Eat</a><a href="#do">Do</a><a href="trip.html">Trip hub ↗</a></nav>
</div></header>'''
foot = f'''<footer><div class="wrap" style="display:grid;gap:.6rem">
<p>Checked {CHECKED} against official sites (grand-massif.com, lescarroz.com, esf-lescarroz.com, shop booking pages) plus Google and TripAdvisor ratings. Prices are 2026/27 unless marked as estimates; pounds at £0.835 per euro.</p>
<p><a href="{TRIP_URL}">← Back to the trip hub</a> · Map © OpenStreetMap contributors.</p>
<p>Photos: Les Carroz by {HERO['author']} ({HERO['license']}); others credited on each image, via Wikimedia Commons.</p>
</div></footer>
<a class="btn back" href="{TRIP_URL}">Trip hub</a>'''

body = nav + '<main>' + hero + intro + ess + mapsec + passes + rental + eat + fun + '</main>' + foot
tpl = open(os.path.join(ROOT, 'tools', 'village_template.html'), encoding='utf-8').read()
out = tpl.replace('<!--BODY-->', body).replace('/*__DATA__*/', 'window.PINS = ' + json.dumps(PINS, ensure_ascii=False) + ';')
with open(os.path.join(ROOT, 'village.html'), 'w', encoding='utf-8') as fh:
    fh.write(out)
print('village.html built', len(out) // 1024, 'KB')
