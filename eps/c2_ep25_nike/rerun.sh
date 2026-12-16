#!/bin/bash
cd /home/claude/c2e25
export RSCALE=1.5 NATIVE=1
w() { while pgrep -f "grender.py $1" >/dev/null; do sleep 15; done; }
( w "900 99999"; python3 grender.py 900 1200 > rC.log 2>&1; python3 grender.py 1200 1500 > rE.log 2>&1 ) &
( w "0 900"; python3 grender.py 300 600 > rD.log 2>&1 ) &
wait
n=$(ls out/seg_*.mp4 | grep -v part | wc -l); echo "segs $n" > finish.log
python3 gsfx_c2.py > sfx.log 2>&1
bash finish_c2.sh >> finish.log 2>&1
echo ALLDONE >> finish.log
