# ---------------------------------------------------------------- timeline + transitions (no white flashes)
TRANS = {'s02': 'whip', 's03': 'zoom', 's04': 'whipL', 's06': 'whip', 's07': 'whipL', 's08': 'zoom', 's09': 'whip',
         's10': 'zoom', 's11': 'whipL', 's12': 'whip', 's14': 'zoom', 's15': 'whipL', 's16': 'zoom', 's17': 'whip', 's18': 'zoom',
         's19': 'whipL', 's20': 'zoom', 's21': 'whip', 's22': 'zoom', 's23': 'whipL', 's24': 'zoom', 's25': 'zoom', 's26': 'whip',
         's27': 'whipL', 's28': 'whip', 's29': 'zoom', 's30': 'whipL', 's31': 'zoom', 's32': 'whip', 's33': 'zoom', 's34': 'zoom',
         's36': 'whipL', 's37': 'whip', 's38': 'zoom', 's39': 'whipL', 's40': 'zoom', 's41': 'whip', 's42': 'zoom', 's43': 'zoom',
         's44': 'whipL', 's45': 'whip', 's46': 'zoom', 's47': 'zoom'}
TR_LEN = {'whip': .18, 'whipL': .18, 'zoom': .2}

def at(t):
    i = 0
    for j, (n, s) in enumerate(ORDER):
        if s <= t + 1e-6: i = j
    st = ORDER[i][1]; en = ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
    return ORDER[i][0], (t - st), en - st

def frame(t):
    n, lt, T_ = at(t)
    img = SH[n](min(lt / T_, 1.0), lt, T_)
    tr = TRANS.get(n)
    if tr and lt < TR_LEN[tr]:
        k = lt / TR_LEN[tr]
        if tr == 'whip': img = whip(img, k, 1)
        elif tr == 'whipL': img = whip(img, k, -1)
        elif tr == 'zoom': img = zoompunch(img, k)
    return img
