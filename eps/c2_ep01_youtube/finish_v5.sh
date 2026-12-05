#!/bin/bash
# finish_v5.sh — proposed replacement for c2e12/finish_c2.sh (v5, 05/12)
# Changes vs v4.1:
#   * NO minterpolate 60 fps (it warped text/captions at cuts and halved bits/frame after TikTok's re-encode)
#   * TikTok file = 1080x1920 30 fps, BT.709 tagged (was 720x1280 60 fps, untagged), light temporal denoise + mild sharpen
#   * bitrate ceiling computed from duration so the file always stays < 95 MB (GitHub limit 100 MB)
#   * fewer lossy generations: audio muxed onto cap.mp4 in the same encode
#   * YouTube _hq = 1440x2560 30 fps from the same 30 fps master, BT.709 tagged
# Usage: E=/home/claude/c2e12 NAME=How_Was_X_OriginStory_EpNN bash finish_v5.sh
set -e
E=${E:-/home/claude/c2e12}
NAME=${NAME:-How_Was_Ferrero_Created_OriginStory_Ep12}
OUTDIR=${OUTDIR:-/mnt/user-data/outputs}
OUT=$OUTDIR/$NAME.mp4
mkdir -p "$OUTDIR"
cd "$E"

# ---------- unchanged: concat, subtitles, audio mix ----------
ls out/seg_*.mp4 | grep -v part | sort | sed "s/^/file '/;s/$/'/" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i voice.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest video.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
# (keep the episode's SUBS_* env exactly as in finish_c2.sh)
SUBS_FS=${SUBS_FS:-64} SUBS_KEYCOL=${SUBS_KEYCOL:-1} SUBS_Y=${SUBS_Y:-.80} SUBS_KEYS=${SUBS_KEYS:-} \
  python3 $E/subs_c2.py video.mp4 timing.json voice.wav cap.mp4 0 $D > subs.log
M=$E/music.mp3
ffmpeg -v error -y -i voice.mp3 -stream_loop -1 -i $M -i sfx.wav -filter_complex \
"[1:a]aresample=48000,atrim=0:$D,volume=0.22,afade=t=out:st=$(python3 -c "print($D-1.2)"):d=1.2[m];\
[0:a]aresample=48000,apad,atrim=0:$D,asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.012:ratio=10:attack=10:release=400[md];\
[2:a]aresample=48000,atrim=0:$D,volume=0.5[fx];\
[v][md][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.84,volume=-1.2dB[out]" -map "[out]" -c:a aac -b:a 192k mix.m4a

# ---------- v5 video exports ----------
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 cap.mp4)
# video ceiling (kbit/s) so that size < 95 MB incl. 192k audio, capped at 12 Mbps (TikTok gains nothing above)
VK=$(python3 -c "print(min(12000,int((95*8e6*0.96/$D-192e3)/1000)))")
# YouTube ceiling (audio 256k), capped at 16 Mbps
VKY=$(python3 -c "print(min(16000,int((95*8e6*0.96/$D-256e3)/1000)))")
echo "duration=$D  tiktok_maxrate=${VK}k  youtube_maxrate=${VKY}k"

COL="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
# cap.mp4 was made from rgb24 by swscale defaults = BT.601 matrix, untagged -> convert to 709 matrix and tag it
TT_VF="hqdn3d=1:1:4:4,noise=c0s=2:c0f=t,scale=1080:1920:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709,unsharp=5:5:0.6:5:5:0.0,format=yuv420p"
YT_VF="hqdn3d=1:1:4:4,noise=c0s=2:c0f=t,scale=1440:2560:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709,unsharp=5:5:0.7:5:5:0.0,format=yuv420p"

# TikTok: 1080x1920, 30 fps, CRF 16 under a duration-based ceiling
ffmpeg -v error -y -i cap.mp4 -i mix.m4a -map 0:v -map 1:a -vf "$TT_VF" -r 30 \
  -c:v libx264 -preset slow -tune animation -crf 16 -maxrate ${VK}k -bufsize $((VK*2))k \
  -profile:v high -level:v 4.2 -g 60 -keyint_min 30 $COL \
  -c:a copy -shortest -movflags +faststart "$OUT"

# YouTube: 1440x2560, 30 fps
ffmpeg -v error -y -i cap.mp4 -i mix.m4a -map 0:v -map 1:a -vf "$YT_VF" -r 30 \
  -c:v libx264 -preset slow -tune animation -crf 16 -maxrate ${VKY}k -bufsize $((VKY*2))k \
  -profile:v high -level:v 5.1 -g 60 -keyint_min 30 $COL \
  -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "${OUT%.mp4}_hq.mp4"

# safety: GitHub per-file limit
for f in "$OUT" "${OUT%.mp4}_hq.mp4"; do
  S=$(stat -c %s "$f"); [ "$S" -lt 99000000 ] || { echo "TOO BIG: $f $S"; exit 1; }
  ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate,color_space,color_primaries,color_transfer -of compact "$f"
done
echo FINAL READY $OUT
