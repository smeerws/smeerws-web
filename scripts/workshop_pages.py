"""Workshop catalogue and confirmed dates; no example events or inferred prices."""
from datetime import date, datetime, timedelta, timezone
from html import escape as e
from urllib.parse import urlsplit
from event_pages import read, inquiry, dialog

MONTHS = ['Jänner', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']
DAYS = ['Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag', 'Sonntag']


def date_label(value):
    d = date.fromisoformat(value)
    return f'{DAYS[d.weekday()]}, {d.day}. {MONTHS[d.month - 1]} {d.year}'


def vienna_today(now=None):
    # CET/CEST without an optional tzdata dependency on Windows.
    now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    def transition(month):
        last = datetime(now.year, month, 31, 1, tzinfo=timezone.utc)
        return last - timedelta(days=(last.weekday() + 1) % 7)
    offset = 2 if transition(3) <= now < transition(10) else 1
    return (now + timedelta(hours=offset)).date()


def event_card(event):
    route = event['registration']['route']
    label = date_label(event['date'])
    subject = f'Anmeldung {event["title"]} – {label}, {event["start"]}–{event["end"]}, {event["venue"]}'
    if route == 'own':
        assert event['registration']['email'] == 'hello@smeerws.at'
        registration = inquiry('Per E-Mail anmelden', subject)
        note = 'Ihre Anmeldung wird per E-Mail angefragt. Sie erhalten eine persönliche Rückmeldung; die Website bestätigt keinen Platz.'
    else:
        labels = {'bildungswerk': 'Beim Bildungswerk anmelden', 'ph': 'Bei der PH anmelden', 'ferienhit': 'Beim Ferienhit anmelden', 'external': 'Beim Veranstalter anmelden'}
        target = event['registration']['url']
        ref = urlsplit(target)
        if route not in labels or ref.scheme != 'https' or not ref.netloc:
            raise ValueError('Externe Anmeldung braucht einen konkreten HTTPS-Terminlink und einen bekannten Anmeldeweg.')
        registration = f'<a class="text-link" href="{e(target, quote=True)}">{labels[route]} ↗</a>'
        note = 'Anmeldung und Buchungsabwicklung erfolgen beim genannten Veranstalter. Es gelten dessen Anmeldebedingungen.'
    price = ''
    if event.get('price_eur') is not None:
        amount = f'{event["price_eur"]:g}'.replace('.', ',')
        price = f'<p class="event-price">{amount} € pro Person</p><p>Inklusive {e(event["included"])}</p>'
    else:
        price = '<p>Teilnahmebedingungen und Preis finden Sie beim Veranstalter.</p>'
    return f'''<article class="workshop-event" id="{e(event['id'], quote=True)}"><div><p class="eyebrow">Festgelegter Termin / Einzelanmeldung</p><h3>{e(event['title'])}</h3>
    <p class="event-date"><time datetime="{event['date']}T{event['start']}">{label}</time><br>{event['start']}–{event['end']} Uhr</p><p>{e(event['venue'])}</p>
    <p class="material-note">Veranstalter{'in' if route == 'own' else ''}: {e(event['organizer'])}</p></div><div>{price}{registration}<p class="material-note">{note}</p></div></article>'''


def workshops(source, as_of=None):
    # Dates are evaluated when building; rebuild before publishing date changes.
    as_of = as_of or vienna_today()
    offers = read(source, 'workshops.json')
    events = read(source, 'workshop-events.json')
    assert len({w['slug'] for w in offers}) == len(offers)
    assert len({ev['id'] for ev in events}) == len(events)
    assert all(ev['workshop'] in {w['slug'] for w in offers} for ev in events)
    upcoming = sorted((ev for ev in events if ev['status'] == 'scheduled' and date.fromisoformat(ev['date']) >= as_of), key=lambda ev: (ev['date'], ev['start']))
    dates = ''.join(event_card(ev) for ev in upcoming) or '<p class="no-events">Derzeit sind keine offenen Termine festgelegt. Fragen Sie gerne nach Ihrem Wunschworkshop.</p>'
    cards = []
    for i, offer in enumerate(offers):
        title = offer['title'] + (' (Arbeitstitel)' if offer.get('working_title') else '')
        own_dates = [ev for ev in upcoming if ev['workshop'] == offer['slug']]
        destination = '#' + own_dates[0]['id'] if own_dates else '#termine'
        datelink = 'Geplanten Termin ansehen ↑' if own_dates else 'Alle aktuellen Termine ansehen ↑'
        cards.append(f'''<article class="workshop-offer" id="angebot-{offer['slug']}"><p class="eyebrow">0{i+1} / {'Für Kinder' if i >= 4 else 'VR-Einstieg' if i == 0 else 'Kunst & Technologie'}</p><h3>{e(title)}</h3><p>{e(offer['description'])}</p>
        <div class="offer-facts"><p><strong>{e(offer['duration'])}</strong></p><p class="material-note">{e(offer['audience'])}</p></div>
        {inquiry('Für Ihre Gruppe anfragen', 'Gruppenanfrage – ' + offer['title'])}<a class="text-link date-link" href="{destination}">{datelink}</a></article>''')
    return f'''<section class="page-intro"><p class="eyebrow">Workshops & Vorträge</p><h1>Ausprobieren.<br>Selbst gestalten.</h1><p>Kunst, digitale Werkzeuge und neue Ausdrucksmöglichkeiten. Angebote für Kinder, Jugendliche und Erwachsene.</p><div class="workshop-entry-links"><a class="text-link" href="#termine">Aktuelle Termine ansehen ↓</a><a class="text-link" href="#gruppenangebote">Workshop für Ihre Gruppe finden ↓</a></div></section>
    <section class="workshop-dates" id="termine"><h2>Aktuelle Termine</h2><p>Festgelegte Termine mit Ort, Preis und Anmeldeweg. Bei eigenen Terminen schreiben Sie mir; bei Bildungswerk, PH oder anderen Veranstaltern melden Sie sich dort an.</p>{dates}
    <aside class="date-request"><h3>Kein passender Termin dabei?</h3><p>Nennen Sie mir Ihren Wunschworkshop und passende Tage oder Zeiträume.</p>{inquiry('Termin anfragen', 'Interesse an offenen Workshopterminen')}</aside></section>
    <section class="group-offerings" id="gruppenangebote"><h2>Workshops für Ihre Gruppe</h2><p>Ohne festen Termin: Diese Angebote buchen Einrichtungen und geschlossene Gruppen nach Vereinbarung. Dauer und Gruppengröße beziehen sich auf das jeweilige Gruppenangebot; einzelne Termine können davon abweichen.</p><div class="workshop-offers">{''.join(cards)}</div></section>
    <section class="workshop-paths section-rule"><div><h2>Für Ihre Gruppe buchen</h2><p>Sie erhalten ein individuelles Angebot mit Gesamthonorar für die Veranstaltung. Nennen Sie Thema, Zielgruppe, Gruppengröße, Wunschort und Termin. Fahrt-, Material- und gegebenenfalls Lizenzkosten werden im Angebot ausgewiesen.</p>{inquiry('Gruppenangebot anfragen', 'Workshop für eine Gruppe')}</div>
    <div><h2>Selbst teilnehmen</h2><p>Wählen Sie einen festgelegten Termin mit Preis pro Person und folgen Sie dem dort angegebenen Anmeldeweg.</p><a class="text-link" href="#termine">Aktuelle Termine ansehen ↑</a>{inquiry('Wunschworkshop oder Termin anfragen', 'Interesse an offenen Workshopterminen')}</div></section>{dialog()}'''
