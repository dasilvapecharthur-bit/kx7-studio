cd /home/claude/mary
while [ $(ls fr | grep -c 'jpg$') -lt 2304 ]; do node drive.js r 0 1152 >> ra.log 2>&1 & node drive.js r 1152 2304 >> rb.log 2>&1 & wait; done
while [ ! -f go ]; do sleep 2; done
python3 post.py 0 1152 a.mp4 & python3 post.py 1152 2304 b.mp4 & wait
printf "file 'a.mp4'\nfile 'b.mp4'\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 256k -t 96 -movflags +faststart final/Bloody_Mary_HD.mp4; touch done
