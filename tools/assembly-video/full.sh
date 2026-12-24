#!/bin/bash
# full.sh dir
cd build/film; node run.mjs $1 build/film/fr_$1 > build/film/$1.log 2>&1
ffmpeg -y -loglevel error -framerate 24 -i build/film/fr_$1/%05d.jpg -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -movflags +faststart build/film/$1.mp4 && echo FINI >> build/film/$1.log
