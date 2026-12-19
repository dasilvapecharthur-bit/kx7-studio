#!/bin/bash
cd /home/claude/bolt
for F in yt tt; do
  FMT=$F python3 render2.py 0 1095 > r${F}A.log 2>&1 &
  FMT=$F python3 render2.py 1095 2190 > r${F}B.log 2>&1 &
  wait
done
for F in yt tt; do
  N=YouTube; [ $F = tt ] && N=TikTok
  ffmpeg -v error -y -framerate 30 -i frames_$F/%05d.jpg -i mix_synth2.wav -c:v libx264 -preset medium -crf 19 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart final/Usain_Bolt_${N}_v3.mp4
done
echo ALLDONE > done.flag
