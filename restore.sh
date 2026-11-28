#!/bin/bash
# Restore the exact layout from the original studio. Run once: bash restore.sh
set -e
R=$(cd "$(dirname "$0")" && pwd)
H=/home/claude
mkdir -p $H/v3 $H/assets $H/subs $H/ep9/plates $H/ep10/plates
cp -r $R/engine/* $H/v3/
for d in ep2 ep3 ep4 ep8; do mkdir -p $H/$d; cp $R/deps/$d/* $H/$d/; done
cp $R/deps/subs/* $H/subs/
cp $R/assets/bg_music.mp3 $H/assets/
cp $R/plates/*.png $H/ep9/plates/; cp $R/plates/*.png $H/ep10/plates/
cp $R/lessons.md $R/trends_live.md $R/growth_report.md $H/
[ -d $H/kx7-media ] || git clone https://github.com/dasilvapecharthur-bit/kx7-media $H/kx7-media
ls /usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf
[ -f $H/timing.json ] || cp $R/eps/ep11_full/timing.json $H/timing.json   # v3/rend.py loads /home/claude/timing.json at import
echo RESTORED
