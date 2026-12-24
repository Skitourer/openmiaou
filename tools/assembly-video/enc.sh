i=$1 o=$2 br=$3
ffmpeg -y -loglevel error -framerate 15 -i $i/%05d.jpg -vf scale=720:900 -c:v libx264 -preset medium -pix_fmt yuv420p -b:v $br -pass 1 -passlogfile p_$o -an -f null /dev/null
ffmpeg -y -loglevel error -framerate 15 -i $i/%05d.jpg -vf scale=720:900 -c:v libx264 -preset medium -pix_fmt yuv420p -b:v $br -pass 2 -passlogfile p_$o -movflags +faststart -an $o.mp4
echo OK > $o.ok
