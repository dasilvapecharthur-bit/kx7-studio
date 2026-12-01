#!/bin/bash
cd /home/claude/c2e09
export RSCALE=1.0
( python3 grender.py 0 300; python3 grender.py 600 676 ) > rX1.log 2>&1 &
( python3 grender.py 676 751; python3 grender.py 751 900; python3 grender.py 900 1052 ) > rX2.log 2>&1 &
( python3 grender.py 1052 1200; python3 grender.py 1502 1730 ) > rX3.log 2>&1 &
( python3 grender.py 1730 1800; python3 grender.py 2700 3000; python3 grender.py 3000 3004 ) > rX4.log 2>&1 &
wait
ls out/*.part.mp4 2>/dev/null && echo "PARTIAL LEFT" >> finish.log
python3 gsfx_c2.py > sfx.log 2>&1
bash finish_c2.sh > finish.log 2>&1
echo ALLDONE >> finish.log
