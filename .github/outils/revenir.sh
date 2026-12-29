#!/bin/bash
# revenir.sh dossier_du_site : remet le jeu publié juste avant celui qui est en ligne (sans l'envoyer). On peut le refaire pour reculer encore.
set -e
cd "$1"; F="Minuit Moins Une 3D.html"; ICI=$(git rev-parse "HEAD:$F"); VU=0; A=""
while read -r h; do
  B=$(git rev-parse "$h:$F" 2>/dev/null) || continue
  if [ "$B" = "$ICI" ]; then VU=1; continue; fi
  if [ $VU = 1 ] && ! git log -1 --format=%s "$h" | grep -q '^Retour en arrière'; then A=$h; break; fi
done < <(git log --format='%H %s' -- "$F" | grep -v ' Retour en arrière' | cut -d' ' -f1)
[ -n "$A" ] || { echo "Aucune version plus ancienne trouvée." >&2; exit 1; }
rm -rf images modeles; git checkout -q "$A" -- "$F" images modeles
sed -i "s/v=[0-9][0-9]*/v=$(date +%s)/g" index.html
git log -1 --format=%s "$A"
