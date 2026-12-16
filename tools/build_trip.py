"""Build trip.html (the post-booking hub) from locked booking facts + research/pt_*.json. All money is computed here."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda f: json.load(open(os.path.join(ROOT, 'research', f)))
X, P3 = R('bn_extras.json'), R('round3_flaine.json')
SKI, TF, ADM = R('pt_ski.json'), R('pt_transfer_food.json'), R('pt_admin.json')
VOTE_API = 'https://script.google.com/macros/s/AKfycbx0xpQ9m3imgIU_5_4CmxtLu7ZN25M8bm75yihH3UCwl_4WYvLk50gJM9m-LfPcY2tR8w/exec'

CREW = ['Joaquin', 'Juan', 'Chloe', 'Kannes', 'Ina', 'Natasha']
GIRLS = ['Chloe', 'Kannes', 'Ina', 'Natasha']
FX = 0.835                   # £ per €, open.er-api.com 14 Dec 2026 (USD/GBP 0.77397, USD/EUR 0.92692); converts euro entries and estimates
FLIGHTS_TOTAL = 1104.80      # Kannes, easyJet, Apple Pay Amex, 17 Oct
USD_GBP = 0.77397            # 14 Dec 2026 mid-market
CHALET_USD = 1809.98
CHALET_TOTAL = round(CHALET_USD * USD_GBP, 2)   # ≈ £1,400.87 before card FX fees; exact £ known when Airbnb charges on 20 Dec
gbp = lambda eur: eur * FX

photo3 = lambda key: next(p for p in P3['photos'] if key.lower() in p['subject'].lower())
IMG = R('images.json')
mood = lambda k, i=0: {**IMG[k][i], 'page': IMG[k][i].get('page', IMG[k][i].get('source', '')), 'author': IMG[k][i].get('author', ''), 'license': IMG[k][i].get('license', '')}
CARROZ = {'url': 'https://upload.wikimedia.org/wikipedia/commons/9/96/Lescarroz.jpg', 'page': 'https://commons.wikimedia.org/wiki/File:Lescarroz.jpg',
          'subject': "Les Carroz d'Arâches in winter", 'author': 'Jabou', 'license': 'CC BY-SA 3.0'}

exec(open(os.path.join(ROOT, 'tools', 'trip_content.py')).read())  # defines STEPS, EST_GIRL, EST_BOY, EAT, CHECK, DATES, DAYS, AROUND_CARDS

locked_pp = (FLIGHTS_TOTAL + CHALET_TOTAL) / 6
girl_rows = [{'k': 'Flights, out and back', 'v': FLIGHTS_TOTAL / 6, 'how': 'Booked and paid', 'tag': 'booked'},
             {'k': 'Chalet Éline, 4 nights', 'v': CHALET_TOTAL / 6, 'how': 'Paid by Joaquin (card charged 20 Dec) · send him your share', 'tag': 'booked'}] + EST_GIRL
boy_rows = girl_rows[:2] + EST_BOY
tot = lambda rows: sum(r['v'] for r in rows)

DATA = {
  'voteApi': VOTE_API, 'crew': CREW, 'girls': GIRLS, 'fx': FX, 'updated': UPDATED,
  'heroTag': 'Flights and the chalet are locked: six of us, four nights in the heart of Les Carroz, the whole Grand Massif on the doorstep. Here’s the money, what’s left to book, and the plan, all in one place.',
  'lockedLead': 'Both are paid or scheduled, and both have a safety net. Here are the details everyone needs.',
  'locked': [
    {'k': 'Flights · booked and paid', 'title': 'easyJet, six seats, one booking', 'total': FLIGHTS_TOTAL, 'sub': 'six seats, bags included · paid 17 Oct',
     'rows': [['Out', 'Wed 27 Jan · Southend 10:40 → Geneva 13:15 (T1)'], ['Bag drop', 'Southend 08:40–10:00'],
              ['Back', 'Sun 31 Jan · Geneva 18:25 → Gatwick 19:05 (North)'], ['Bag drop', 'Geneva 16:25–17:35'], ['Check-in', 'Opens Mon 28 Dec, 10:40']],
     'note': 'Cancelling was only possible in the first 24 hours (minus a fee), so these are fixed now. Not ATOL protected. Names must match passports; spelling fixes are free.',
     'links': [{'url': 'https://www.easyjet.com/en/manage-bookings', 'label': 'Manage booking on easyJet ↗'}]},
    {'k': 'Chalet · booked by Joaquin', 'title': 'Chalet Éline, Les Carroz centre', 'total': CHALET_TOTAL, 'sub': f"${CHALET_USD:,.2f} ≈ £{CHALET_TOTAL:,.0f} at today’s rate · ≈ £{CHALET_TOTAL / 6:.2f} each · charged 20 Dec",
     'rows': [['Check-in', 'Wed 27 Jan from 16:00 · self check-in, smart lock'], ['Checkout', 'Sun 31 Jan by 10:00'], ['Rooms', 'Suite with own bathroom + two twin rooms + sofa bed'],
              ['Host', 'Carole · accepted, sends arrival details before we come'], ['Address', 'Released by Airbnb about a month before']],
     'note': 'Free to cancel until 16:00 (French time) on 28 December; partial refund until 16:00 on 20 January. Airbnb lists the price in dollars ($1,809.98), so the exact pound amount is set on 20 Dec.',
     'links': [{'url': 'https://www.airbnb.co.uk/rooms/48263726', 'label': 'See the chalet ↗'}]},
  ],
  'money': {
    'lead': 'Joaquin books and pays; shares go to him. The list below keeps track: Joaquin adds each booking, and “Settle up” shows what each person owes him.',
    'lockedPP': locked_pp,
    'tiles': [{'k': 'Chalet share · now', 'v': f"≈ £{CHALET_TOTAL / 6:,.0f}", 's': 'to Joaquin by Wed 23 Dec', 'gold': True},
              {'k': 'Lessons · girls · booked', 'v': f"£{655.55 / 4:,.2f}", 's': 'each, to Joaquin by Wed 23 Dec', 'gold': True},
              {'k': 'Minibus · booked', 'v': f"≈ £{393.30 / 6 * FX:,.2f}", 's': 'each, return · to Joaquin by Wed 23 Dec', 'gold': True},
              {'k': 'Ski rental · January', 'v': f"≈ £{86.80 * FX:,.0f}", 's': f"girls incl. helmet · boys ≈ £{101.25 * FX:,.0f}"}],
    'people': [{'who': 'Each girl', 'total': tot(girl_rows), 'rows': girl_rows}, {'who': 'Each boy', 'total': tot(boy_rows), 'rows': boy_rows}],
  },
  'seed': [
    {'id': 'seed-lessons', 'payer': 'Joaquin', 'amount': 655.55, 'cur': 'GBP', 'for': GIRLS, 'what': 'ESF private lessons, 3 × 3 h', 'note': 'Charged 16 Dec (€783)'},
    {'id': 'seed-minibus', 'payer': 'Joaquin', 'amount': 393.30, 'cur': 'EUR', 'for': CREW, 'what': 'Alps2Alps minibus, Geneva ⇄ Les Carroz', 'note': 'Booked 16 Dec'},
    {'id': 'seed-chalet', 'payer': 'Joaquin', 'amount': CHALET_TOTAL, 'cur': 'GBP', 'for': CREW, 'what': 'Chalet Éline, 4 nights', 'note': f'${CHALET_USD:,.2f} at today’s rate; exact £ once charged on 20 Dec'},
  ],
  'now': NOW, 'nextLead': NEXT_LEAD, 'steps': STEPS,
  'daysLead': DAYS_LEAD, 'days': DAYS,
  'around': {'lead': AROUND_LEAD, 'cards': AROUND_CARDS},
  'eat': {'lead': EAT_LEAD, 'photos': [mood('mood_fondue', 0), mood('mood_apres', 1), mood('mood_fondue', 2)], 'list': EAT},
  'gear': GEAR, 'check': CHECK, 'kitLead': KIT_LEAD, 'kit': KIT, 'dates': DATES, 'cal': CAL,
  'endTag': 'First turns on Thursday morning, fondue by Thursday night, Mont Blanc across the valley all week.',
  'foot': FOOT,
  'photos': {'hero': {**photo3('Mont Blanc from'), 'page': photo3('Mont Blanc from').get('page', '')}, 'end': CARROZ},
}
tpl = open(os.path.join(ROOT, 'tools', 'trip_template.html')).read()
open(os.path.join(ROOT, 'trip.html'), 'w').write(tpl.replace('/*__DATA__*/', 'window.TRIP = ' + json.dumps(DATA, ensure_ascii=False) + ';'))
print(f"trip.html built | locked pp £{locked_pp:.2f} | girl £{tot(girl_rows):.0f} | boy £{tot(boy_rows):.0f}")
