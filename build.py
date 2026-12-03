"""Build the self-contained GitHub Pages edition of Sandiegoza."""
from pathlib import Path
import base64
import json

ROOT = Path(__file__).parent
ENGINES = ROOT / 'vendor'

trip = {
    'title': 'Sandiegoza · A Christmas coast road trip', 'startDate': '2026-12-24',
    'colorScheme': 'Pacific midnight / sea glass / warm coral',
    'preTrip': {
        'weather': {'summary': 'Late December is mild but can be wet. Pack for cool mornings, breezy water time, and a possible shower.', 'hazard': 'Check the marine forecast before the whale cruise and road conditions before the I-8 drive.'},
        'packing': 'Layers, walking shoes, a rain shell, sunglasses, sunscreen, water, and motion-sickness supplies if needed.',
        'payment': 'Cards are broadly accepted. Keep a little cash for tips or small purchases.',
        'apps': ['Google Maps offline area', 'AZ511 and Caltrans QuickMap', 'NWS San Diego', 'San Diego Zoo app'],
        'ticketTip': 'Reserve holiday dining and the whale cruise first; buy Zoo and Midway tickets before travel.'},
    'flights': {'booked': [], 'candidates': []},
    'hotelAreas': [
        {'area': 'Mission Valley', 'reason': 'Convenient car base between the Zoo, coast, and Old Town; compare parking fees.', 'options': [
            {'tier': 'Value', 'name': 'Holiday Inn Express San Diego - Mission Valley', 'priceRange': 'Check live holiday rate', 'note': 'Central driving base.'},
            {'tier': 'Mid-range', 'name': 'Hilton San Diego Mission Valley', 'priceRange': 'Check live holiday rate', 'note': 'Full-service option.'},
            {'tier': 'Upscale', 'name': 'Town and Country San Diego', 'priceRange': 'Check live holiday rate', 'note': 'Resort-style grounds.'}]},
        {'area': 'Waterfront / Little Italy', 'reason': 'Best for walking to the harbor and dinner; parking can cost more.', 'options': [
            {'tier': 'Value', 'name': 'Hampton Inn San Diego Downtown', 'priceRange': 'Check live holiday rate', 'note': 'Walkable downtown base.'},
            {'tier': 'Mid-range', 'name': 'Residence Inn San Diego Downtown', 'priceRange': 'Check live holiday rate', 'note': 'Useful for a three-night stay.'},
            {'tier': 'Upscale', 'name': 'InterContinental San Diego', 'priceRange': 'Check live holiday rate', 'note': 'Bayfront setting.'}]}],
    'disclaimer': 'This is an organized planning reference, not a booking or live forecast. Weather, hotels, restaurants, attractions, prices, hours, events, and road conditions may change. Verify details with official venues, lodging, booking providers, and maps before deciding or traveling.',
    'dataSources': [],
    'tips': [
        'Arizona is one hour ahead of California in December. The outbound drive gains an hour; the return loses it.',
        'Treat the drive times as moving-time estimates. Add fuel, food, holiday traffic, and border-checkpoint buffers.',
        'View sea lions from open public paths. Point La Jolla and parts of Boomer Beach are closed to public access year-round.',
        'If the whale cruise is cancelled for weather, swap in more Midway time and a sheltered waterfront meal.',
        'Use the Midway daytime visit and the separate Jingle Jets evening event only if the family has energy for both.'
    ],
    'reminders': [
        {'item': 'Book 3-night hotel and check parking', 'leadDays': 21},
        {'item': 'Reserve Christmas Eve or Christmas Day meal', 'leadDays': 14},
        {'item': 'Reserve Dec 26 whale cruise', 'leadDays': 10},
        {'item': 'Buy Zoo and Midway admission', 'leadDays': 7},
        {'item': 'Check marine forecast and I-8 conditions', 'leadDays': 2}],
    'days': [
        {'date': '2026-12-24', 'weekday': 'Thursday', 'theme': 'Desert to ocean', 'deck': 'Leave early, arrive slowly, and let the coast do the work.', 'photo': 'coast', 'tips': ['The arrival block includes lunch and a flexible check-in window. Sunset Cliffs is optional if the drive runs long.'], 'alternatives': [{'label': 'La Jolla Shores', 'summary': 'A flatter beach walk when the cove feels crowded.'}], 'slots': [
            {'period': 'morning', 'name': 'Phoenix departure', 'time': '7:00 AM AZ', 'detail': 'Take I-8 west; plan two rest and fuel breaks.', 'lat': 33.4484, 'lng': -112.0740, 'transport': {'mode': 'Drive', 'duration': 'about 6 hours moving time', 'fare': 'Fuel varies'}},
            {'period': 'noon', 'name': 'La Jolla Cove', 'time': '1:00–2:30 PM CA', 'detail': 'Lunch and an easy overlook walk. Watch sea lions from marked public paths.', 'lat': 32.8504, 'lng': -117.2720, 'photo': 'coast', 'review': 'A compact, dramatic introduction to the Pacific.', 'openingHours': 'Outdoor public areas; access can change', 'ticketPrice': 'Free', 'transport': {'mode': 'Drive from Phoenix', 'duration': 'allow 6–7+ hours with stops', 'fare': 'Parking varies'}},
            {'period': 'evening', 'name': 'Sunset Cliffs Natural Park', 'time': '4:00 PM · optional', 'detail': 'A short sunset stop if the drive and weather cooperate. Keep well back from cliff edges.', 'lat': 32.7228, 'lng': -117.2551, 'photo': 'coast', 'review': 'Wide ocean views with little itinerary pressure.', 'ticketPrice': 'Free', 'transport': {'mode': 'Drive', 'duration': 'about 25–35 min from La Jolla', 'fare': 'Parking varies'}}],
         'dining': [{'meal': 'Christmas Eve dinner', 'place': 'Hotel del Coronado', 'hours': 'Special event; verify reservation time', 'dishes': [{'name': 'Crown & Coronet holiday buffet', 'price': 'Check current reservation price'}], 'note': 'Optional destination dinner; requires a reservation and a cross-town drive.'}]},
        {'date': '2026-12-25', 'weekday': 'Friday', 'theme': 'A Pacific Christmas', 'deck': 'An unhurried morning, then the Zoo and its after-dark lights.', 'photo': 'balboa', 'tips': ['Confirm the exact Zoo entry hours for Dec 25 on the official calendar; Jungle Bells is listed through 8 PM.'], 'alternatives': [{'label': 'Coronado Beach', 'summary': 'Move the beach stroll to morning if you want more daylight at the Zoo.'}], 'slots': [
            {'period': 'morning', 'name': 'Coronado Beach', 'time': '9:00–10:30 AM', 'detail': 'Easy sand walk and Hotel del Coronado exterior. Holiday ice skating is optional.', 'lat': 32.6802, 'lng': -117.1786, 'photo': 'coronado', 'review': 'Broad beach and the city’s classic holiday setting.', 'ticketPrice': 'Beach free; skating extra', 'transport': {'mode': 'Drive', 'duration': 'about 20–30 min from downtown', 'fare': 'Parking varies'}, 'seasonal': 'The Del holiday programming runs Nov 20–Jan 3.'},
            {'period': 'noon', 'name': 'San Diego Zoo', 'time': 'Noon–7:30 PM · confirm entry', 'detail': 'Start with animals and the guided bus, then stay for Jungle Bells lights. Build in an early meal break.', 'lat': 32.7353, 'lng': -117.1490, 'photo': 'balboa', 'review': 'The anchor experience for Christmas Day.', 'openingHours': 'Holiday schedule; Jungle Bells through 8 PM', 'ticketPrice': 'See official ticket calendar', 'needsBooking': True, 'leadDays': 7, 'transport': {'mode': 'Drive', 'duration': 'about 20 min from Coronado', 'fare': 'Parking may apply'}, 'seasonal': 'Jungle Bells Dec 19–Jan 3, excluding Dec 24.'}],
         'dining': [{'meal': 'Holiday meal', 'place': 'Hotel del Coronado', 'hours': 'Christmas Day brunch by reservation', 'dishes': [{'name': 'Holiday buffet', 'price': 'Check current reservation price'}], 'note': 'Use brunch only if it fits the Zoo arrival; otherwise eat near the Zoo.'}]},
        {'date': '2026-12-26', 'weekday': 'Saturday', 'theme': 'Whales & waterfront', 'deck': 'A morning at sea and an afternoon aboard a museum ship.', 'photo': 'midway', 'tips': ['Cruise operators can move or cancel departures for sea conditions. Keep the afternoon flexible.'], 'alternatives': [{'label': 'Jingle Jets at USS Midway', 'summary': 'Separate ticketed evening event, 5:30–9 PM, if you want another holiday night.'}], 'slots': [
            {'period': 'morning', 'name': 'Flagship Cruises whale watching', 'time': 'Morning departure · verify', 'detail': 'Allow 3–3½ hours on the water. Gray whales migrate through this season; sightings are never guaranteed.', 'lat': 32.7160, 'lng': -117.1752, 'photo': 'midway', 'review': 'A seasonal chance to see the coast from the water.', 'openingHours': 'Departure times vary by date', 'ticketPrice': 'See operator calendar', 'needsBooking': True, 'leadDays': 10, 'transport': {'mode': 'Walk or drive', 'duration': 'Allow 30 min before boarding', 'fare': 'Parking varies'}, 'seasonal': '2026–27 season begins Dec 12.'},
            {'period': 'noon', 'name': 'USS Midway Museum', 'time': '2:00–4:30 PM', 'detail': 'Explore the flight deck and hangar. Last daytime admission is 4 PM.', 'lat': 32.7137, 'lng': -117.1750, 'photo': 'midway', 'review': 'A memorable, hands-on harbor stop.', 'openingHours': '10 AM–5 PM; last admission 4 PM', 'closedDays': 'Christmas Day', 'ticketPrice': 'See official ticket page', 'needsBooking': True, 'leadDays': 7, 'transport': {'mode': 'Walk', 'duration': 'about 10–20 min from nearby cruise docks', 'fare': 'Free'}},
            {'period': 'evening', 'name': 'Seaport Village', 'time': '4:30 PM onward', 'detail': 'Harbor stroll and dinner in Little Italy or downtown.', 'lat': 32.7092, 'lng': -117.1714, 'photo': 'midway', 'review': 'A gentle landing after a full day.', 'ticketPrice': 'Free to browse', 'transport': {'mode': 'Walk', 'duration': 'about 15 min from Midway', 'fare': 'Free'}}],
         'dining': [{'meal': 'Dinner', 'place': 'Little Italy San Diego', 'hours': 'Restaurant hours vary; reserve for holiday weekend', 'dishes': [{'name': 'Choose a restaurant on India Street', 'price': 'Check menu'}], 'note': 'Walkable dining area near the waterfront.'}]},
        {'date': '2026-12-27', 'weekday': 'Sunday', 'theme': 'One last lookout', 'deck': 'A high coastal view before the drive back to Phoenix.', 'photo': 'cabrillo', 'tips': ['A 12:30 PM California departure reaches Phoenix in the evening Arizona time after stops.'], 'alternatives': [{'label': 'Old Town San Diego', 'summary': 'Make this a brief lunch stop or skip it if the return drive starts late.'}], 'slots': [
            {'period': 'morning', 'name': 'Cabrillo National Monument', 'time': '9:00–10:30 AM', 'detail': 'Lighthouse area and panoramic bay views; skip tidepools because the useful low tide is after departure.', 'lat': 32.6739, 'lng': -117.2425, 'photo': 'cabrillo', 'review': 'A fitting final view of the city and sea.', 'openingHours': '9 AM–5 PM', 'closedDays': 'Christmas Day', 'ticketPrice': 'See NPS entrance fee', 'transport': {'mode': 'Drive', 'duration': 'about 25 min from downtown', 'fare': 'Vehicle entrance fee'}},
            {'period': 'noon', 'name': 'Old Town San Diego', 'time': '11:00 AM–12:15 PM', 'detail': 'Early lunch and a short walk around the historic plaza.', 'lat': 32.7542, 'lng': -117.1961, 'review': 'An easy meal stop on the way to I-8.', 'ticketPrice': 'Free to stroll', 'transport': {'mode': 'Drive', 'duration': 'about 20 min from Cabrillo', 'fare': 'Parking varies'}},
            {'period': 'evening', 'name': 'Phoenix arrival', 'time': '8:00–9:00 PM AZ · estimate', 'detail': 'Drive I-8 east with fuel and rest stops; Arizona clocks are one hour ahead.', 'lat': 33.4484, 'lng': -112.0740, 'transport': {'mode': 'Drive', 'duration': 'about 6 hours moving time plus stops', 'fare': 'Fuel varies'}}],
         'dining': [{'meal': 'Early lunch', 'place': 'Old Town San Diego State Historic Park', 'hours': 'Individual restaurants vary', 'dishes': [{'name': 'Choose a sit-down lunch nearby', 'price': 'Check menu'}], 'note': 'Keep lunch under an hour if arriving home early matters.'}]}
    ]
}

def data_image(name):
    return 'data:image/webp;base64,' + base64.b64encode((ROOT / 'photo-source' / f'{name}.webp').read_bytes()).decode()

template = (ROOT / 'site-template.html').read_text(encoding='utf-8')
template = template.replace('/*__ENGINES__*/', '\n'.join((ENGINES / f).read_text(encoding='utf-8') for f in ('map.js', 'reminders.js', 'tabs.js')))
template = template.replace('/*__TRIP__*/', json.dumps(trip, ensure_ascii=False).replace('</', '<\\/'))
for name in ('coast', 'coronado', 'balboa', 'midway', 'cabrillo'):
    template = template.replace(f'__PHOTO_{name.upper()}__', data_image(name))
(ROOT / 'index.html').write_text(template, encoding='utf-8')
(ROOT / 'Sandiegoza.html').write_text(template, encoding='utf-8')
print('Built index.html:', (ROOT / 'index.html').stat().st_size, 'bytes')
