# Content for trip.html. Exec'd inside build_trip.py, so X, SKI, TF, ADM, gbp, FX are in scope.
UPDATED = 'Monday 14 December'
FOOT = 'Bookings from the confirmation emails and screenshots. Lesson, minibus and rental prices re-checked live on 14 Dec 2026; other prices from 18 Oct 2026 and are marked as estimates where the 2026/27 rates aren’t out yet.'

DAYS_LEAD = 'Lessons in the mornings, the whole Grand Massif in the afternoons, a proper dinner every night.'
DAYS = [
  {'d': 'Wed 27 Jan', 'h': 'Travel day', 'items': [['07:30', 'Train from Liverpool Street to Southend Airport (about 55 min)'], ['08:40', 'Bag drop opens; it closes at 10:00'], ['10:40', 'easyJet to Geneva'], ['13:15', 'Land, T1. Border check, then minibus (about 1 h 15)'], ['15:30', 'Carrefour in the centre; collect skis downstairs'], ['16:00', 'Chalet check-in, smart lock'], ['20:00', 'First dinner out']]},
  {'d': 'Thu 28 Jan', 'h': 'First tracks', 'items': [['08:45', 'Bus or 10-min walk to the Kédeuze gondola'], ['09:30', 'Girls: lesson 1 (2 h)'], ['09:00', 'Boys: up to Flaine and the Grandes Platières'], ['12:30', 'Lunch on a mountain terrace'], ['14:00', 'Girls practise on the easy runs'], ['19:30', 'Fondue night']]},
  {'d': 'Fri 29 Jan', 'h': 'Getting it', 'items': [['09:30', 'Girls: lesson 2'], ['09:00', 'Boys: Samoëns and the Cascades run'], ['13:00', 'Everyone meets for lunch'], ['16:30', 'Après in the village'], ['20:00', 'Dinner in the chalet']]},
  {'d': 'Sat 30 Jan', 'h': 'All together', 'items': [['09:30', 'Girls: lesson 3'], ['12:30', 'Lunch together up top'], ['14:00', 'One easy run as six'], ['20:00', 'Last big dinner out']]},
  {'d': 'Sun 31 Jan', 'h': 'Home', 'items': [['09:30', 'Pack, clean up, leave by 10:00'], ['10:00', 'Bags with Carole if she agrees; morning ski or a long brunch'], ['14:00', 'Minibus from the chalet'], ['15:30', 'Geneva; bag drop closes 17:35'], ['18:25', 'Fly'], ['19:05', 'Gatwick North']]},
]

AROUND_LEAD = 'The chalet is in the centre, next to the tourist office. Every free ski bus stops there, and the gondola is a ten-minute walk.'
AROUND_CARDS = ["""<h4>Chalet → slopes</h4>
<div class="tw"><table><thead><tr><th>Route</th><th class="r">Time</th></tr></thead><tbody>
<tr><td>Walk to the ski-bus stop at the tourist office</td><td class="r num">2–5 min</td></tr>
<tr><td>Bus, tourist office → Kédeuze gondola</td><td class="r num">3 min</td></tr>
<tr><td>Walk straight to the gondola</td><td class="r num">about 10 min</td></tr>
</tbody></table></div>
<p class="small"><b>Rule of thumb:</b> if a bus isn’t due within 5 minutes, walk. For the 09:00 lesson, leave at 08:35 (day 1: 08:20, to buy passes).</p>
<p class="small"><b>Skip the carrying:</b> leave skis and boots overnight at the gondola (rental shops or the ski room) and walk over in snow boots.</p>""",
"""<h4>Free ski bus, morning departures</h4>
<p class="small">From the tourist office to the gondola, about every 10–15 min:</p>
<p class="num" style="font:500 1rem/1.9 var(--f-label)">08:03 · 08:16 · 08:19 · 08:33 · 08:45 · 08:58 · 09:10 · 09:19 · 09:35 · 09:43 · 10:00 · 10:09</p>
<p class="small">Back from the gondola about every 15 min until about 18:30. Skis allowed on board.</p>
<p class="small muted">2025/26 timetable; the 2026/27 one comes out in December. The walk to the stop is an estimate until Airbnb releases the address.</p>
<div class="links"><a class="btn soft" href="https://www.lescarroz.com/navettes-skibus/" target="_blank" rel="noopener">Ski-bus page ↗</a><a class="btn soft" href="https://www.lescarroz.com/content/uploads/2025/12/FINAL-2CCAM_DEPLIANT_SKIBUS_26_WEB.pdf" target="_blank" rel="noopener">Timetable PDF ↗</a></div>"""]

KIT_LEAD = 'Rent the hard kit by the gondola. Buy the warm layers before you go; they’re yours for every trip after.'
KIT = [{'item': k['item'].replace('(for the one who feels the cold)', '(extra warm)'), 'buy_or_rent': k['buy_or_rent'].capitalize(),
        'price': (f"£{k['price_gbp']:.2f}" if isinstance(k['price_gbp'], (int, float)) else f"£{k['price_gbp']}"), 'url': k.get('url', ''),
        'note': k.get('note', '').replace('For the one who feels the cold', 'If you feel the cold').replace('for the one who feels the cold', 'if you feel the cold')} for k in X['kit']]
KIT += [{'item': 'Snow boots with grip', 'buy_or_rent': 'Bring', 'price': 'own pair', 'url': '', 'note': 'For the walk to the gondola; nobody wants 10 minutes in ski boots'},
        {'item': 'Portable carbon-monoxide alarm', 'buy_or_rent': 'Buy, one for the chalet', 'price': 'about £20', 'url': 'https://www.amazon.co.uk/s?k=portable+carbon+monoxide+alarm', 'note': 'Airbnb says the chalet has no CO alarm and suggests bringing one'},
        {'item': 'EU plug adapters', 'buy_or_rent': 'Bring', 'price': 'about £5', 'url': '', 'note': 'France uses type E/F sockets'}]

# ---------- transfer + food (from pt_transfer_food.json) ----------
A2A = next(o for o in TF['transfers']['options'] if o['id'] == 'alps2alps_private')
TRANSFER_PP = gbp(float(A2A['total_eur']) / 6)
TRANSFER_STEP = {'id': 'transfer', 'title': 'Minibus, Geneva ⇄ Les Carroz', 'who': 'One volunteer books for six', 'when': 'By 2 December', 'tag': 'to do',
  'lead': 'No shared or public bus runs from Geneva to Les Carroz on a Wednesday, so a private minivan is the way up. Book the return with flight tracking. Sunday pickup at 14:00 gets us to Geneva around 15:30, comfortably ahead of the new border check and the 17:35 bag-drop close.',
  'opts': [{'name': 'Alps2Alps private minivan', 'price': '€371', 'unit': '≈ €62 each · return, 6 people + 6 bags', 'note': 'Cheapest live door-to-door quote. Free cancellation to 24 h. The quote used an 11:30 Sunday pickup: change it to 14:00 and re-check the price.', 'url': A2A['booking'], 'rec': True, 'cta': 'Alps2Alps ↗'},
           {'name': 'Suntransfers private minivan', 'price': '€439', 'unit': '≈ €73 each · return', 'note': 'Our exact flights entered; free cancellation.', 'url': 'https://www.suntransfers.com/geneva-airport-to-les-carroz-daraches', 'cta': 'Suntransfers ↗'},
           {'name': 'Sunday only: FlixBus shuttle', 'price': '€39.50', 'unit': 'each, one way', 'note': 'Leaves the tourist office (next to the chalet) 14:20, Geneva 15:40. Pair with a private transfer up on Wednesday.', 'url': 'https://global.flixbus.com/bus-routes/bus-geneva-airport-les-carroz', 'cta': 'FlixBus ↗'}],
  'how': 'Arrival: flight U2 5741, Geneva 13:15. Return: pickup Les Carroz centre Sun 31 Jan 14:00 for U2 8490 at 18:25. 6 adults, 6 suitcases, no skis.'}

# ---------- money still to come (estimates) ----------
LES_EUR = 480 / 4                     # ESI private, ESTIMATE ~€160 x 3 mornings for 4
BEG_PASS_EUR = 3 * 28 + 2             # Les Carroz Débutant, day by day + skicard
GM_PASS_EUR = 3 * 63 + 2              # Grand Massif 3 days + skicard
INS_SKI_EUR = 3 * 3.7                 # Mon Assurance Ski, ESTIMATE
RENT_BEG_EUR, RENT_PERF_EUR = 86.80, 101.25
TRAVEL_INS_GBP = 35                   # ESTIMATE, winter-sports single trip
transfer_pp = TRANSFER_PP             # set from pt_transfer_food.json below
common_est = [{'k': 'Minibus, Geneva ⇄ Les Carroz', 'v': transfer_pp, 'how': 'One volunteer books for six', 'tag': 'estimate'},
              {'k': 'Travel insurance, winter sports', 'v': TRAVEL_INS_GBP, 'how': 'Each of us buys our own', 'tag': 'estimate'}]
EST_GIRL = common_est + [{'k': 'Lessons, 3 mornings', 'v': gbp(LES_EUR), 'how': 'One booking for the four girls', 'tag': 'estimate'},
                         {'k': 'Beginner lift pass, 3 days', 'v': gbp(BEG_PASS_EUR + INS_SKI_EUR), 'how': 'Day by day at the gondola, with ski insurance', 'tag': 'estimate'},
                         {'k': 'Skis, boots, helmet', 'v': gbp(RENT_BEG_EUR), 'how': 'Skiset, in the chalet building', 'tag': 'estimate'}]
