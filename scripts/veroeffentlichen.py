"""Baut die Website sauber neu, prüft sie und legt dist/ in den Branch "live".

Aufruf vom Repository-Verzeichnis aus:

    python scripts/veroeffentlichen.py              # bauen, prüfen, committen, Push nach Rückfrage
    python scripts/veroeffentlichen.py --ohne-push  # alles außer Push
    python scripts/veroeffentlichen.py --push       # ohne Rückfrage pushen

Der Branch "live" enthält nur den Ordner dist/. Er wird über einen eigenen
Arbeitsordner .live/ befüllt; im Hauptordner wird nie der Branch gewechselt.
Der Server holt "live" und kopiert dist/ ins Webverzeichnis
(Vorlage: website/server/deploy.sh).
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / 'dist'
LIVE = ROOT / '.live'
BRANCH = 'live'
SOURCE_BRANCH = 'master'
CHECKS = [
    [sys.executable, 'scripts/check_site.py'],
    ['node', '--check', 'website/assets/site.js'],
    ['node', 'scripts/check_navigation.cjs'],
    ['node', '--check', 'website/assets/gallery.js'],
    ['node', '--check', 'website/assets/inquiry.js'],
    ['node', 'scripts/check_art.cjs'],
    [sys.executable, 'scripts/check_events.py'],
    [sys.executable, 'scripts/check_workshops.py'],
    [sys.executable, 'scripts/check_info.py'],
    [sys.executable, 'scripts/check_redirects.py'],
]


class Abbruch(Exception):
    pass


def run(cmd, cwd=ROOT, check=True):
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if check and result.returncode != 0:
        raise Abbruch(f'Fehlgeschlagen: {" ".join(map(str, cmd))}\n{result.stdout}{result.stderr}'.rstrip())
    return result


def git(*args, cwd=ROOT, check=True):
    return run(['git', *args], cwd=cwd, check=check)


def pruefe_quelle():
    branch = git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip()
    if branch != SOURCE_BRANCH:
        raise Abbruch(f'Bitte auf "{SOURCE_BRANCH}" veröffentlichen, nicht auf "{branch}".')
    offen = git('status', '--porcelain').stdout.strip()
    if offen:
        raise Abbruch('Es gibt Änderungen ohne Commit. Erst committen, dann veröffentlichen:\n' + offen)
    return git('rev-parse', '--short', 'HEAD').stdout.strip()


def baue_und_pruefe():
    # dist/ ist rein generiert: sauber neu bauen, damit entfernte Seiten nicht liegen bleiben.
    if OUTPUT.exists():
        assert OUTPUT.resolve() == (ROOT / 'dist').resolve()
        shutil.rmtree(OUTPUT)
    print('Baue Website …')
    print('  ' + run([sys.executable, 'scripts/build_site.py']).stdout.strip())
    print('Prüfe …')
    for cmd in CHECKS:
        out = run(cmd).stdout.strip()
        print('  ok  ' + ' '.join(cmd[1:]) + (f'  ({out.splitlines()[-1][:70]})' if out else ''))


def bereite_live_vor():
    """Sorgt dafür, dass .live/ ein Arbeitsordner auf dem Branch live ist."""
    if (LIVE / '.git').exists():
        return
    if LIVE.exists():
        raise Abbruch(f'{LIVE} existiert, ist aber kein Git-Arbeitsordner. Bitte prüfen und entfernen.')
    git('worktree', 'prune')
    if git('rev-parse', '--verify', '--quiet', f'refs/heads/{BRANCH}', check=False).returncode == 0:
        git('worktree', 'add', str(LIVE), BRANCH)
        return
    git('fetch', 'origin', check=False)
    if git('rev-parse', '--verify', '--quiet', f'refs/remotes/origin/{BRANCH}', check=False).returncode == 0:
        git('worktree', 'add', '-b', BRANCH, str(LIVE), f'origin/{BRANCH}')
        return
    print(f'Lege Branch "{BRANCH}" neu an (eigene Geschichte, nur dist/).')
    git('worktree', 'add', '--orphan', '-b', BRANCH, str(LIVE))


def uebertrage(quelle):
    ziel = LIVE / 'dist'
    if ziel.exists():
        shutil.rmtree(ziel)
    shutil.copytree(OUTPUT, ziel)
    git('add', '--all', cwd=LIVE)
    if git('diff', '--cached', '--quiet', cwd=LIVE, check=False).returncode == 0:
        print('Keine Änderungen gegenüber dem letzten Live-Stand.')
        return False
    stat = git('diff', '--cached', '--shortstat', cwd=LIVE).stdout.strip()
    git('commit', '-m', f'Live aus {quelle}', cwd=LIVE)
    print(f'Commit in "{BRANCH}": Live aus {quelle} ({stat})')
    return True


def ungepusht():
    if git('rev-parse', '--verify', '--quiet', f'refs/remotes/origin/{BRANCH}', check=False).returncode != 0:
        return True
    return bool(git('rev-list', f'origin/{BRANCH}..{BRANCH}').stdout.strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    gruppe = parser.add_mutually_exclusive_group()
    gruppe.add_argument('--ohne-push', action='store_true', help='Nicht auf GitHub pushen.')
    gruppe.add_argument('--push', action='store_true', help='Ohne Rückfrage pushen.')
    args = parser.parse_args()
    try:
        quelle = pruefe_quelle()
        baue_und_pruefe()
        bereite_live_vor()
        uebertrage(quelle)
        if not ungepusht():
            print('GitHub ist bereits auf diesem Stand.')
            return 0
        if args.ohne_push:
            print(f'Nicht gepusht. Später: python scripts/veroeffentlichen.py --push')
            return 0
        if not args.push and input(f'Branch "{BRANCH}" jetzt auf GitHub pushen? [j/N] ').strip().lower() not in ('j', 'ja'):
            print('Nicht gepusht.')
            return 0
        git('push', '-u', 'origin', BRANCH)
        print(f'Gepusht. Auf dem Server jetzt das Deploy-Skript ausführen.')
        return 0
    except Abbruch as fehler:
        print(f'\nABBRUCH: {fehler}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
