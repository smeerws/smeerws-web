"""Check booking routes, scheduled dates and unpublished draft prices."""
from copy import deepcopy
from datetime import date, datetime, timezone
from build_site import SOURCE, OUTPUT, build
from workshop_pages import workshops, event_card, vienna_today
from event_pages import read


def check():
    build()
    html = workshops(SOURCE, as_of=date(2026, 12, 1))
    assert html.count('class="workshop-offer"') == 6
    assert html.count('class="workshop-event"') == 1
    assert 'Montag, 4. Jänner 2027' in html
    assert '14:00–17:00 Uhr' in html
    assert '25 € pro Person' in html and 'Inklusive Materialien' in html
    assert 'Atelier Lodenfrei, Bad Ischl' in html
    assert 'Spacemania (Arbeitstitel)' in html
    assert 'Action Painting' not in html and 'HoloFan' not in html
    assert not any(price in html for price in ['39 €', '89 €', '550 €', '3 € pro Person'])
    assert html.count('id="work-inquiry"') == 1
    assert 'Gruppenanfrage – Willkommen in der virtuellen Welt!' in html
    assert 'Gruppenanfrage – Cardboardmania' in html
    assert 'kein Platz' not in html  # no unconfirmed availability assertions
    assert 'bestätigt keinen Platz' in html
    assert html.index('id="termine"') < html.index('Kein passender Termin dabei?') < html.index('id="gruppenangebote"')
    assert 'class="workshop-event"' not in workshops(SOURCE, as_of=date(2027, 1, 5))
    assert 'Derzeit sind keine offenen Termine festgelegt.' in workshops(SOURCE, as_of=date(2027, 1, 5))
    event = read(SOURCE, 'workshop-events.json')[0]
    for route, label in [('bildungswerk', 'Beim Bildungswerk anmelden'), ('ph', 'Bei der PH anmelden'), ('ferienhit', 'Beim Ferienhit anmelden'), ('external', 'Beim Veranstalter anmelden')]:
        fixture = deepcopy(event)
        fixture['registration'] = {'route': route, 'url': 'https://example.org/termin'}
        card = event_card(fixture)
        assert label in card and 'href="https://example.org/termin"' in card
        assert 'inquiry-link' not in card and 'Buchungsabwicklung' in card
    fixture['registration']['url'] = 'javascript:alert(1)'
    try:
        event_card(fixture)
    except ValueError:
        pass
    else:
        raise AssertionError('Unsafe registration URL accepted')
    assert vienna_today(datetime(2026, 12, 1, 23, 30, tzinfo=timezone.utc)) == date(2026, 12, 2)
    assert vienna_today(datetime(2026, 7, 1, 22, 30, tzinfo=timezone.utc)) == date(2026, 7, 2)
    generated = (OUTPUT / 'workshops.html').read_text(encoding='utf-8')
    assert 'Diese Folgeseite' not in generated
    print('PASS: six offers, confirmed price/date, direct group inquiries, own/external registration, expired-date exclusion and Vienna date handling.')


if __name__ == '__main__':
    check()
