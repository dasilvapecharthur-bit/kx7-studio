cd /home/claude/e6
export SET=s6f
for k in 1 2 3 4 5; do node drive.js r $1 $2 fr >> r$1.log 2>&1; done
echo FIN >> r$1.log