EST_BOY = common_est + [{'k': 'Grand Massif pass, 3 days', 'v': gbp(GM_PASS_EUR + INS_SKI_EUR), 'how': 'Online the week before', 'tag': 'estimate'},
                        {'k': 'Performance skis (if not bringing own)', 'v': gbp(RENT_PERF_EUR), 'how': 'Skiset, in the chalet building', 'tag': 'estimate'}]

LESSON_REQ = """Subject: Private ski lessons for 4 adult women, Thu 28 – Sat 30 Jan 2027

Hello,

We would like to book one private instructor for 4 adult women on Thursday 28, Friday 29 and Saturday 30 January 2027, 2 hours each morning, ideally 10:00–12:00, meeting at the Kédeuze gondola in Les Carroz.

Three are near-beginners who have skied once or twice and are still on green runs; the fourth is a cautious intermediate happy to stay with the group. One of them is nervous after a fall and feels the cold, so we are looking for a patient, calm, English-speaking instructor who enjoys building confidence. We would love the same instructor all three days.

Could you confirm availability, the total price for the 4 of us, and your cancellation policy?

Thank you very much,
[Name]"""

CAROLE_MSG = """Hi Carole! Thank you, we're really looking forward to staying at Chalet Éline (27–31 Jan, 6 adults).
1. Could we check in a little earlier on Wed 27? We land in Geneva at 13:15 and should arrive around 15:00. If not, could we leave our bags?
2. Could we leave our bags after checkout on Sun 31? Our transfer leaves around 14:00.
3. Are linen and towels included for 6?
4. Is there a ski locker or boot dryer we can use, and any restaurant you'd recommend for a group of 6?
Merci beaucoup !"""

NEXT_LEAD = 'Each item has a deadline that keeps the best option open, a recommended choice and a backup. Pick one up, book it, then add what you paid to the list above.'

CHECK = [
  {'when': 'This week', 'items': [{'t': 'Passport issued after 28 Jan 2017 and valid to 1 May 2027', 'url': 'https://www.gov.uk/renew-adult-passport', 'cta': 'Renew ↗'},
                                  {'t': 'Travel insurance with winter sports and helicopter rescue', 'url': 'https://www.snowcard.co.uk', 'cta': 'Quote ↗'},
                                  {'t': 'Send your share of the flights to Kannes'}]},
  {'when': 'By early December', 'items': [{'t': 'GHIC card ordered (free, NHS site)', 'url': 'https://www.nhs.uk/using-the-nhs/healthcare-abroad/apply-for-a-free-uk-global-health-insurance-card-ghic/', 'cta': 'NHS ↗'},
                                          {'t': 'Ski sizes posted in the group chat (height, weight, shoe size)'},
                                          {'t': 'Warm layers bought: base layers, ski socks, gloves, goggles'},
                                          {'t': 'A card with no foreign-exchange fees (Monzo, Starling, Revolut…)'}]},
  {'when': 'Late December', 'items': [{'t': 'Send your chalet share to Joaquin (card charged 20 Dec)'},
                                      {'t': 'Passport details to Kannes for online check-in (opens 28 Dec)'},
                                      {'t': 'Boarding passes in your phone wallet'}]},
  {'when': 'The week before', 'items': [{'t': 'Check the Liverpool Street → Southend train for Wed 27 (engineering works)', 'url': 'https://www.greateranglia.co.uk', 'cta': 'Greater Anglia ↗'},
                                        {'t': 'Cabin bag under 45 × 36 × 20 cm unless you’ve paid for a large one'},
                                        {'t': 'Share bags sensibly: weigh the hold bags'},
                                        {'t': 'Download the Grand Massif app and the ski-bus timetable'}]},
  {'when': 'Packing', 'items': [{'t': 'Passport, GHIC, insurance number (screenshot), boarding pass'}, {'t': '€50–100 cash, card'},
                                {'t': 'Non-British UK residents: eVisa / share code access'}, {'t': 'Snow boots, gloves, goggles, sun cream, lip balm'},
                                {'t': 'Portable CO alarm (one for the chalet)'}, {'t': 'EU plug adapter, phone charger, power bank'}]},
]

# Calendar entries. Times in UTC (France/Switzerland = UTC+1 in winter, London = UTC+0). All-day entries use YYYYMMDD.
LOC_CHALET = 'Chalet Éline, 40 place des Aravis, 74300 Les Carroz d’Arâches, France'
TRIP_URL = 'https://joaquinhuigomez.github.io/ski-trip-2027/trip.html'
CAL = {
  'deadline1': {'title': 'Ski trip: check passport + buy travel insurance', 'start': '20261025', 'end': '20261026', 'loc': '', 'details': 'Passport issued on/after 28 Jan 2017 and valid to 1 May 2027. Winter-sports insurance with helicopter rescue.'},
  'lessons': {'title': 'Ski trip: book the girls’ lessons', 'start': '20261115', 'end': '20261116', 'loc': '', 'details': 'ESI Grand Massif first choice. Request text on the trip page.'},
  'dec2': {'title': 'Ski trip: book minibus, ski rental, GHIC', 'start': '20261202', 'end': '20261203', 'loc': '', 'details': 'Alps2Alps return (Sunday pickup 14:00). Skiset in the chalet building. GHIC free on the NHS site.'},
  'charge': {'title': 'Ski trip: Airbnb charges the chalet ($1,809.98)', 'start': '20261220', 'end': '20261221', 'loc': '', 'details': 'Send your chalet share to Joaquin.'},
  'checkin': {'title': 'Ski trip: easyJet online check-in opens', 'start': '20261228T104000Z', 'end': '20261228T110000Z', 'loc': '', 'details': 'Send passport details to Kannes, who checks in all six. Also the last day to cancel the chalet for free (16:00 French time).'},
  'out': {'title': '✈️ easyJet U2 5741 Southend → Geneva', 'start': '20270127T104000Z', 'end': '20270127T121500Z', 'loc': 'London Southend Airport (SEN)', 'details': 'Bag drop 08:40–10:00. Train from Liverpool Street around 07:30. Lands Geneva 13:15 (T1).'},
  'chalet': {'title': '🏔️ Chalet Éline, Les Carroz', 'start': '20270127T150000Z', 'end': '20270131T090000Z', 'loc': LOC_CHALET, 'details': 'Check-in from 16:00 (smart lock), checkout by 10:00. Host: Carole, via Airbnb.'},
  'transfer': {'title': '🚐 Minibus Les Carroz → Geneva Airport', 'start': '20270131T130000Z', 'end': '20270131T143000Z', 'loc': 'Les Carroz centre', 'details': 'Pickup 14:00 for the 18:25 flight. Bag drop at Geneva closes 17:35.'},
  'back': {'title': '✈️ easyJet U2 8490 Geneva → Gatwick', 'start': '20270131T172500Z', 'end': '20270131T190500Z', 'loc': 'Geneva Airport (GVA), T1', 'details': 'Bag drop 16:25–17:35. Lands Gatwick North 19:05.'},
}
for c in CAL.values():
    c['details'] += ' Trip page: ' + TRIP_URL
DATES = [
  {'date': 'By 25 Oct', 'what': 'Everyone checks their passport dates; insurance bought', 'hot': True, 'cal': 'deadline1'},
  {'date': 'Mid-November', 'what': 'Lessons booked for the girls', 'cal': 'lessons'},
  {'date': 'By 2 Dec', 'what': 'Minibus booked · GHIC ordered · ski rental booked (early Dec)', 'cal': 'dec2'},
  {'date': 'Sun 20 Dec', 'what': 'Airbnb charges Joaquin’s card ($1,809.98); chalet shares to Joaquin', 'cal': 'charge'},
  {'date': 'Sun 27 Dec', 'what': 'Airbnb sends the chalet’s exact address (about a month before)'},
  {'date': 'Mon 28 Dec', 'what': 'Online check-in opens 10:40 · last day to cancel the chalet free (16:00 French time)', 'hot': True, 'cal': 'checkin'},
  {'date': 'Week of 18 Jan', 'what': 'Boys buy Grand Massif passes; dinners booked; Carole confirms bag drop'},
  {'date': 'Wed 27 Jan', 'what': 'Southend by 08:45 · fly 10:40 · chalet from 16:00', 'hot': True, 'cal': ['out', 'chalet']},
  {'date': 'Sun 31 Jan', 'what': 'Checkout 10:00 · minibus 14:00 · fly 18:25', 'hot': True, 'cal': ['transfer', 'back']},
]


EAT_LEAD = 'Book the big dinners a couple of weeks ahead: six at one table fills small rooms fast in January. One chalet fondue night saves money and is half the fun.'
def _r(name, t, price, book, url=None, why=None, cta=None):
    r = next((x for x in TF['restaurants'] + TF['apres'] if x['name'].startswith(name)), {})
    return {'t': t, 'name': r.get('name', name), 'why': why or r.get('why', ''), 'price': price, 'book': book or r.get('phone', ''), 'url': url, 'cta': cta}
