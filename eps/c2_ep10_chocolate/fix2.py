b = open('body10.py').read()
def r(a, c, cnt=1):
    global b
    assert b.count(a) == cnt, (b.count(a), a)
    b = b.replace(a, c)
# 2
r("P = pz(handL='grab', handR='grab', head=(.45, 0, 0), torso=(.45, 0), shrug=.25)", "P = pz(handL='grab', handR='grab', head=(.2, 0, 0), torso=(.35, 0), shrug=.25)")
r("guy(S, 'grinder', GRP, .1, P=P, expr='determined', look=(0, -.7))", "guy(S, 'grinder', GRP, .1, P=P, expr='determined', look=(0, -.35))")
# 3
r("C.turkey(S, (1.45, 0, 1.35), -.5, lt)", "C.turkey(S, (1.5, 0, .2), -.9, lt)")
# 4
r("'r', (.15, 2.85 + .45 * up, -1.30 - .05 * up))", "'r', (0.02, 2.95 + .35 * up, -1.42 - .05 * up))")
# 5
r("""        P = I.reach('duchess', DP, 0.0, P, 'r', (.12, 1.66, -2.2)); P = I.reach('duchess', DP, 0.0, P, 'l', (.45, 1.92 + .05 * math.sin(lt * 8), -2.3))
        h = guy(S, 'duchess', DP, 0.0, P=P, expr='happy', look=(.3, -.6))
        I.prop_in_hand(S, h, 'l', 'spoon', '#d8dce4', .6)""", """        P = I.reach('duchess', DP, 0.0, P, 'r', (.12, 1.66, -2.2)); P = I.reach('duchess', DP, 0.0, P, 'l', (.45, 1.80 + .03 * math.sin(lt * 8), -2.3))
        h = guy(S, 'duchess', DP, 0.0, P=P, expr='happy', look=(.3, -.6))
        hp = hand(h, 'l'); S.rs.cap(V(*hp), V(.45, 1.47, -2.3), .015, M('#d8dce4', .8)); S.rs.ell(V(.45, 1.47, -2.3), V(.05, .02, .04), M('#ffffff', .3))""")
# 6
r("""    for nm, pp, yy, P in I.high_five('conq', 'king', (0, 0, .2), st, .25, d=1.7):
        guy(S, nm, pp, yy, P=P, expr='laugh')""", """    for nm, pp, yy, P in I.high_five('conq', 'king', (0, 0, .2), st, .25, d=1.7):
        P = pmix(P, pv(P, armR=(.3, .3, .5), handR='open'), cl((st - .55) / .3))
        guy(S, nm, pp, yy, P=P, expr='laugh')""")
# 7
r("""        p = (-2.0, 0, -3.6)
        P = I.reach('vanh', p, 0.0, pz(handR='grab', handL='grab', head=(-.05, 0, 0), lean=(.04, 0)), 'r', e)
        P = I.reach('vanh', p, 0.0, P, 'l', (e[0] + .15, e[1], e[2] + .05))
        guy(S, 'vanh', p, 0.0, P=P, expr='determined')""", """        p = (-2.4, 0, -3.85)
        P = I.reach('vanh', p, .25, pz(handR='grab', handL='grab', head=(-.05, 0, 0), lean=(.04, 0)), 'r', e)
        P = I.reach('vanh', p, .25, P, 'l', (-1.9 + math.cos(a) * .7, e[1], -2.6 - math.sin(a) * .7))
        guy(S, 'vanh', p, .25, P=P, expr='determined')""")
# 8
r("V3._cyl(.32, .16, 12, .26), M('#9a9aa0', .6))", "V3._cyl(.32, .16, 12, .26), M('#8a8a90', .5))")
# 9 / 10
r("FRY = (-1.35, 0, -1.85)", "FRY = (-1.25, 0, -1.9)"); r("PE = (-1.35, 0, -1.85)", "PE = (-1.25, 0, -1.9)")
r("""        P = I.reach('fry', FRY, -.9, P, 'r', (-1.88 + .6 * s_, 1.95, -2.45 + .05 * math.cos(lt * 5)))
        P = I.reach('fry', FRY, -.9, P, 'l', (-1.4, 1.75, -2.1))
        h = guy(S, 'fry', FRY, -.9, P=P, expr='think', look=(-.3, -.5))
        I.prop_in_hand(S, h, 'r', 'ladle', '#8a5a2a', .8)""", """        tip = (-1.9 + .12 * math.sin(lt * 5), 1.45, -2.5 + .12 * math.cos(lt * 5))
        P = I.reach('fry', FRY, -.9, P, 'r', (tip[0] + .28, 1.95, tip[2] + .22))
        P = I.reach('fry', FRY, -.9, P, 'l', (-1.4, 1.75, -2.1))
        h = guy(S, 'fry', FRY, -.9, P=P, expr='think', look=(-.3, -.5))
        hp = hand(h, 'r'); S.rs.cap(V(*hp), V(*tip), .02, M('#8a5a2a', .3)); S.rs.ell(V(*tip), V(.07, .03, .07), M('#8a5a2a', .3))""")
