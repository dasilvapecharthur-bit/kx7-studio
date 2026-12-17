#!/bin/bash
cd /home/claude/c2e26
export RSCALE=1.5 NATIVE=1
w() { while pgrep -f "grender.py $1" >/dev/null; do sleep 15; done; }
( w "0 900"; python3 grender.py 1200 1350 > rC.log 2>&1 ) &
( w "900 99999"; python3 grender.py 1350 1500 > rD.log 2>&1 ) &
wait
n=$(ls out/seg_*.mp4 | grep -v part | wc -l); echo "segs $n" > finish.log
python3 gsfx_c2.py > sfx.log 2>&1
bash finish_c2.sh >> finish.log 2>&1
echo ALLDONE >> finish.log