EAT = [
  _r('Le Refuge 1110m', 'Fondue & raclette · the big cheese night', '€€', 'Book ahead · +33 4 50 90 15 63', why='Best-rated Savoyard in the village (Google 4.8 from 699). The one to book first.'),
  _r('Bistro Grill du Gron', 'Fire-grilled steak', '€€–€€€', 'Book ahead · +33 4 50 18 62 12'),
  _r('Aux Petits Oignons', 'Bistro · tables for 8', '€€', 'Book ahead · +33 4 50 90 36 93', url='https://www.apo74.fr', cta='Website ↗'),
  _r('Le Carnotzet', 'Modern alpine, main square', 'Mains €17–25 · fondue €26', '+33 4 50 90 07 64'),
  _r('Le Take Off', 'Classic French · 5.0 everywhere', '€€', 'Small room, book early · +33 4 50 90 51 57'),
  _r('La Table des Dames', 'The splurge night', '€€€', 'Online booking · +33 4 50 90 00 26', url='https://www.lacroixdesavoie.fr', cta='Website ↗'),
  _r('Le Tire-Fesses', 'Pizza & burgers by the gondola', '€', '+33 4 50 90 38 48'),
  {'t': 'Lunch on the slopes', 'name': 'L’Anfionne or La Cupesse', 'why': 'Terraces at the Plein Soleil chairlift above Les Carroz; Le K at the top of the gondola for quick self-service.', 'price': '€€', 'book': 'Walk in', 'url': None},
  _r('Le Marlow', 'Après-ski · main square', '€€', 'No booking needed'),
  _r('Le Grizzly', 'Après-ski · pub', '€', 'Walk in'),
  {'t': 'Chalet fondue night', 'name': 'Fondue de Ski, Le Grenier Savoyard', 'why': 'Ready-to-melt fondue kits with the pot and burner lent free. Order online, collect after skiing.', 'price': 'Price on site', 'book': '+33 4 50 90 04 32', 'url': 'https://www.fonduedeski.com', 'cta': 'Order ↗'},
  {'t': 'Groceries', 'name': 'Carrefour Montagne, village centre', 'why': 'Open daily about 07:30–20:00, a short walk from the chalet. Fondue and raclette cheese, bread baked on site.', 'price': '', 'book': '04 50 18 60 00', 'url': None},
]
EAT_STEP = {'id': 'dinners', 'title': 'Book two dinners', 'who': 'Anyone · by phone or email', 'when': 'Two weeks before', 'tag': 'to do',
  'lead': 'Le Refuge for the big fondue night (Thursday) and one non-cheese night (Grill du Gron or Le Take Off, Saturday). Keep Friday for a chalet fondue kit.',
  'opts': [{'name': 'Le Refuge 1110m', 'price': '€€', 'note': 'Fondue & raclette, best-rated in the village', 'rec': True},
           {'name': 'Bistro Grill du Gron', 'price': '€€–€€€', 'note': 'Fire-grilled steak, small room'},
           {'name': 'Le Take Off', 'price': '€€', 'note': 'Classic French, perfect reviews'}],
  'how': 'Full list with phone numbers in the Eat section below.'}

INS = ADM['insurance']['providers']
STEPS = [
  {'id': 'passports', 'title': 'Check your passport', 'who': 'Everyone · 2 minutes', 'when': 'This week · by 25 Oct', 'tag': 'to do',
   'lead': 'The new EU border system is strict on two dates: your passport must be issued on or after 28 January 2017 and valid until at least 1 May 2027. British passports renewed before late 2018 can fail on the issue date even when the expiry looks fine. Renewing takes about 3 weeks in the UK and much longer for HKSAR from London.',
   'opts': [{'name': 'British passport renewal', 'note': 'About 3 weeks online', 'url': 'https://www.gov.uk/renew-adult-passport', 'cta': 'gov.uk ↗'},
            {'name': 'Entry rules, Switzerland & France', 'note': 'Official FCDO pages', 'url': 'https://www.gov.uk/foreign-travel-advice/switzerland/entry-requirements', 'cta': 'FCDO ↗'}]},
  {'id': 'insurance', 'title': 'Travel insurance with winter sports', 'who': 'Everyone · buy your own', 'when': 'This week', 'tag': 'to do',
   'lead': 'Buy now so cancellation cover starts while our bookings are still ahead. Must include helicopter rescue, piste skiing, ski equipment and lessons. The free GHIC card helps with French state healthcare but not rescue or repatriation.',
   'opts': [{'name': p['name'], 'price': p.get('indicative_price', '').replace('about ', '≈ ').split(';')[0], 'note': p['why'], 'url': p['link'], 'rec': i == 0, 'cta': 'Get a quote ↗'} for i, p in enumerate(INS[:3])]},
  {'id': 'lessons', 'title': 'Lessons for the girls', 'who': 'One of the girls books for four', 'when': 'By mid-November', 'tag': 'to do',
   'lead': 'One private instructor for all four, three mornings at 10:00, meeting at the Kédeuze gondola. Late January is quiet, but the best English-speaking instructors book up first. Send the message below to the first two; book whichever replies with a good instructor.',
   'opts': [{'name': 'ESI Grand Massif', 'price': '≈ €480', 'unit': '≈ €120 each · 4-person price on request', 'note': 'English, up to 4 per lesson, 5.0 from 128 reviews. Full refund if cancelled 48 h ahead.', 'url': 'https://www.esi-grandmassif.com/carroz-fr/produits/lp-ski-snowboard.html', 'rec': True, 'cta': 'ESI ↗'},
            {'name': 'Montagne Activités (Fred)', 'price': '€450', 'unit': '€112.50 each', 'note': 'Independent instructor, cheapest published price for 4. No public reviews found; ask about cancellation.', 'url': 'http://www.montagneactivites.com', 'cta': 'Website ↗'},
            {'name': 'ESF Les Carroz', 'price': '€732', 'unit': '€183 each · two instructors of 2', 'note': 'The big French school, max 2 per private instructor. Keeps 50% if cancelled within 15 days.', 'url': 'https://www.esf-lescarroz.com/adultes/lecons-particulieres-adultes/', 'cta': 'ESF ↗'}],
   'copy': LESSON_REQ, 'copyLabel': 'Request to email the school'},
  TRANSFER_STEP,
  {'id': 'rental', 'title': 'Skis, boots and helmets', 'who': 'One person books all six', 'when': 'Early December', 'tag': 'to do',
   'lead': 'The Skiset shop is in the chalet building itself, so there’s nothing to carry. Online prices are 25–30% below the shop. Booking early guarantees sizes; cancelling is free until 24 h before. Collect on Wednesday when we arrive.',
   'opts': [{'name': 'Skiset Les Carroz by Rossignol', 'price': '€86.80', 'unit': 'beginner pack + helmet, 3 days', 'note': 'In Chalet Éline, 40 place des Aravis. Boys: Performance €85.40 or Excellence €101.25 for 3 days.', 'url': 'https://www.skiset.co.uk/ski-resort/les-carroz/shops/alain-sport', 'rec': True, 'cta': 'Book on Skiset ↗'},
            {'name': 'Intersport, village centre', 'price': '€54', 'unit': 'beginner pack, 3 days, no helmet', 'note': 'Cheaper on paper; helmet extra and a short walk away.', 'url': 'https://www.intersportrent.com/en/ski-rental/france/les-carroz-daraches', 'cta': 'Intersport ↗'}],
   'how': 'Need everyone’s height, weight, shoe size and level. Collect the sizes in the group chat first.'},
  {'id': 'ghic', 'title': 'GHIC health card', 'who': 'Everyone, if you don’t have a valid one', 'when': 'By 2 December', 'tag': 'to do',
   'lead': 'Free, from the NHS site only (ignore paid lookalikes). It takes up to 15 working days to arrive. Non-British UK residents qualify for France too.',
   'opts': [{'name': 'Apply on the NHS site', 'price': 'Free', 'url': 'https://www.nhs.uk/using-the-nhs/healthcare-abroad/apply-for-a-free-uk-global-health-insurance-card-ghic/', 'rec': True, 'cta': 'NHS ↗'}]},
  {'id': 'carole', 'title': 'Message Carole', 'who': 'Joaquin, on Airbnb', 'when': 'Early January', 'tag': 'to do',
   'lead': 'We land well before the 16:00 check-in and leave hours after the 10:00 checkout. A bag drop on both days makes the first and last day relaxed.',
   'copy': CAROLE_MSG, 'copyLabel': 'Message for Airbnb'},
  {'id': 'checkin', 'title': 'Online check-in', 'who': 'Kannes, for all six', 'when': 'Opens Mon 28 Dec, 10:40', 'tag': 'to do',
   'lead': 'Kannes can check everyone in from the booking. Each of us sends passport details beforehand; boarding passes go straight to phone wallets.',
   'opts': [{'name': 'easyJet manage booking', 'url': 'https://www.easyjet.com/en/manage-bookings', 'rec': True, 'cta': 'easyJet ↗'}]},
  {'id': 'passes', 'title': 'Lift passes', 'who': 'Boys online · girls on the day', 'when': 'Week of 18 January', 'tag': 'to do',
   'lead': 'Buying online costs the same as the counter for short stays, so nobody needs to rush. The girls buy the Les Carroz beginner pass each morning (€28) and only upgrade if the instructor wants bigger runs. Two village carpet lifts are free for a warm-up.',
   'opts': [{'name': 'Les Carroz beginner pass', 'price': '€28', 'unit': 'per day, buy each morning', 'note': 'Kiosks in the village centre from 08:30, or at the gondola. Add the ski insurance (about €3.70 a day).', 'url': 'https://www.skipass-grand-massif.com/en/shopping-cart', 'rec': True, 'cta': 'Pass shop ↗'},
            {'name': 'Grand Massif pass (boys)', 'price': '€189', 'unit': '3 days · €252 for 4', 'note': 'All five resorts incl. Flaine. Add €9 “Avantage Sérénité” to cancel up to the night before.', 'url': 'https://www.skipass-grand-massif.com/en/shopping-cart', 'cta': 'Pass shop ↗'}]},
  EAT_STEP,
]

# ---------- gear: rent vs buy (from pt_gear.json) ----------
GR = R('pt_gear.json')
def _verdict(it):
    r = it['recommendation'].upper()
    if r.startswith('RENT'): return 'Rent', 'rent'
    if 'OR RENT' in r or 'OTHERWISE RENT' in r: return 'Buy budget · or rent', 'either'
    return 'Buy', 'buy'
