#!/bin/bash
# concat -> captions -> final mix (voice + ducked music + sfx) -> outputs
set -e
E=/home/claude/ep4; OUT=/mnt/user-data/outputs/Otto_Wanted_Stars_ep4.mp4
cd $E
ls out/seg_*.mp4 | grep -v part | sort | sed "s/^/file '/;s/$/'/" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i voice.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest video.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
SUBS_KEYCOL=1 SUBS_KEYS=star,stars,zero,judge,otto,timmy,golden,umbrella,illegal,plan,gold,medal,run,cookies,helicopters,police,sirens SUBS_Y=.74 python3 /home/claude/subs/subs.py video.mp4 timing.json voice.wav cap.mp4 0 $D > subs.log
M=/home/claude/assets/bg_music.mp3
ffmpeg -v error -y -i voice.mp3 -i $M -i $M -i sfx.wav -filter_complex \
"[1:a][2:a]acrossfade=d=4:c1=tri:c2=tri,aresample=48000,atrim=0:$D,volume=0.15[m];\
[0:a]aresample=48000,apad,atrim=0:$D,asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.012:ratio=10:attack=15:release=400[md];\
[3:a]aresample=48000,atrim=0:$D,volume=0.55[fx];\
[v][md][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.84,volume=-1.2dB[out]" -map "[out]" -c:a aac -b:a 192k mix.m4a
ffmpeg -v error -y -i cap.mp4 -i mix.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart $OUT
echo FINAL READY $OUT
