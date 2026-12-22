cd /home/claude/whale; python3 post.py interp > interp.log 2>&1
python3 post.py comp 0 747 out/a.mp4 >> interp.log 2>&1 & python3 post.py comp 747 1494 out/b.mp4 >> interp.log 2>&1 & wait
printf "file 'a.mp4'\nfile 'b.mp4'\n" > out/l.txt
ffmpeg -v error -y -f concat -i out/l.txt -i mix_final.wav -c:v libx264 -preset slow -crf 17 -maxrate 18M -bufsize 36M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart final/In_My_Town_Whale.mp4; touch v2.done
