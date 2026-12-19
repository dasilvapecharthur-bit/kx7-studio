import json, re
from beats import BEATS
raw = [x for x in json.load(open('words_t.json')) if x['type'] == 'word']
w = []; inb = False
for x in raw:
    t = x['text']
    if t.startswith('['): inb = True
    if not inb: w.append(x)
    if t.endswith(']'): inb = False
def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())
w = [x for x in w if norm(x['text'])]
i = 0; tl = []
for b in BEATS:
    toks = [t for t in b[0].split() if norm(t)]
    for k, t in enumerate(toks):
        if norm(t) != norm(w[i + k]['text']): print('MISMATCH', b[0], t, w[i + k]['text'])
    tl.append({'start': w[i]['start'], 'last': w[i + len(toks) - 1]['end']}); i += len(toks)
for k in range(len(tl)): tl[k]['start'] = 0.0 if k == 0 else tl[k]['start'] - .05
for k in range(len(tl)): tl[k]['end'] = tl[k + 1]['start'] if k + 1 < len(tl) else tl[k]['last'] + 1.2
json.dump(tl, open('timeline.json', 'w'))
for k, x in enumerate(tl): print(k + 1, round(x['start'], 2), round(x['end'] - x['start'], 2), BEATS[k][1])
print(len(w), i)
