export N=${N:-1,2,3,4}; sed "s/n=1,2,3,4/n=$N/" dump.js > /tmp/dump_$$.js; cp /tmp/dump_$$.js ./dump_.js; node dump_.js; python3 strip.py "$@"
