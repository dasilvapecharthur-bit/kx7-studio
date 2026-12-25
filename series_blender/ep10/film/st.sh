cd /home/claude/e10; for f in act*.js film.js world10.js; do node --check --input-type=module < $f 2>/tmp/ck || { echo "ERREUR $f"; head -5 /tmp/ck | cut -c1-300; exit 1; }; done
rm -f $1 cues.json; timeout 200 node dump.js >/tmp/dump 2>&1; [ -f cues.json ] || { rm -f lb/*; PK=lb WW=180 timeout 300 node drive.js peek 1 2>&1 | grep -E "ERR|IMP|rror" | grep -v 404| cut -c1-500 | head -5; exit 1; }
timeout 550 python3 strip.py "$@" 2>&1 | cut -c1-600 | grep -v -E 'proxy|google|Allowed|^Use'
