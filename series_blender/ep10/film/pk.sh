# pk.sh PAGE TIMES COLSxW OUT [WW]
cd /home/claude/e10; rm -f lb/*; PG=$1 PK=lb WW=${5:-360} timeout 500 node drive.js peek $2 2>&1 | grep -v -E "404|^SH|agent-proxy|accounts.google|^[0-9.]+ [0-9]+$" | cut -c1-500 | head -20; python3 sheet.py $3 $4 lb/*.jpg