def _rent(it):
    ro = it.get('rent_option') or {}
    if not ro.get('price'): return ''
    return f"{ro['who'].split(' (')[0]}: {ro['price'].split(';')[0]}"
NAMES_G = {1: 'Base layers (top + bottoms)', 2: 'Mid layer', 3: 'Ski jacket', 4: 'Ski pants', 5: 'Ski socks ×2', 6: 'Gloves / mittens', 7: 'Goggles', 8: 'Helmet', 9: 'Neck warmer + beanie', 10: 'Small extras'}
WHY_G = {1: 'Worn against skin all day, so nobody rents them, and they cost less than a day’s hire. Reusable all winter.',
         2: 'Most of us own a fleece or light down already. Whoever feels the cold: add a synthetic insulated layer.',
         3: 'Decathlon’s £40 jacket (10,000 mm, warm to −8°C) costs about the same as hiring one. Hire makes sense for a premium look on a one-off trip.',
         4: 'Beginners sit in the snow a lot: a waterproof seat matters more than the brand. Rent together with the jacket if hiring.',
         5: 'Never rented. One thin ski sock beats two thick ones in rental boots.',
         6: 'Mittens for the girls: noticeably warmer than gloves, and beginners don’t need the dexterity.',
         7: 'No goggle rental found in Les Carroz. An all-weather lens copes with flat light and snow.',
         8: 'Skiset rents one for €12.60 for 3 days (about £11), added to the ski pack and fitted on the spot. Buy only if you’ll ski again soon.',
         9: 'Pennies, and worn on the face. The neck warmer matters more than the beanie on the slopes.',
         10: 'Hand warmers and SPF50 for face and lips; share one bottle between two or three.'}
import re as _re
def _note(n):
    n = _re.sub(r'(Bottoms|Leggings|Hat|Beanie|Sun cream|Step-up[^:]*|Gloves 100 version[^:]*):?\s*https?://\S+', '', str(n))
    n = _re.sub(r'https?://\S+', '', n).strip(' .;:')
    return n.split('. ')[0][:90]
GEAR_ITEMS = []
for idx, it in enumerate(GR['items'], 1):
    v, vc = _verdict(it)
    GEAR_ITEMS.append({'item': NAMES_G.get(idx, it['item']), 'verdict': v, 'vclass': vc, 'why': WHY_G.get(idx, it['why']), 'rent': _rent(it),
                       'tiers': [{'tier': t['tier'].capitalize(), 'name': f"{t['brand'].split(' (')[0]} · {t['product'].split(' £')[0].split(' x2')[0][:60]}", 'price': f"£{float(t['price_gbp']):.2f}".replace('.00', ''),
                                  'notes': _note(t.get('notes', '')), 'url': t.get('url', '')} for t in it['tiers']]})
GEAR_ITEMS[2]['rent'] = 'Adventure Kit Hire: jacket + pants together £75 for 10 days (premium £115), plus shipping from £15'
GEAR_ITEMS[3]['rent'] = 'Bundle with the jacket (left). Trousers alone £30 for 3 days'
GEAR_ITEMS[7]['rent'] = 'Skiset, downstairs: €12.60 for 3 days, add it to the ski booking'
KT = GR['kit_totals']
rv = KT.get('rent_outerwear_variant', {})
def _rv(k):
    vals = [v for kk, v in rv.items() if kk.startswith(k + '_') and isinstance(v, (int, float))] if isinstance(rv, dict) else []
    return f" · £{vals[-1]:,.0f} if you hire the jacket + pants" if vals else ''
GEAR = {
  'lead': 'Everyone rents skis, boots and poles at Skiset downstairs. For the rest: buy what touches skin, rent the helmet, and choose your tier for the jacket and pants. Prices checked on 18 Oct at UK shops; women’s versions shown, men’s cost about the same.',
  'totals': [{'k': 'Budget kit · Decathlon', 'v': f"£{KT['budget']['helmet_rented_at_skiset_gbp']:,.0f}", 's': 'everything below, helmet rented' + _rv('budget'), 'gold': True},
             {'k': 'Mid kit', 'v': f"£{KT['mid']['helmet_rented_at_skiset_gbp']:,.0f}", 's': 'Uniqlo, Wedze 500, Columbia, Smith, Giro' + _rv('mid')},
             {'k': 'Premium kit', 'v': f"£{KT['premium']['helmet_rented_at_skiset_gbp']:,.0f}", 's': 'Icebreaker, The North Face, Arc’teryx, Oakley' + _rv('premium')},
             {'k': 'Our pick for the girls', 'v': '≈ £200', 's': 'budget kit + merino layer and warm mittens for whoever feels the cold'}],
  'items': GEAR_ITEMS,
  'extra': ["""<h4>Renting clothes instead</h4>
<p class="small"><b>Adventure Kit Hire</b> posts to you, no deposit: jacket + pants £55 (3 days), £65 (7) or £75 (10 days, covers travel); premium £115. Shipping £15 and up, covering the return. One combined order for the group cuts shipping; ask for delivery around Mon 25 Jan.</p>
<p class="small"><b>Expedition Kit Hire:</b> full kit (jacket, salopettes, base layers, fleece, mitts) £140 a week, plus a £70 refundable deposit.</p>
<p class="small"><b>Ski Stuff</b> is closing down and selling ex-hire jackets and salopettes at £10 each plus postage, cheaper than any hire.</p>
<div class="links"><a class="btn soft" href="https://www.adventurekithire.co.uk/collections/adult-skiwear-hire" target="_blank" rel="noopener">Adventure Kit Hire ↗</a><a class="btn soft" href="https://ski-stuff.co.uk/" target="_blank" rel="noopener">Ski Stuff ↗</a></div>""",
"""<h4>Second-hand and timing</h4>
<p class="small"><b>Decathlon Second Life</b> is the safest used option: inspected, returnable, Decathlon sizing. Vinted and eBay have jackets from £5–25; check the seat and knees.</p>
<p class="small"><b>Order by 1 December.</b> Decathlon lets you try and return in store; leave room in the jacket and pants for a mid layer. Black Friday (27 Nov) is the low point for premium brands.</p>
<p class="small"><b>Layer, don’t bulk:</b> a waterproof shell + base layer + fleece beats one heavy jacket. Boys: usually only goggles and merino socks are missing.</p>
<div class="links"><a class="btn soft" href="https://www.decathlon.co.uk/browse/c0-sports/c1-skiing-snowboarding/_/N-1gzqtj2" target="_blank" rel="noopener">Decathlon ski ↗</a><a class="btn soft" href="https://www.vinted.co.uk/catalog?search_text=womens%20ski%20jacket" target="_blank" rel="noopener">Vinted ↗</a></div>"""],
}
KIT_LEAD = 'The bits people forget.'
KIT = KIT[-3:]

