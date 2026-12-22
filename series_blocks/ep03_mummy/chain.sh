cd /home/claude/mummy
while [ $(ls fr | grep -c 'jpg$') -lt 1800 ]; do node drive.js r 0 900 >> ra.log 2>&1 & node drive.js r 900 1800 >> rb.log 2>&1 & wait; done
while [ ! -f go ]; do sleep 2; done
python3 post.py 0 900 a.mp4 & python3 post.py 900 1800 b.mp4 & wait
printf "file 'a.mp4'\nfile 'b.mp4'\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 256k -t 75 -movflags +faststart final/full.mp4; touch done
