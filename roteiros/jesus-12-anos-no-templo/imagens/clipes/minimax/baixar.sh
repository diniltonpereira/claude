#!/bin/bash
# uso: baixar.sh plano generation_id creditos url
cd "$(dirname "$0")"
curl -sfL -o "clipe-$1.mp4" "$4" && printf "%s\t%s\t%s\t%s\n" "$1" "$2" "$3" "$4" >> geracoes.tsv && sed -i "/^$1\t/d" pendentes.tsv && ffprobe -v error -show_entries format=duration -show_entries stream=width,height -of csv=p=0 "clipe-$1.mp4" | tr '\n' ' '; echo " ok $1"