# ---------- December update ("This week" section) ----------
import os as _os
LES = R('dec_lessons.json')
LOG = R('dec_logistics.json') if _os.path.exists(_os.path.join(ROOT, 'research', 'dec_logistics.json')) else None
CH_USD, CH_GBP = 1809.98, round(1809.98 * 0.77397, 2)
FL_GBP = 1104.80
ESI_EUR, ESF_EUR, GUY_EUR = 480, 696, 1164.38
NOW = {
  'round': 'r5',
  'label': 'Update · Monday 14 December',
  'h': 'Six weeks to go. Two payments, one decision.',
  'lead': 'Airbnb charges the chalet on Sunday 20 December, so chalet shares go to Joaquin next week. The other big item is the girls’ instructor: late January is filling up, so we pick the school this week and send the request. Tap your picks below; everyone sees them.',
  'pay': [
    {'to': 'To Joaquin · chalet share', 'amt': f"≈ £{CH_GBP / 6:,.2f}", 'sub': f"each · ${CH_USD:,.2f} total ≈ £{CH_GBP:,.2f} at today’s rate",
     'by': 'Send by Wed 23 Dec', 'note': 'Airbnb charges Joaquin’s card in US dollars on 20 Dec. He’ll post the receipt in the group and update the exact pound figure here the same day. Until 28 Dec the booking is still free to cancel.',
     'links': [{'url': 'https://www.airbnb.co.uk/rooms/48263726', 'label': 'The chalet ↗'}]},
    {'to': 'To Kannes · flights share', 'amt': f"£{FL_GBP / 6:,.2f}", 'sub': f"each · £{FL_GBP:,.2f} total, bags included",
     'by': 'If not sent yet', 'note': 'Paid on 17 October. Already settled? Tap “Mark paid” in Settle up below so the list stays right.', 'links': []},
    {'to': 'Lessons · the four girls', 'amt': f"≈ €{ESI_EUR / 4:,.0f}", 'sub': f"each (≈ £{ESI_EUR / 4 * 0.835:,.0f}) with our pick; €{ESF_EUR / 4:,.0f} with the backup",
     'by': 'When the school confirms', 'note': 'ESI asks for payment by bank transfer once they confirm. Whoever pays adds it to “Who paid what” and the split is automatic.', 'links': []},
  ],
  'decide': [
    {'id': 'school', 'q': 'Which school for the girls’ lessons?', 'ctx': 'One private instructor for all four, three mornings (Thu 28 – Sat 30 Jan). Live prices for exactly 4 people on our dates, checked today.',
     'opts': [{'id': 'esi', 'label': 'ESI Grand Massif · by email', 'price': f"≈ €{ESI_EUR}", 'sub': f"€{ESI_EUR / 4:.0f} each · 5.0 from 128 reviews · full refund up to 48 h before · 10:00 start possible. Price from their published grid; they confirm by email.", 'rec': True, 'url': 'https://www.esi-grandmassif.com/carroz-fr/produits/lp-ski-snowboard.html', 'cta': 'ESI ↗'},
              {'id': 'esf', 'label': 'ESF Les Carroz · book online now', 'price': f"€{ESF_EUR}", 'sub': f"€{ESF_EUR / 4:.0f} each · instant booking, English · 09:00–11:00 only · 90% back until 15 days before, then 50%", 'url': 'https://ski-pro.com/en/ski-lessons/france/haute-savoie/les-carroz-daraches/esf-les-carroz/private-ski-lesson-463?participants=4', 'cta': 'Ski-Pro ↗'},
              {'id': 'guy', 'label': 'Guy C. · named instructor (Maison Sport)', 'price': f"€{GUY_EUR:,.0f}", 'sub': f"€{GUY_EUR / 4:.0f} each · 4.98 from 38 reviews · 3 h, 09:15–12:15, same person all three days · 95% back until about 6 Jan", 'url': 'https://maisonsport.com/en/profile/1253036739/guy-c', 'cta': 'Profile ↗'}]},
    {'id': 'start', 'q': 'What time should lessons start?', 'ctx': 'Later is warmer and the gondola queue is shorter; earlier leaves a longer afternoon.',
     'opts': [{'id': '10', 'label': '10:00 – 12:00', 'sub': 'Warmest, softer snow, relaxed breakfast. Lunch together straight after.', 'rec': True},
              {'id': '0930', 'label': '09:30 – 11:30', 'sub': 'A middle ground.'},
              {'id': '09', 'label': '09:00 – 11:00', 'sub': 'The only slot ESF sells online. Coldest.'}]},
    {'id': 'length', 'q': 'How long each morning?', 'ctx': 'Near-beginners usually fade after about two hours, especially in the cold.',
     'opts': [{'id': '2h', 'label': '2 hours', 'sub': 'Then hot chocolate and practice on the easy runs at your own pace.', 'rec': True},
              {'id': '3h', 'label': '3 hours', 'sub': 'More progress, but tiring; most independent instructors only sell 3 h.'}]},
  ],
  'board': [],
}
_late, _soon, _later, _done = ('late', 'Overdue · do now'), ('soon', 'This week'), ('later', 'Coming up'), ('done', 'Done')
def _b(st, item, note): return {'st': st[0], 'label': st[1], 'item': item, 'note': note}
NOW['board'] = [
  _b(_done, 'Flights for six', 'Kannes · £1,104.80, bags included'),
  _b(_done, 'Chalet Éline', f'Joaquin · ${CH_USD:,.2f} charged 20 Dec'),
  _b(_soon, 'Girls’ instructor', 'Pick above · email ESI · confirm by 22 Dec or book ESF online'),
  _b(_soon, 'Chalet shares to Joaquin', 'After the 20 Dec charge, by 23 Dec'),
  _b(_late, 'Minibus Geneva ⇄ Les Carroz', 'Was due 2 Dec · see “What’s left” for today’s prices'),
  _b(_late, 'GHIC card', 'Free on the NHS site; takes up to 15 working days, so apply today'),
  _b(_soon, 'Ski rental', 'Skiset in our building · book this week to lock sizes'),
  _b(_soon, 'Passports + insurance', 'Everyone: issued after 28 Jan 2017, valid to 1 May 2027'),
  _b(_later, 'easyJet check-in opens', 'Mon 28 Dec, 10:40 · passport details to Kannes'),
  _b(_later, 'Last free-cancel day, chalet', 'Mon 28 Dec, 16:00 French time'),
  _b(_later, 'Dinners + lift passes', 'Week of 18 January'),
]

# ---------- 14 Dec refresh of the to-do steps ----------
TRANSFER_PP = gbp(393.30 / 6)
for st in STEPS:
    if st['id'] == 'transfer':
        st.update({'when': 'Overdue · book this week', 'tag': 'to do',
          'lead': 'Live today: the Sunday 14:00 pickup costs the same as any other time. The driver tracks the flight and waits up to an hour free on Wednesday. Suntransfers has sold out for our dates, so book while Alps2Alps still has the minivan.',
          'opts': [{'name': 'Alps2Alps private minivan', 'price': '€393.30', 'unit': '€65.55 each · return, 6 people + 6 bags', 'note': 'Up to 8 seats. Free cancellation until 24 h before. Price up €22 since October (general fare rise).', 'url': 'https://www.alps2alps.com/geneva-airport/geneva-to-les-carozz-grand-massif-transfer/', 'rec': True, 'cta': 'Alps2Alps ↗'},
                   {'name': 'Ski-Lifts.com private', 'price': '€422.50', 'unit': '€70.42 each · return', 'note': 'Free cancellation until 2 days before.', 'url': 'https://www.ski-lifts.com', 'cta': 'Ski-Lifts ↗'},
                   {'name': 'Sunday only: FlixBus 14:20', 'price': '€39.74', 'unit': 'each, one way', 'note': 'No Wednesday service, so it only works paired with a private transfer up; saves nothing overall.', 'url': 'https://global.flixbus.com/bus-routes/bus-geneva-airport-les-carroz', 'cta': 'FlixBus ↗'}]})
    if st['id'] == 'rental':
        st.update({'when': 'This week', 'lead': 'Live today for 28–30 Jan. Book online to lock everyone’s sizes; cancelling is free until 24 h before. Skiing Sunday morning too? A 4th day adds about €150 for the group, and Intersport is then slightly cheaper.',
          'opts': [{'name': 'Skiset Les Carroz by Rossignol', 'price': '≈ €522–550', 'unit': 'for all six, 3 days', 'note': 'In our building. Girls: beginner pack + helmet €86.80 each. Boys: Excellence €101.25 (+€13.50 helmet). 5% off for 4+ people; €1.50 admin per item.', 'url': 'https://www.skiset.co.uk/ski-resort/les-carroz/shops/alain-sport', 'rec': True, 'cta': 'Book on Skiset ↗'},
                   {'name': 'Intersport, place de l’Ambiance', 'price': '€489.60', 'unit': 'for all six, 3 days · €522.72 for 4 days', 'note': 'Slightly cheaper; free cancellation is a paid add-on. A short walk from the chalet.', 'url': 'https://www.intersportrent.com/en/ski-rental/france/les-carroz-daraches', 'cta': 'Intersport ↗'}]})
    if st['id'] == 'lessons':
        st.update({'when': 'This week · confirm by 22 Dec', 'lead': 'Vote at the top of the page. Plan: Joaquin emails ESI today (draft ready, in French and English). If ESI hasn’t confirmed by 22 Dec, book the ESF slot on Ski-Pro, which is bookable online now.',
          'opts': [{'name': 'ESI Grand Massif', 'price': '≈ €480', 'unit': '€120 each · confirm by email', 'note': '5.0 from 128 reviews. Full refund up to 48 h. Pay by bank transfer after confirmation.', 'url': 'https://www.esi-grandmassif.com/carroz-fr/produits/lp-ski-snowboard.html', 'rec': True, 'cta': 'ESI ↗'},
                   {'name': 'ESF via Ski-Pro', 'price': '€696', 'unit': '€174 each · instant', 'note': '09:00–11:00 only, English. 90% refund until 15 days before.', 'url': 'https://ski-pro.com/en/ski-lessons/france/haute-savoie/les-carroz-daraches/esf-les-carroz/private-ski-lesson-463?participants=4', 'cta': 'Ski-Pro ↗'},
                   {'name': 'Guy C. on Maison Sport', 'price': '€1,164', 'unit': '€291 each · 3 h mornings', 'note': '4.98 from 38 reviews; named instructor all three days.', 'url': 'https://maisonsport.com/en/profile/1253036739/guy-c', 'cta': 'Profile ↗'}],
          'copy': LES['emails']['en'].split('\n', 1)[1].replace('[Name]\n[Phone]', 'Joaquin'), 'copyLabel': 'Email to ESI (lescarroz@esi-grandmassif.com)'})
    if st['id'] == 'ghic':
        st.update({'when': 'Overdue · apply today', 'lead': 'Free, NHS site only. Approval within a day, then up to 15 working days by post, so applying today still lands before we fly.'})
for c in common_est:
    if c['k'].startswith('Minibus'): c['v'] = TRANSFER_PP; c['tag'] = 'live'

# ---------- 14 Dec: dates and calendar ----------
CAL['lessons'] = {'title': 'Ski trip: lessons confirmed? (else book ESF online)', 'start': '20261222', 'end': '20261223', 'loc': '', 'details': 'If ESI hasn’t confirmed, book ESF Les Carroz on Ski-Pro (€696, 09:00–11:00). Trip page: ' + TRIP_URL}
CAL['dec2'] = {'title': 'Ski trip: book minibus + ski rental', 'start': '20261216', 'end': '20261217', 'loc': '', 'details': 'Alps2Alps return €393.30 (Sunday pickup 14:00). Skiset in the chalet building. Trip page: ' + TRIP_URL}
CAL['shares'] = {'title': 'Ski trip: send chalet share to Joaquin (≈ £233.48)', 'start': '20261223', 'end': '20261224', 'loc': '', 'details': 'Airbnb charged $1,809.98 on 20 Dec; exact £ on the trip page. Trip page: ' + TRIP_URL}
DATES = [
  {'date': 'This week', 'what': 'Vote on the lessons · Joaquin emails ESI · book minibus and ski rental · GHIC if you need one', 'hot': True, 'cal': 'dec2'},
  {'date': 'Sun 20 Dec', 'what': 'Airbnb charges Joaquin’s card ($1,809.98); he posts the receipt and the exact £', 'cal': 'charge'},
  {'date': 'Tue 22 Dec', 'what': 'Lessons confirmed, or book the ESF slot online', 'hot': True, 'cal': 'lessons'},
  {'date': 'Wed 23 Dec', 'what': 'Chalet shares to Joaquin (≈ £233.48 each)', 'cal': 'shares'},
  {'date': 'Sun 27 Dec', 'what': 'Airbnb sends the chalet’s exact address'},
  {'date': 'Mon 28 Dec', 'what': 'Online check-in opens 10:40 · last day to cancel the chalet free (16:00 French time)', 'hot': True, 'cal': 'checkin'},
  {'date': 'Week of 18 Jan', 'what': 'Boys buy Grand Massif passes; dinners booked; Carole confirms bag drop'},
  {'date': 'Wed 27 Jan', 'what': 'Southend by 08:45 · fly 10:40 · chalet from 16:00', 'hot': True, 'cal': ['out', 'chalet']},
  {'date': 'Sun 31 Jan', 'what': 'Checkout 10:00 · minibus 14:00 · fly 18:25', 'hot': True, 'cal': ['transfer', 'back']},
]
CAL.pop('deadline1', None)
for c in CAL.values():
    if TRIP_URL not in c['details']: c['details'] += ' Trip page: ' + TRIP_URL

