#!/bin/bash
# uso: registrar.sh PLANO GENERATION_ID MODELO CREDITOS URL
set -e
D=$(dirname "$0")
printf "%s\t%s\t%s\t%s\t%s\n" "$1" "$2" "$3" "$4" "$5" >> "$D/geracoes.tsv"
ext="${5##*.}"; tmp="$D/tmp-$1.$ext"
curl -sfL -o "$tmp" "$5"
python3 -c "from PIL import Image;import sys;Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],quality=90)" "$tmp" "$D/plano-$1.jpg"
rm -f "$tmp"; echo "ok plano-$1"
