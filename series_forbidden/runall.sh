#!/bin/bash
cd /home/claude/forb
for F in yt tt; do
  FMT=$F python3 render3.py 0 1038 > r${F}A.log 2>&1 &
  FMT=$F python3 render3.py 1038 2076 > r${F}B.log 2>&1 &
  wait
  NM=YouTube; [ $F = tt ] && NM=TikTok
  ffmpeg -v error -y -framerate 30 -i frames_$F/%05d.jpg -i mix_final.wav -c:v libx264 -preset medium -crf 19 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart final/Forbidden_Places_${NM}.mp4
done
echo ALLDONE > done.flag