# ---------- 14 Dec: stay re-check (live Airbnb + Booking.com, exact dates, 6 adults) ----------
NOW['decide'].insert(0, {'id': 'stay', 'q': 'Keep Chalet Éline, or switch to a chalet by the gondola?',
  'ctx': 'Re-checked live today for 27–31 Jan, 6 adults. Chalet Éline is about 500 m (6–8 min walk) from the Kédeuze gondola, where the ski school meets. Only one exact-date place is clearly closer and fits six with proper bedrooms. Everything else cheaper was a one-bedroom flat, in another village, or further from the lifts. Decide by Fri 18 Dec: if we switch, we book the new one first and cancel Éline before Airbnb charges on 20 Dec.',
  'opts': [{'id': 'eline', 'label': 'Keep Chalet Éline (village centre)', 'price': '≈ £1,401', 'sub': '≈ £233 each ($1,809.98) · restaurants and bars outside the door · ski rental downstairs · 4.86 from 14 reviews · free cancel until 28 Dec', 'rec': True, 'url': 'https://www.airbnb.co.uk/rooms/48263726', 'cta': 'Listing ↗'},
           {'id': 'slopes', 'label': 'Chalet by the slopes (50 m from the gondola)', 'price': '£1,528', 'sub': '≈ £255 each · 4 bedrooms (2 twins, 2 doubles), 2 bathrooms · village centre 500 m away · new listing, no reviews yet (Superhost, 105 reviews elsewhere) · free cancel until 13 Jan', 'url': 'https://www.airbnb.co.uk/rooms/1836835493173058332?check_in=2027-01-27&check_out=2027-01-31&adults=6&currency=GBP', 'cta': 'Listing ↗'}]})
NOW['h'] = 'Six weeks to go. Two payments, two decisions.'

# ---------- 14 Dec (rev 2): Joaquin's plan — chalet charge first, then lessons, minibus + rental in early January. No votes. ----------
A2A_URL = 'https://www.alps2alps.com/geneva-airport/geneva-to-les-carozz-grand-massif-transfer/'
SKISET_URL = 'https://www.skiset.co.uk/ski-resort/les-carroz/shops/alain-sport'
NOW.update({
  'h': 'Six weeks to go. Here’s the order we book in.',
  'lead': 'First the chalet: Airbnb charges on Sunday 20 December. Then the girls’ lessons, which Joaquin books this week. The minibus and ski rental can wait until early January; both cancel free and neither is scarce yet.',
  'pay': [NOW['pay'][0], {**NOW['pay'][2], 'to': 'Lessons · the four girls', 'by': 'Once booked this week', 'note': 'ESI, 3 mornings 10:00–12:00, one instructor for all four. Joaquin books and pays, then adds it to “Who paid what”; the split is automatic.'}],
  'decide': [],
})
NOW['pay'][0]['note'] = 'Airbnb charges Joaquin’s card in US dollars on 20 Dec; the exact pound figure is updated here that day. The booking is free to cancel until 28 Dec.'
NOW['board'] = [
  _b(_done, 'Flights for six', 'Paid · bags included'),
  _b(_soon, 'Chalet Éline', f'Airbnb charges ${CH_USD:,.2f} on Sun 20 Dec · shares to Joaquin by 23 Dec'),
  _b(_soon, 'Girls’ lessons · ESI', 'Decided: one instructor, 10:00–12:00, Thu–Sat · Joaquin books this week'),
  _b(_later, 'Minibus Geneva ⇄ Les Carroz', 'Book by Mon 4 Jan · Alps2Alps €393.30 return'),
  _b(_later, 'Ski rental · Skiset', 'Book by Fri 15 Jan · in our building'),
  _b(_soon, 'GHIC card', 'Free on the NHS site; takes up to 15 working days'),
  _b(_soon, 'Passports + insurance', 'Issued after 28 Jan 2017, valid to 1 May 2027'),
  _b(_later, 'easyJet check-in opens', 'Mon 28 Dec, 10:40'),
  _b(_later, 'Dinners + lift passes', 'Week of 18 January'),
]
for st in STEPS:
    if st['id'] == 'lessons':
        st.update({'title': 'Girls’ lessons · decided', 'who': 'Joaquin books', 'when': 'This week', 'lead': 'Decided: ESI Grand Massif, one private instructor for all four, 10:00–12:00 on Thu 28, Fri 29 and Sat 30 Jan, same instructor all three days. About €480 in total (€120 each). Full refund if cancelled 48 h before. Backup if ESI can’t confirm: ESF on Ski-Pro (€696, 09:00–11:00), bookable online now.'})
    if st['id'] == 'transfer':
        st.update({'when': 'Early January · by Mon 4 Jan', 'lead': 'Not urgent, but don’t leave it late: nothing shared or public runs from Geneva to Les Carroz on a Wednesday, so a private minivan is the only easy way up, and one big comparison site is already sold out for our dates. Price today €393.30 return (up €22 since October). Free cancellation until 24 h before, so booking early costs nothing but the deposit.',
                   'how': 'Private, Return, Geneva Airport → Les Carroz, 6 adults, 6 suitcases, no skis. Arrival: easyJet U2 5741, Wed 27 Jan 13:15. Return pickup: Sun 31 Jan 14:00 (flight U2 8490, 18:25).'})
    if st['id'] == 'rental':
        st.update({'when': 'Early January · by Fri 15 Jan', 'lead': 'No rush: late January is outside the school holidays and the online prices don’t move much. Booking a week or two ahead locks everyone’s sizes and the 25–30% online discount; cancelling is free until 24 h before. Collect on Wednesday afternoon downstairs.',
                   'how': 'One person books all six with height, weight, shoe size and level. Girls: Evolution pack + helmet (€86.80 each, 3 days). Boys: Excellence (€101.25) unless bringing their own skis.'})
for d in DATES:
    if d['date'] == 'This week': d.update({'what': 'Joaquin books the girls’ lessons (ESI) · GHIC if you need one'})
    if d['date'] == 'Tue 22 Dec': d.update({'date': 'Mon 4 Jan', 'what': 'Book the minibus (Alps2Alps, €393.30 return)', 'cal': 'dec2', 'hot': True})
DATES.insert(5, {'date': 'Fri 15 Jan', 'what': 'Book ski rental at Skiset (in our building)', 'cal': 'rental'})
CAL['dec2'] = {'title': 'Ski trip: book the minibus (Alps2Alps)', 'start': '20270104', 'end': '20270105', 'loc': '', 'details': 'Private return Geneva ⇄ Les Carroz, 6 adults, Sunday pickup 14:00. ' + A2A_URL + ' Trip page: ' + TRIP_URL}
CAL['rental'] = {'title': 'Ski trip: book ski rental (Skiset)', 'start': '20270115', 'end': '20270116', 'loc': '', 'details': 'Skiset Les Carroz by Rossignol, in the chalet building. ' + SKISET_URL + ' Trip page: ' + TRIP_URL}
CAL.pop('lessons', None)
_ORDER = ['This week', 'Sun 20 Dec', 'Wed 23 Dec', 'Sun 27 Dec', 'Mon 28 Dec', 'Mon 4 Jan', 'Fri 15 Jan', 'Week of 18 Jan', 'Wed 27 Jan', 'Sun 31 Jan']
DATES.sort(key=lambda d: _ORDER.index(d['date']) if d['date'] in _ORDER else 99)
for st in STEPS:
    if st['id'] in ('passports', 'insurance'): st['when'] = 'If not done yet'
    if st['id'] == 'ghic': st['when'] = 'If you don’t have one · apply now'

# ---------- 14 Dec (rev 3): decided for everyone · all payments to Joaquin · lessons 3 h ----------
LES3_EUR = 720                 # ESI estimate: 2-person 3 h ≈ €180 + €10 × 2 extra people × 3 h = €240 per morning × 3 (confirm by email)
for row in EST_GIRL:
    if row['k'].startswith('Lessons'):
        row.update({'k': 'Lessons, 3 mornings × 3 h', 'v': gbp(LES3_EUR / 4), 'how': 'ESI · paid by Joaquin, send him your share'})
for rows in (EST_GIRL, EST_BOY):
    for row in rows:
        if row['k'].startswith('Minibus'): row['how'] = 'Joaquin books in early January · send him your share'
        if row['k'].startswith('Skis') or row['k'].startswith('Performance'): row['how'] = 'Skiset, in our building · Joaquin books in January'
