#!/bin/bash
# version.sh dossier_du_site : donne le numéro suivant (20.1 → 20.2, 20.9 → 21.0)
set -e
v=$(cat "$1/version.txt"); [[ "$v" =~ ^[0-9]+\.[0-9]$ ]] || { echo "version.txt illisible" >&2; exit 1; }
a=${v%.*}; b=${v#*.}; if [ "$b" = 9 ]; then echo "$((a+1)).0"; else echo "$a.$((b+1))"; fi
