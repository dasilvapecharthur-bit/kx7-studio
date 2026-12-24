cd /home/claude/e8; rm -f lb/* sheet.jpg; PG=${PGX:-view} PK=lb node drive.js peek $1 | grep -v "^SH\|404" | cut -c1-600 | head -${4:-30}; python3 sheet.py ${2:-4}x${3:-800} lb/*.jpg
for f in act*.js film.js hero.js world8.js props8.js face.js eng.js; do node --check --input-type=module < $f 2>/tmp/ck || { echo "ERREUR $f"; head -5 /tmp/ck; exit 1; }; done
