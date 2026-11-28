#!/bin/bash
cd /home/claude/ep8
export RSCALE=.75
( python3 grender.py 0 600 > rF1.log 2>&1; python3 grender.py 900 1500 > rF2.log 2>&1 ) &
( python3 grender.py 2100 99999 > rF3.log 2>&1 ) &
wait
n=$(ls out/seg_*.mp4 | grep -v part | wc -l); echo "segs $n"
python3 gsfx.py > sfx.log 2>&1
bash finish5.sh > finish.log 2>&1
echo ALLDONE >> finish.log
