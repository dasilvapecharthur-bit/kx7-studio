cd /home/claude/size
while [ $(ls fr/*.jpg | wc -l) -lt 2835 ]; do pgrep -f "node drive.js r" >/dev/null || { node drive.js r 0 1418 >> ra.log 2>&1 & node drive.js r 1418 2835 >> rb.log 2>&1 & wait; }; sleep 4; done; sleep 2
python3 post.py 0 1418 a.mp4 & python3 post.py 1418 2835 b.mp4 & wait
printf "file 'a.mp4'\nfile 'b.mp4'\n" > l.txt; mkdir -p final; ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 256k -t 94.5 -movflags +faststart final/In_This_Town_Names.mp4; touch done
