#!/bin/bash
# uso: registrar.sh PLANO GENERATION_ID CREDITOS URL  (salva plano-PLANO-vertical.jpg)
set -e
D=$(dirname "$0")
[ -f "$D/geracoes.tsv" ] || printf "plano\tgeneration_id\tcreditos\turl\n" > "$D/geracoes.tsv"
printf "%s\t%s\t%s\t%s\n" "$1" "$2" "$3" "$4" >> "$D/geracoes.tsv"
tmp="$D/tmp-$1"; curl -sfL -o "$tmp" "$4"
python3 -c "from PIL import Image;import sys;Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],quality=90)" "$tmp" "$D/plano-$1-vertical.jpg"
rm -f "$tmp"; echo "ok plano-$1-vertical"
