#!/bin/bash
# ranger.sh dossier_construit dossier_du_site numéro : met le jeu construit dans le dossier du site (sans l'envoyer)
set -e
B=$1; S=$2; N=$3; V=$(date +%s)
[ "$(stat -c %s "$B/index.html")" -gt 1000000 ] || { echo "Le jeu construit est trop petit : rien n'est publié." >&2; exit 1; }
grep -qF "$N, " "$B/index.html" || { echo "Le numéro $N n'est pas dans le jeu construit." >&2; exit 1; }
cp "$B/index.html" "$S/Minuit Moins Une 3D.html"
cat > "$S/index.html" <<H
<!DOCTYPE html><html lang="fr"><meta charset="utf-8"><title>Les Rouages de l’Apocalypse</title><script>location.replace('Minuit%20Moins%20Une%203D.html'+(location.search?location.search+'&':'?')+'v=$V'+location.hash)</script><noscript><meta http-equiv="refresh" content="0;url=Minuit%20Moins%20Une%203D.html?v=$V"></noscript><body style="background:#160a2a"></body></html>
H
rm -rf "$S/modeles" "$S/images"; mkdir "$S/modeles" "$S/images"
cp "$B"/modeles/*.m3d "$S/modeles/"; cp "$B"/images/*.webp "$B"/images/*.bin "$S/images/"
echo "$N" > "$S/version.txt"
