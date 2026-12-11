#!/bin/bash
# unattended: render (2 workers, auto-resume) -> sfx -> finish
cd /home/claude/ep18
export RSCALE=0.85
mkdir -p out
N=$(python3 -c "import json;print(int(json.load(open('timing.json'))['dur']*30)+1)")
NS=$(( (N + 299) / 300 )); HALF=$(( (NS / 2) * 300 ))
for pass in 1 2 3; do
  python3 grender.py 0 $HALF > rA_$pass.log 2>&1 &
  python3 grender.py $HALF 99999 > rB_$pass.log 2>&1 &
  wait
  n=$(ls out/seg_*.mp4 | grep -v part | wc -l)
  [ "$n" -ge "$NS" ] && break
  rm -f out/*.part.mp4
done
python3 gsfx.py > sfx.log 2>&1
bash finish5.sh > finish.log 2>&1
echo ALLDONE >> finish.log
