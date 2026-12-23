cd /home/claude/e7; export SET=s7
for k in 1 2 3 4 5 6; do node drive.js r $1 $2 fr >> r$1.log 2>&1; done
echo FIN >> r$1.log
if [ "$3" ]; then cd /home/claude/e7f; export SET=s6f; for k in 1 2 3; do node drive.js r 2751 2910 fr >> r.log 2>&1; done; echo FIN >> r.log; fi