NOW.update({
  'h': 'Six weeks to go. Everything is decided; here’s what to pay and when.',
  'lead': 'Joaquin books everything and everyone pays Joaquin. First the chalet (Airbnb charges on 20 Dec), then the girls’ lessons (request sent to the ski school today), then the minibus and ski rental in early January.',
})
NOW['pay'] = [
  {'to': 'Everyone → Joaquin · chalet', 'amt': f"≈ £{CH_GBP / 6:,.2f}", 'sub': f"each · ${CH_USD:,.2f} total ≈ £{CH_GBP:,.2f} at today’s rate", 'by': 'By Wed 23 Dec',
   'note': 'Airbnb charges Joaquin’s card in US dollars on Sun 20 Dec; the exact pound figure is confirmed here that day.', 'links': [{'url': 'https://www.airbnb.co.uk/rooms/48263726', 'label': 'The chalet ↗'}]},
  {'to': 'The four girls → Joaquin · lessons', 'amt': f"≈ €{LES3_EUR / 4:,.0f}", 'sub': f"each (≈ £{LES3_EUR / 4 * 0.835:,.0f}) · 3 mornings × 3 h, one private instructor", 'by': 'Once ESI confirms',
   'note': 'ESI Grand Massif, 09:30–12:30 on Thu 28, Fri 29 and Sat 30 Jan, same instructor all three days. Request sent 14 Dec; the exact price comes back with their confirmation.', 'links': []},
  {'to': 'Everyone → Joaquin · minibus', 'amt': f"≈ €{393.30 / 6:,.0f}", 'sub': f"each (≈ £{393.30 / 6 * 0.835:,.0f}) · Geneva ⇄ Les Carroz, return", 'by': 'Early January',
   'note': 'Joaquin books Alps2Alps by Mon 4 Jan. Ski rental follows by mid-January (girls ≈ €87 each).', 'links': []},
]
NOW['board'] = [
  _b(_done, 'Flights for six', 'Booked and paid'),
  _b(_soon, 'Chalet Éline', f'Airbnb charges ${CH_USD:,.2f} on Sun 20 Dec · shares to Joaquin by 23 Dec'),
  _b(_soon, 'Girls’ lessons · ESI', 'Request sent 14 Dec · 3 × 3 h, 09:30–12:30 · Joaquin books on confirmation'),
  _b(_later, 'Minibus Geneva ⇄ Les Carroz', 'Joaquin books by Mon 4 Jan · Alps2Alps'),
  _b(_later, 'Ski rental · Skiset', 'Joaquin books by Fri 15 Jan · sizes needed from everyone'),
  _b(_soon, 'Passports + insurance + GHIC', 'Each of us, if not done yet'),
  _b(_later, 'easyJet check-in opens', 'Mon 28 Dec, 10:40'),
  _b(_later, 'Dinners + lift passes', 'Week of 18 January'),
]
for st in STEPS:
    if st['id'] == 'lessons':
        st.update({'title': 'Girls’ lessons', 'who': 'Joaquin books', 'when': 'Request sent 14 Dec', 'tag': 'to do',
          'lead': 'ESI Grand Massif: one private instructor for all four, 3 hours each morning (09:30–12:30) on Thu 28, Fri 29 and Sat 30 Jan, same instructor all three days, meeting at the Kédeuze gondola. About €720 in total (€180 each), confirmed by ESI by email. Full refund if cancelled 48 h before.',
          'opts': [st['opts'][0] | {'price': '≈ €720', 'unit': '≈ €180 each · 3 × 3 h'}], 'copy': None})
        st.pop('copy', None)
    if st['id'] == 'transfer':
        st.update({'who': 'Joaquin books', 'opts': [st['opts'][0]]})
    if st['id'] == 'rental':
        st.update({'who': 'Joaquin books all six', 'opts': [st['opts'][0]], 'how': 'Post your height, weight, shoe size and level in the group chat by 10 Jan. Girls: Evolution pack + helmet (€86.80 each, 3 days). Boys: Excellence (€101.25) unless bringing their own skis.'})
DAYS[1]['items'] = [['08:45', 'Breakfast, then 7-min walk to the Kédeuze gondola'], ['09:30', 'Girls: lesson 1 (3 h)'], ['09:00', 'Boys: up to Flaine and the Grandes Platières'], ['12:45', 'Lunch together on a mountain terrace'], ['14:30', 'Girls practise on the easy runs or rest'], ['19:30', 'Fondue night']]
DAYS[2]['items'][0] = ['09:30', 'Girls: lesson 2 (3 h)']
DAYS[3]['items'][0] = ['09:30', 'Girls: lesson 3 (3 h)']
for d in DATES:
    if d['date'] == 'This week': d['what'] = 'Lessons: request sent to ESI · Joaquin books on confirmation'
    if d['date'] == 'Wed 23 Dec': d['what'] = 'Chalet shares to Joaquin (≈ £233.48 each)'
    if d['date'] == 'Mon 4 Jan': d['what'] = 'Joaquin books the minibus (Alps2Alps)'
    if d['date'] == 'Fri 15 Jan': d['what'] = 'Joaquin books ski rental (Skiset) · sizes to him by 10 Jan'
CHECK[0]['when'] = 'If not done yet'
CHECK[0]['items'] = [i for i in CHECK[0]['items'] if 'Kannes' not in i['t']]
CHECK[1]['when'] = 'Before Christmas'
CHECK[1]['items'] = [i for i in CHECK[1]['items'] if not i['t'].startswith('Ski sizes')] + [{'t': 'Ski sizes to Joaquin by 10 Jan (height, weight, shoe size, level)'}]
NOW['pay'][1]['sub'] = f"each for all 3 mornings (≈ €60 a day, ≈ £{LES3_EUR / 4 * 0.835:,.0f} in total) · 3 h each morning, one private instructor"
# Pounds first everywhere in the update (FX 0.835)
NOW['lead'] = 'Joaquin is booking everything; shares go to him. First the chalet (Airbnb charges on 20 Dec), then the girls’ lessons (request sent to the ski school today), then the minibus and ski rental in early January.'
NOW['pay'][1].update({'amt': f"≈ £{LES3_EUR / 4 * 0.835:,.0f}", 'sub': f"each for all 3 mornings (≈ £{LES3_EUR / 4 * 0.835 / 3:,.0f} a day) · 3 h each morning, one private instructor"})
NOW['pay'][2].update({'amt': f"≈ £{393.30 / 6 * 0.835:,.0f}", 'sub': 'each · Geneva ⇄ Les Carroz, return', 'note': f'Joaquin books Alps2Alps by Mon 4 Jan. Ski rental follows by mid-January (girls ≈ £{86.80 * 0.835:,.0f} each incl. helmet).'})
for st in STEPS:
    if st['id'] == 'lessons':
        st['lead'] = st['lead'].replace('About €720 in total (€180 each)', f'About £{LES3_EUR * 0.835:,.0f} in total (≈ £{LES3_EUR / 4 * 0.835:,.0f} each, €720)')
        st['opts'][0].update({'price': f'≈ £{LES3_EUR * 0.835:,.0f}', 'unit': f'≈ £{LES3_EUR / 4 * 0.835:,.0f} each for all 3 mornings · €720'})
# ---------- 15 Dec: ESI fully booked → ESF Les Carroz via Ski-Pro, live price €783 for 4, 09:00–12:00 × 3 ----------
UPDATED = 'Tuesday 15 December'
ESF3_EUR = 783                 # LIVE 15 Dec 2026, Ski-Pro: 28–30 Jan, Morning 09:00–12:00, 4 people, English
ESF_URL = 'https://ski-pro.com/en/ski-lessons/france/haute-savoie/les-carroz-daraches/esf-les-carroz/private-ski-lesson-463?participants=4'
_l_each, _l_tot = ESF3_EUR / 4 * 0.835, ESF3_EUR * 0.835
NOW['label'] = 'Update · Tuesday 15 December'
NOW['lead'] = 'Joaquin is booking everything; shares go to him. First the chalet (Airbnb charges on 20 Dec), then the girls’ lessons (ESI was full, so we’ve switched to ESF), then the minibus and ski rental in early January.'
NOW['pay'][1].update({'by': 'Once booked this week', 'amt': f"≈ £{_l_each:,.0f}",
  'sub': f"each for all 3 mornings (≈ £{_l_each / 3:,.0f} a day) · 3 h each morning, one private instructor",
  'note': 'ESF Les Carroz, 09:00–12:00 on Thu 28, Fri 29 and Sat 30 Jan, in English, meeting at the private-lesson signs by the Kédeuze gondola. ESI was fully booked.',
  'links': [{'url': ESF_URL, 'label': 'ESF booking ↗'}]})
for b in NOW['board']:
    if b['item'].startswith('Girls'):
        b.update({'item': 'Girls’ lessons · ESF', 'note': f'ESI full · ESF 3 × 3 h, 09:00–12:00 · €{ESF3_EUR} (≈ £{_l_tot:,.0f}) · Joaquin books this week'})
for row in EST_GIRL:
    if row['k'].startswith('Lessons'):
        row.update({'v': gbp(ESF3_EUR / 4), 'how': 'ESF · paid by Joaquin, send him your share'})
for st in STEPS:
    if st['id'] == 'lessons':
        st.update({'when': 'Booking this week', 'lead': f'ESI Grand Massif was fully booked, so the lessons go to ESF Les Carroz, the main village school: one private instructor for all four, 3 hours each morning (09:00–12:00) on Thu 28, Fri 29 and Sat 30 Jan, in English, meeting at the private-lesson signs by the Kédeuze gondola. €{ESF3_EUR} in total, about £{_l_tot:,.0f} (≈ £{_l_each:,.0f} each). 90% back if cancelled more than 15 days ahead.',
          'opts': [{'name': 'ESF Les Carroz (via Ski-Pro)', 'price': f'≈ £{_l_tot:,.0f}', 'unit': f'≈ £{_l_each:,.0f} each for all 3 mornings · €{ESF3_EUR}', 'note': 'Live price for our dates, checked 15 Dec. Instant booking, English-speaking instructor.', 'url': ESF_URL}]})
