sed "s/s=s9/s=s13\&n=$1/" ../e9/dump.js > dump.js; node dump.js; python3 -c "
import json;C=json.load(open('cues.json'));print(C['t'],len(C['s']),C['s'])"
