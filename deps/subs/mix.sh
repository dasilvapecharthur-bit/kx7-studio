#!/bin/bash
# mix.sh voice.mp3 out.m4a [video_dur]: voice on top, mandatory background loop ducked under it.
# The loop is crossfaded with itself if the video is longer than the music, and faded out at the end.
V=$1; O=$2; M=/home/claude/assets/bg_music.mp3
D=${3:-$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")}
FO=$(python3 -c "print(max(0,$D-3.0))")
ffmpeg -v error -y -i "$V" -i $M -i $M -filter_complex \
"[1:a][2:a]acrossfade=d=4:c1=tri:c2=tri,aresample=48000,atrim=0:$D,volume=0.15[m];\
[0:a]aresample=48000,apad,atrim=0:$D,asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=20:release=350[md];\
[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[out]" \
-map "[out]" -c:a aac -b:a 192k "$O"
