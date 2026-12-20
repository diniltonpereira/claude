#!/bin/bash
# uso: registrar.sh ARQUIVO AUDIO_GENERATION_ID CREDITOS URL
set -e
D=$(dirname "$0")
[ -f "$D/geracoes.tsv" ] || printf "arquivo\taudio_generation_id\tcreditos\turl\n" > "$D/geracoes.tsv"
printf "%s\t%s\t%s\t%s\n" "$1" "$2" "$3" "$4" >> "$D/geracoes.tsv"
curl -sfL -o "$D/audio/$1" "$4"
printf "ok %s %.1fs\n" "$1" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/audio/$1")"
