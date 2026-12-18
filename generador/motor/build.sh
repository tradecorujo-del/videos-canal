#!/bin/bash
# uso: build.sh carpeta nombre seed
set -e
M="$(cd "$(dirname "$0")" && pwd)"
cd "$1"
if [ "$VOZ" = nacho ]; then python3 -W ignore $M/voz_nacho.py; else python3 -W ignore $M/voz.py; fi
python3 $M/render.py
python3 $M/mezcla.py "$3"
cd out
python3 -c "import json;import sys;sys.path.insert(0,'..');from guion import LINEAS;print('\n'.join(\"file '%s.mp4'\"%k for k,_ in LINEAS))" > list.txt
ffmpeg -v error -y -f concat -i list.txt -c copy v.mp4
ffmpeg -v error -y -i v.mp4 -i ../mezcla.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest "$2.mp4"
# portada: fotograma 0,4 s del gancho (para revisar y, si el canal lo permite, subir como miniatura)
ffmpeg -v error -y -ss 0.4 -i "$2.mp4" -frames:v 1 -q:v 3 portada.jpg
ffprobe -v error -show_entries format=duration,size -of compact "$2.mp4"
