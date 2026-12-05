#!/bin/bash
# Vorlage: holt den Branch "live" und kopiert dist/ ins Webverzeichnis.
# Ordnernamen an den Server anpassen. Einmalig vorher:
#   git clone --branch live --single-branch https://github.com/smeerws/smeerws-web.git /var/www-smeerws.at-GitHub
# Achtung: --delete entfernt im Webverzeichnis alles, was nicht in dist/ ist.
# Vor dem ersten Lauf die alte Seite sichern und mit "ls -la" prüfen,
# ob dort etwas liegt, das bleiben muss (dann --exclude ergänzen).
set -e

REPO=/var/www-smeerws.at-GitHub
WEBROOT=/var/www-smeerws.at

echo "Update Repo..."
cd "$REPO"
git pull --ff-only

echo "Deploy to webroot..."
rsync -av --delete \
  --exclude ".well-known" \
  "$REPO/dist/" "$WEBROOT/"

echo "Done."
