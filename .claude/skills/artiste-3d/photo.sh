#!/usr/bin/env bash
# Photographie un objet en A et B, puis range la planche.
# Usage : photo.sh <lot> <objet> "<Titre>" <planche.jpg>
set -euo pipefail
[ $# -eq 4 ] || { echo 'Usage : photo.sh <lot> <objet> "<Titre>" <planche.jpg>'; exit 2; }
P="$(cd "$(dirname "$0")/../../.." && pwd -W)"
BLENDER="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.3/blender.exe}"
T="$(cygpath -m "$(mktemp -d)")"; trap 'rm -rf "${T:?}"' EXIT
cp -r "$P/Blender/propositions/." "$T/"
"$BLENDER" -b --factory-startup -P "$T/$1/photos.py" -- "$P/Blender" "$T/$1" "$2" </dev/null >"$T/journal.txt" 2>&1 || true
grep -E "^LETTRES|^OBJET|^PRET|Error|Traceback|line " "$T/journal.txt" || true
grep -q "^PRET $2" "$T/journal.txt" || { echo "ÉCHEC : pas de photo pour $2"; tail -15 "$T/journal.txt"; exit 1; }
python "$T/feuille.py" "$T/$1" "$2" "$3"
mkdir -p "$(dirname "$4")"
python -c "import sys; from PIL import Image; Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2], quality=90)" "$T/$1/planche-$2.png" "$4"
echo "PLANCHE $4"
