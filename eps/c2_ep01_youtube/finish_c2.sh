#!/bin/bash
set -e
E=/home/claude/c2e07; OUT=/mnt/user-data/outputs/How_Were_Potato_Chips_Created_OriginStory_Ep7.mp4
mkdir -p /mnt/user-data/outputs
cd $E
ls out/seg_*.mp4 | grep -v part | sort | sed "s/^/file '/;s/$/'/" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i voice.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest video.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
SUBS_FS=64 SUBS_KEYCOL=1 SUBS_KEYS=potato,chip,chips,annoy,customer,legend,saratoga,moon's,george,crum,thick,soggy,salty,petty,thin,rock,hard,salt,that,crunch,loves,plot,twist,historians,exaggerated,english,cookbook,famous,restaurant,problem,barrels,stale,california,laura,scudder,iron,wax,bags,seal,fresh,crunchy,herman,lay,trunk,lay's,best-selling,planet,revenge,favorite,snack,crunchier,comments SUBS_Y=.80 python3 $E/subs_c2.py video.mp4 timing.json voice.wav cap.mp4 0 $D > subs.log
M=$E/music.mp3
ffmpeg -v error -y -i voice.mp3 -stream_loop -1 -i $M -i sfx.wav -filter_complex \
"[1:a]aresample=48000,atrim=0:$D,volume=0.22,afade=t=out:st=$(python3 -c "print($D-1.2)"):d=1.2[m];\
[0:a]aresample=48000,apad,atrim=0:$D,asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.012:ratio=10:attack=10:release=400[md];\
[2:a]aresample=48000,atrim=0:$D,volume=0.5[fx];\
[v][md][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.84,volume=-1.2dB[out]" -map "[out]" -c:a aac -b:a 192k mix.m4a
ffmpeg -v error -y -i cap.mp4 -i mix.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart $OUT
# HQ copy for YouTube (Arthur 29/11: 720p looked bad after YouTube compression) -> 1440x2560, max 7 Mbps (< 100 MB for GitHub)
ffmpeg -v error -y -i $OUT -vf "scale=1440:2560:flags=lanczos,unsharp=5:5:0.5:5:5:0.0" -c:v libx264 -preset slow -crf 18 -maxrate 7M -bufsize 14M -profile:v high -pix_fmt yuv420p -r 30 -movflags +faststart -c:a aac -b:a 256k -ar 48000 ${OUT%.mp4}_hq.mp4
echo FINAL READY $OUT