for i, day in enumerate((1, 2, 3), start=1):
    DAYS[day]['items'] = [(['09:00', f'Girls: lesson {i} (3 h)'] if it[1].startswith('Girls: lesson') else it) for it in DAYS[day]['items']]
DAYS[1]['items'][0] = ['08:30', 'Breakfast, then 7-min walk to the Kédeuze gondola']
for d in DATES:
    if d['date'] == 'This week': d['what'] = 'Joaquin books the girls’ lessons (ESF, 09:00–12:00)'
for st in STEPS:
    if st['id'] == 'lessons': st.pop('copyLabel', None); st.pop('copy', None)
# ---------- 16 Dec: ESF lessons booked (request 16 Dec, awaiting ESF confirmation) · 2026/27 ski-bus timetable ----------
UPDATED = 'Wednesday 16 December'
NOW['label'] = 'Update · Wednesday 16 December'
NOW['h'] = 'Chalet and lessons are booked. Here’s each share.'
NOW['lead'] = 'Joaquin has booked the chalet and the girls’ lessons; shares go to him by Wed 23 Dec. The minibus and ski rental follow in early January.'
NOW['pay'][1].update({'by': 'By Wed 23 Dec', 'note': 'Booked 16 Dec with ESF Les Carroz (awaiting the school’s confirmation): 09:00–12:00 on Thu 28, Fri 29 and Sat 30 Jan, in English, meeting at the private-lesson signs by the Kédeuze gondola.', 'links': []})
for b in NOW['board']:
    if b['item'].startswith('Girls'):
        b.update({'st': _done[0], 'label': _done[1], 'note': f'Booked 16 Dec · 3 × 3 h, 09:00–12:00 · €{ESF3_EUR} (≈ £{_l_tot:,.0f}) · ESF confirmation to follow'})
for st in STEPS:
    if st['id'] == 'lessons':
        st.update({'title': 'Girls’ lessons · booked', 'when': 'Booked 16 Dec', 'tag': 'done',
                   'lead': st['lead'].replace('so the lessons go to ESF Les Carroz', 'so Joaquin booked ESF Les Carroz') + ' ESF confirms the instructor by email.'})
for d in DATES:
    if d['date'] == 'This week': d['what'] = 'Lessons booked (ESF) · chalet + lesson shares to Joaquin by 23 Dec'
    if d['date'] == 'Wed 23 Dec': d['what'] = f'Shares to Joaquin: chalet ≈ £{CH_GBP / 6:,.2f} each · girls also lessons ≈ £{_l_each:,.2f}'
# Bus: 2026/27 timetable (lescarroz.com, published Dec 2026). Tourist-office stop → Télécabine (Kédeuze) is 3 min.
AROUND_LEAD = 'The chalet is next to the tourist office, where every free ski bus stops. The bus to the gondola takes 3 minutes; walking in ski boots takes 10–15.'
AROUND_CARDS[0] = """<h4>Chalet → slopes</h4>
<div class="tw"><table><thead><tr><th>Route</th><th class="r">Time</th></tr></thead><tbody>
<tr><td>Walk to the ski-bus stop at the tourist office</td><td class="r num">2 min</td></tr>
<tr><td>Free bus, tourist office → Kédeuze gondola</td><td class="r num">3 min</td></tr>
<tr><td>Walk to the gondola in ski boots</td><td class="r num">10–15 min</td></tr>
</tbody></table></div>
<p class="small"><b>For the 09:00 lesson:</b> take the <b>08:33</b> bus (at the gondola 08:36). Backup: 08:45 (at the gondola 08:47, tight). <b>Day 1:</b> the 08:16 or 08:19 bus, to buy passes first.</p>
<p class="small"><b>Skip the carrying:</b> the gondola has ski lockers (consignes à skis); leave skis and boots there overnight and ride the bus in snow boots.</p>"""
AROUND_CARDS[1] = """<h4>Free ski bus, mornings (Thu 28 – Sat 30 Jan)</h4>
<p class="small">Tourist office → gondola, any line:</p>
<p class="num" style="font:500 1rem/1.9 var(--f-label)">08:03 · 08:16 · 08:19 · <b>08:33</b> · 08:45 · 08:58 · 09:10 · 09:19 · 09:35 · 09:43</p>
<p class="small">Back from the gondola to the tourist office: 12:23 · 12:28 · 12:50 · 12:53 · 12:54 · 13:08, then about every 20–30 min until 19:00. Skis allowed on board; scan the QR code at the stop for live times.</p>
<p class="small muted">Official 2026/27 timetable. Late January runs the quieter schedule, so buses come every 20–25 min per line, not every 5.</p>
<div class="links"><a class="btn soft" href="https://www.lescarroz.com/navettes-skibus/" target="_blank" rel="noopener">Ski-bus page ↗</a><a class="btn soft" href="https://www.lescarroz.com/content/uploads/2026/12/documentation-SKIBUS27-FR.pdf" target="_blank" rel="noopener">Timetable PDF ↗</a></div>"""
DAYS[1]['items'][0] = ['08:16', 'Free bus from the tourist office to the gondola (3 min); buy passes']
for day in (2, 3):
    if not any(it[1].startswith('Bus') for it in DAYS[day]['items']):
        DAYS[day]['items'].insert(0, ['08:33', 'Bus from the tourist office to the gondola'])
# Actual card charge for the lessons, 16 Dec: £655.55
LES_GBP = 655.55
NOW['pay'][1].update({'amt': f"£{LES_GBP / 4:,.2f}", 'sub': f"each for all 3 mornings · £{LES_GBP:,.2f} charged, split by 4 · 3 h each morning, one private instructor"})
for b in NOW['board']:
    if b['item'].startswith('Girls'): b['note'] = f'Booked 16 Dec · 3 × 3 h, 09:00–12:00 · £{LES_GBP:,.2f} paid · ESF confirmation to follow'
for row in EST_GIRL:
    if row['k'].startswith('Lessons'): row['v'] = round(LES_GBP / 4, 2)
for st in STEPS:
    if st['id'] == 'lessons':
        st['lead'] = st['lead'].replace(f'€{ESF3_EUR} in total, about £{_l_tot:,.0f} (≈ £{_l_each:,.0f} each)', f'£{LES_GBP:,.2f} charged (€{ESF3_EUR}), £{LES_GBP / 4:,.2f} each')
        st['opts'][0].update({'price': f'£{LES_GBP:,.2f}', 'unit': f'£{LES_GBP / 4:,.2f} each for all 3 mornings · paid'})
for d in DATES:
    if d['date'] == 'Wed 23 Dec': d['what'] = f'Shares to Joaquin: chalet ≈ £{CH_GBP / 6:,.2f} each · girls also lessons £{LES_GBP / 4:,.2f}'
# ---------- 16 Dec (later): minibus booked with Alps2Alps, €393.30 return → one combined transfer by 23 Dec ----------
BUS_EUR = 393.30
_bus_each = BUS_EUR * 0.835 / 6
NOW['h'] = 'Chalet, lessons and minibus are booked. One transfer covers it all.'
NOW['lead'] = 'Joaquin has booked the chalet, the girls’ lessons and the Geneva minibus. Please send your share to him by Wed 23 Dec; ski rental follows in January.'
NOW['pay'][2].update({'to': 'Everyone → Joaquin · minibus', 'amt': f"≈ £{_bus_each:,.2f}", 'sub': f"each · €{BUS_EUR:,.2f} return, Geneva ⇄ Les Carroz", 'by': 'By Wed 23 Dec',
  'note': 'Alps2Alps private minivan: pickup at Geneva Airport after the 13:15 landing on Wed 27 Jan; from the chalet at 14:00 on Sun 31 Jan. Ski rental follows by mid-January.', 'links': []})
for b in NOW['board']:
    if b['item'].startswith('Minibus'): b.update({'st': _done[0], 'label': _done[1], 'note': 'Booked 16 Dec · Alps2Alps · Wed after landing, Sun 14:00 from the chalet'})
for rows in (EST_GIRL, EST_BOY):
    for row in rows:
        if row['k'].startswith('Minibus'): row.update({'v': round(_bus_each, 2), 'how': 'Alps2Alps · booked, paid by Joaquin'})
for st in STEPS:
    if st['id'] == 'transfer': st.update({'title': 'Minibus · booked', 'when': 'Booked 16 Dec', 'tag': 'done'})
for d in DATES:
    if d['date'] == 'This week': d['what'] = 'Lessons and minibus booked · shares to Joaquin by 23 Dec'
    if d['date'] == 'Mon 4 Jan': d['what'] = 'Minibus already booked (Alps2Alps)'
    if d['date'] == 'Wed 23 Dec': d['what'] = 'One transfer to Joaquin: chalet + minibus each, girls also lessons'
DATES = [d for d in DATES if d['date'] != 'Mon 4 Jan']
for d in DATES:
    if d.get('cal') == 'dec2': d['cal'] = 'shares'
CAL.pop('dec2', None)
# Link the village guide from Getting around and the This-week lead
AROUND_CARDS[0] += '<div class="links" style="margin-top:.6rem"><a class="btn" href="village.html">Village guide: passes, rental, food, fun →</a></div>'
NOW['lead'] += ' New: the village guide (link in Getting around) covers the gondola, passes, rental, restaurants and things to do.'