r("""        P = I.reach('peter', PE, -.9, P, 'r', (-1.88 + .6 * s_, 1.95, -2.45 + .05 * math.cos(lt * 5)))
        h = guy(S, 'peter', PE, -.9, P=P, expr='think', look=(-.3, -.4)); I.prop_in_hand(S, h, 'r', 'ladle', '#8a5a2a', .8)""", """        tip = (-1.9 + .12 * math.sin(lt * 5), 1.45, -2.5 + .12 * math.cos(lt * 5))
        P = I.reach('peter', PE, -.9, P, 'r', (tip[0] + .28, 1.95, tip[2] + .22))
        h = guy(S, 'peter', PE, -.9, P=P, expr='think', look=(-.3, -.4))
        hp = hand(h, 'r'); S.rs.cap(V(*hp), V(*tip), .02, M('#8a5a2a', .3)); S.rs.ell(V(*tip), V(.07, .03, .07), M('#8a5a2a', .3))""")
r("c = cam(k, ((-3.6, 3.1, 2.6), (-1.5, 2.45, -2.0), 40), ((-3.3, 3.05, 2.1), (-1.5, 2.5, -2.0), 38), pb=1.0)", "c = cam(k, ((-3.6, 3.2, 2.6), (-1.5, 2.7, -2.0), 40), ((-3.3, 3.15, 2.1), (-1.5, 2.75, -2.0), 38), pb=1.0)", 2)
# 11
r("lp = hand(h, 'r', (0, -.05, .48)); C.tbox", "lp = hand(h, 'r', (0, -.05, .48)); lp = (lp[0] - .12, lp[1], lp[2]); C.tbox")
# 12 / 13
r("""    for nm, pp, yy, P in I.hug('peter', 'nestle', (0, 0, .2), st, d=1.05):
        o = .52 if nm == 'peter' else -.52
        P = pv(P, head=(.05, -.25 if nm == 'peter' else .25, 0))
        P = I.reach(nm, pp, yy, P, 'r', (o, 2.15, .02)); P = I.reach(nm, pp, yy, P, 'l', (o, 1.85, .02))
        guy(S, nm, pp, yy, P=P, expr='love')""", """    for nm, pp, yy, P in I.hug('peter', 'nestle', (0, 0, .2), st, d=1.3):
        o = .6 if nm == 'peter' else -.6
        P = pv(P, head=(.05, -.1 if nm == 'peter' else .1, 0))
        P = I.reach(nm, pp, yy, P, 'r', (o, 2.15, .02)); P = I.reach(nm, pp, yy, P, 'l', (o, 1.85, .02))
        guy(S, nm, pp, yy, P=P, expr='love')
    C.bar(S, (-.2, 2.2, .75), 2.0, Rx(-.6), '#2a5aa8', '#f4e4b0', .5)""")
# 14
r("for j, (nm, x) in enumerate((('fry', -1.6), ('peter', 0), ('lindt', 1.6))):", "for j, (nm, x) in enumerate((('fry', -1.6), ('peter', -.2), ('lindt', 1.6))):")
r("if nm == 'lindt': P = I.reach(nm, (1.4, 0, -3.05), 0.0, P, 'r', (1.05, 1.36, -2.35)); P = I.reach(nm, (1.4, 0, -3.05), 0.0, P, 'l', (1.75, 1.36, -2.45));",
  "if nm == 'lindt': P = pv(P, torso=(.55, 0), handR='flat', handL='flat'); P = I.reach(nm, (1.4, 0, -3.05), 0.0, P, 'r', (1.05, 1.38, -2.42)); P = I.reach(nm, (1.4, 0, -3.05), 0.0, P, 'l', (1.75, 1.38, -2.48));")
# 15
r("I.group_jump(['kidc1', 'seller', 'kidc2'], (0, 0, .3), st, .15)", "I.group_jump(['kidc1', 'seller', 'kidc2'], (0, 0, .3), st, .15, h=.55)")
r("c = two(k, 8.4, -.3, 3.0, 44, .2, 0); S = SP(c, lt)", "c = two(k, 8.8, -.3, 2.7, 44, .2, 0); S = SP(c, lt)")
# 16
r("guy(S, 'seller', (1.6, 0, -3.2), 0.0, P=pv(wave(lt)", "guy(S, 'seller', (1.6, 0, -3.0), 0.0, P=pv(wave(lt)")
# 17
r("'r', (p[0] - .30, 1.15 + .6 * ease(up), p[2] + .30 + .15 * up))", "'r', (p[0] - .42, 1.10 + .35 * ease(up), p[2] + .30 + .08 * up))")
# 18
r("I.shoulders(['kidc2', 'seller', 'kidc1'], (0, 0, .5), st, gap=.95)", "I.shoulders(['kidc2', 'seller', 'kidc1'], (0, 0, .5), st, gap=1.1)")
r("'r', (1.20, 1.80, .38)), 'l', (-1.20, 1.80, .38))", "'r', (.80, 1.78, .45)), 'l', (-.80, 1.78, .45))")
open('body10.py', 'w').write(b)
s = open('choc_sets.py').read()
assert "'#ddd2bc'" in s and "'#cfc2ae'" in s
s = s.replace("'#ddd2bc'", "'#b8ab94'").replace("'#cfc2ae'", "'#b8ab98'")
open('choc_sets.py', 'w').write(s)
print('ok')
