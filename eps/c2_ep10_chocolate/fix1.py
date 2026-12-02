b = open('body10.py').read()
def r(a, c):
    global b
    assert a in b, a
    b = b.replace(a, c, 1)
# 1
r("'l', (.18, 1.68, .22))", "'l', (.12, 1.60, .22))")
r("c = cam(k, ((.9, 2.7, 3.0), (.15, 2.0, .15), 40), ((.4, 2.55, 2.5), (.15, 2.0, .15), 36), pb=1.0)", "c = cam(k, ((1.1, 3.0, 3.6), (.15, 2.1, .15), 42), ((.6, 2.9, 3.0), (.15, 2.1, .15), 38), pb=1.0)")
# 2
r("""        c = cam(k, ((-.2, 3.4, 2.2), (-1.9, 1.3, -1.9), 42), ((-.6, 3.1, 1.6), (-1.9, 1.4, -1.9), 38), pb=1.0)
        S = AZ(c, lt)
        P = pz(handL='grab', handR='open', head=(.4, .1, 0), torso=(.3, 0), shrug=.2)
        P = I.reach('grinder', GRP, .3, P, 'l', (-2.15, 1.25, -1.95))
        h = guy(S, 'grinder', GRP, .3, P=ST(P, st), expr='happy', look=(0, -.6)); beans_in(S, h, 'l', 4)
        img = azd(S, dof=(3.4, .05))
        return holo(img, S, (-1.9, 3.8, -1.9),""", """        c = cam(k, ((-.3, 2.6, 1.7), (-1.5, 1.7, -2.1), 42), ((-.7, 2.5, 1.2), (-1.5, 1.7, -2.1), 38), pb=1.0)
        S = AZ(c, lt)
        C.box(S, (-1.0, .5, -1.85), (.4, .5, .4), '#6a5a4a', .05); C.box(S, (-1.0, .35, -1.44), (.25, .15, .01), '#ff7a20', .1, em=1.8)
        S.rs.cvx(V(-1.0, 1.03, -1.85), V3._cyl(.42, .04, 12), M('#3a3430', .3)); C.beans(S, (-1.0, 1.07, -1.85), .3, 20, 7)
        _al(S, (-1.0, .6, -1.2), '#ff8a30', .6, 2.5)
        P = pz(handL='flat', handR='open', head=(.4, .1, 0), torso=(.3, 0), shrug=.2)
        P = I.reach('grinder', GRP, .3, P, 'l', (-1.05, 1.20, -1.85))
        h = guy(S, 'grinder', GRP, .3, P=ST(P, st), expr='happy', look=(.3, -.6))
        img = azd(S, dof=(3.4, .05))
        return holo(img, S, (-1.5, 4.4, -2.3),""")
r("c = cam(k, ((-1.0, 2.7, .9), (-1.9, 1.2, -1.9), 40), ((-1.3, 2.5, .6), (-1.9, 1.2, -1.9), 36), pb=1.0)", "c = cam(k, ((-.6, 2.5, 1.0), (-1.9, 1.5, -2.0), 40), ((-.9, 2.4, .7), (-1.9, 1.5, -2.0), 36), pb=1.0)")
# 3
r("c = two(k, 7.4, -.4, 3.0, 42, .3, .1); S = AZ(c, lt)", "c = two(k, 8.8, -.4, 3.0, 44, .3, .1); S = AZ(c, lt)")
r("guy(S, 'trader', TRP, -.6, P=ARMS_CROSSED, expr='sceptic')", "guy(S, 'trader', TRP, -.6, P=I.reach('trader', TRP, -.6, I.reach('trader', TRP, -.6, pz(handR='relax', handL='relax', head=(-.08, 0, .06)), 'r', (1.10, 1.72, .13)), 'l', (.86, 1.72, -.03)), expr='sceptic')")
# 4
r("""        c = cam(k, ((-1.6, 2.6, -.6), (-4.6, .95, -3.2), 40), ((-2.2, 2.4, -1.2), (-4.6, 1.0, -3.2), 34), pb=1.0)
        S = AZ(c, lt)
        img = azd(S, dof=(3.0, .05))
        img = sparkle(img, S, (-5.15, 1.15, -3.2), st)
        return holo(img, S, (-4.9, 2.2, -3.2),""", """        c = cam(k, ((2.9, 2.0, -.7), (2.05, .55, -2.15), 40), ((2.6, 1.8, -1.1), (2.05, .55, -2.15), 34), pb=1.0)
        S = AZ(c, lt)
        C.beans(S, (2.0, .62, -2.2), .32, 30, 21)
        img = azd(S, dof=(3.0, .05))
        img = sparkle(img, S, (2.0, .75, -2.2), st)
        return holo(img, S, (2.0, 2.0, -2.2),""")
# 5
r("C.turkey(S, (2.2, 0, .9), -.8, lt)", "C.turkey(S, (1.45, 0, 1.35), -.5, lt)")
# 6,7,9
r("armL=(2.2, -.5, .5), handL='open', head=(-.1, 0, 0), lean=(-.03, 0))", "armL=(2.2, .5, .5), handL='open', head=(-.1, 0, 0), lean=(-.03, 0))")
r("'r', (.3, 2.95 + .25 * (1 - up), -1.2 - .1 * (1 - up)))", "'r', (.15, 2.85 + .45 * up, -1.30 - .05 * up))")
r("MON = (0, .74, -1.7)", "MON = (0, .76, -1.7)")
# 10
r("""        P = I.reach('conq', (-.9, 0, -.3), .6, pz(handR='grab', handL='grab', torso=(.1, 0)), 'r', (-.25, 1.7, .0))
        h = guy(S, 'conq', (-.9, 0, -.3), .6, P=P, expr='excited', talk=True)
        I.prop_in_hand(S, h, 'r', 'bag', '#b89a6a', 1.2)""", """        P = I.reach('conq', (-.9, 0, -.3), .6, pz(handR='grab', handL='open', torso=(.1, 0)), 'r', (-.25, 1.55, .15))
        h = guy(S, 'conq', (-.9, 0, -.3), .6, P=P, expr='excited', talk=True)
        p_ = hand(h, 'r', (0, -.05, .1)); S.rs.ell(V(p_[0], p_[1] - .2, p_[2]), V(.2, .24, .18), M('#b89a6a', .05)); C.beans(S, (p_[0], p_[1] - .02, p_[2]), .13, 9, 3)""")
# 11
r("""        DP = (0, 0, -3.15)
        c = cam(k, ((.9, 2.9, .6), (0, 1.6, -2.3), 40), ((.5, 2.7, .1), (-.1, 1.6, -2.3), 36), pb=1.0)""", """        DP = (0, 0, -2.95)
        c = cam(k, ((.7, 2.5, .2), (.15, 1.9, -2.5), 40), ((.4, 2.45, -.2), (.15, 1.9, -2.5), 36), pb=1.0)""")
r("""        P = I.reach('duchess', DP, 0.0, P, 'r', (-.1 + s_, 1.95, -2.25)); P = I.reach('duchess', DP, 0.0, P, 'l', (.55, 1.6, -2.05))
        h = guy(S, 'duchess', DP, 0.0, P=P, expr='happy', look=(0, -.6))
        I.prop_in_hand(S, h, 'r', 'spoon', '#d8dce4', .6)
        img = ctd(S, dof=(2.9, .05))
        return holo(img, S, (0, 3.9, -2.4), pan_big('SPANISH RECIPE', '+ SUGAR', 'and cinnamon', PINK, WHT, 'SWEET', PINK, 76), (420, 140), k=st / .2, col=PINK)""",
"""        P = I.reach('duchess', DP, 0.0, P, 'r', (.12, 1.66, -2.2)); P = I.reach('duchess', DP, 0.0, P, 'l', (.45, 1.92 + .05 * math.sin(lt * 8), -2.3))
        h = guy(S, 'duchess', DP, 0.0, P=P, expr='happy', look=(.3, -.6))
        I.prop_in_hand(S, h, 'l', 'spoon', '#d8dce4', .6)
        img = ctd(S, dof=(2.9, .05))
        return holo(img, S, None, pan_big('SPANISH RECIPE', '+ SUGAR', 'and cinnamon', PINK, WHT, 'SWEET', PINK, 76), (420, 140), k=st / .2, col=PINK, beam=False)""")
# 12
r("I.high_five('conq', 'king', (0, 0, .2), st, .25)", "I.high_five('conq', 'king', (0, 0, .2), st, .25, d=1.7)")
r("return holo(img, S, (0, 4.6, .2), pan_big('VERDICT'", "return holo(img, S, (0, 5.2, .2), pan_big('VERDICT'")
# 13
r("'r', (-.75, 2.55, .55))", "'r', (-.75, 2.42, .6))"); r("'r', (-.7, 2.4, .6))", "'r', (-.7, 2.30, .62))")
# 14
r("pz(armR=(1.6, .4, .9), handR='point', armL=(.4, .2, .7), head=(.1, -.25, .05), twist=-.15)", "pz(armR=(1.6, .4, .9), handR='open', armL=(.4, .2, .7), head=(.1, -.25, .05), twist=-.15)")
# 15
r("""        a = lt * 1.5; tip = (-1.9 + math.cos(a) * .9, 3.75, -2.6 + math.sin(a) * .9)
        hp = (-1.9 + .9, 3.75, -2.6 + .1) if True else tip
        p = (-.8, 0, -2.2)
        P = I.reach('vanh', p, -1.3, pz(handR='grab', handL='grab', head=(-.2, 0, 0), lean=(.04, 0)), 'r', (-1.05, 3.4, -2.45))
        P = I.reach('vanh', p, -1.3, P, 'l', (-1.0, 3.35, -2.75))
        guy(S, 'vanh', p, -1.3, P=P, expr='determined')""", """        a = PI / 2 + .6 * math.sin(lt * 1.5)
        e = (-1.9 + math.cos(a) * .9, 2.75 - .18 * (.5 + .5 * math.sin(lt * 2.2)), -2.6 - math.sin(a) * .9)
        p = (-2.0, 0, -3.6)
        P = I.reach('vanh', p, 0.0, pz(handR='grab', handL='grab', head=(-.05, 0, 0), lean=(.04, 0)), 'r', e)
        P = I.reach('vanh', p, 0.0, P, 'l', (e[0] + .15, e[1], e[2] + .05))
        guy(S, 'vanh', p, 0.0, P=P, expr='determined')""")
# 16
r("pan_big('NEW!', 'COCOA POWDER', 'cheap & easy to mix', ORG, BRN, '1828', YEL, 54)", "pan_big('NEW!', 'COCOA POWDER', 'cheap & easy to mix', ORG, BRN, '1828', YEL, 44)")
r("V3._cyl(.32, .16, 12, .26), M('#c8c8cc', .6)); S.rs.ell(V(.35, 2.07", "V3._cyl(.32, .16, 12, .26), M('#9a9aa0', .6)); S.rs.ell(V(.35, 2.07")
# 17 / 22
r("FRY = (-1.15, 0, -1.95)", "FRY = (-1.35, 0, -1.85)"); r("PE = (-1.15, 0, -1.95)", "PE = (-1.35, 0, -1.85)")
b = b.replace("I.reach('fry', FRY, -.7,", "I.reach('fry', FRY, -.9,").replace("guy(S, 'fry', FRY, -.7,", "guy(S, 'fry', FRY, -.9,")
b = b.replace("I.reach('peter', PE, -.7,", "I.reach('peter', PE, -.9,").replace("guy(S, 'peter', PE, -.7,", "guy(S, 'peter', PE, -.9,")
r("P = I.reach('fry', FRY, -.9, P, 'r', (-1.82 + s_, 2.15, -2.45 + .08 * math.cos(lt * 5)))", "P = I.reach('fry', FRY, -.9, P, 'r', (-1.88 + .6 * s_, 1.95, -2.45 + .05 * math.cos(lt * 5)))")
r("P = I.reach('peter', PE, -.9, P, 'r', (-1.82 + s_, 2.15, -2.45 + .08 * math.cos(lt * 5)))", "P = I.reach('peter', PE, -.9, P, 'r', (-1.88 + .6 * s_, 1.95, -2.45 + .05 * math.cos(lt * 5)))")
r("P = pz(handR='grab', handL='grab', head=(.3, -.2, 0), torso=(.15, 0))\n        P = I.reach('fry'", "P = pz(handR='grab', handL='grab', head=(.12, -.3, 0), torso=(.15, 0))\n        P = I.reach('fry'")
r("""        c = cam(k, ((-.6, 3.3, 5.0), (-1.3, 2.35, -2.1), 42), ((-1.1, 3.2, 4.4), (-1.3, 2.4, -2.1), 40), pb=1.0)
        S = WK(c, lt, mode='fry')""", """        c = cam(k, ((-.2, 2.7, 3.6), (-1.5, 2.2, -2.1), 40), ((-.6, 2.6, 3.0), (-1.5, 2.2, -2.1), 38), pb=1.0)
        S = WK(c, lt, mode='fry')""")
# 18
r("""        c = cam(k, ((2.4, 3.3, 1.2), (1.6, 1.4, -2.3), 40), ((2.0, 3.0, .7), (1.5, 1.4, -2.3), 36), pb=1.0)
        S = WK(c, lt, mode='fry')
        P = pz(handR='grab', handL='grab', torso=(.35, 0), head=(.4, 0, 0))
        P = I.reach('fry', FP, 0.0, P, 'r', (1.25, 1.42, -2.25)); P = I.reach('fry', FP, 0.0, P, 'l', (2.15, 1.42, -2.35))
        guy(S, 'fry', FP, 0.0, P=P, expr='determined', look=(0, -.7))
        img = wkd(S, dof=(3.0, .05))
        return holo(img, S, (1.6, 3.2, -2.3), pan_big('POUR INTO', 'MOLDS', 'and let it set', CYAN, WHT, 'MOLD', YEL, 70), (400, 130), k=st / .2)""",
"""        c = cam(k, ((2.6, 2.6, 1.4), (1.6, 1.95, -2.6), 40), ((2.2, 2.5, .9), (1.6, 1.95, -2.6), 36), pb=1.0)
        S = WK(c, lt, mode='fry')
        P = pz(handR='grab', handL='grab', torso=(.35, 0), head=(.4, 0, 0))
        P = I.reach('fry', FP, 0.0, P, 'r', (1.95, 1.78, -2.30)); P = I.reach('fry', FP, 0.0, P, 'l', (1.70, 1.72, -2.22))
        h = guy(S, 'fry', FP, 0.0, P=P, expr='determined', look=(0, -.7))
        jp = hand(h, 'r', (0, -.08, .08)); S.rs.cvx(V(jp[0] - .1, jp[1] - .1, jp[2]), V3._cyl(.12, .26, 10, .09), M('#c8703a', .8))
        S.rs.cap(V(1.98, 1.55, -2.33), V(2.0, 1.31, -2.35), .025, M('#5a301c', .5))
        for j in range(3): S.rs.pbox(V(1.78 + j * .22, 1.322, -2.35), V(.09, .012 * cl(st / sd) + .001, .13), M('#5a301c', .5))
        img = wkd(S, dof=(3.0, .05))
        return holo(img, S, None, pan_big('POUR INTO', 'MOLDS', 'and let it set', CYAN, WHT, 'MOLD', YEL, 70), (400, 130), k=st / .2, beam=False)""")
# 19
r("pan_big('WORLD FIRST', 'CHOCOLATE BAR', \"J.S. Fry & Sons, 1847\", YEL, BRN, '#1', YEL, 54)", "pan_big('WORLD FIRST', 'CHOCOLATE BAR', \"J.S. Fry & Sons, 1847\", YEL, BRN, '#1', YEL, 44)")
r("pz(armR=(2.6, .2, .4), handR='grab', armL=(1.0, .4, 1.3)", "pz(armR=(2.3, .35, .6), handR='grab', armL=(1.0, .4, 1.3)")
r("bar_in(S, h, 'r', 1.7, '#8a1a2a', .4)", "bar_in(S, h, 'r', 1.9, '#8a1a2a', .4)")
# 20
r("'r', (p[0] + .2, 2.35 + .1 * bite, p[2] + .45))", "'r', (p[0] + .08, 2.52 + .08 * bite, p[2] + .38))")
# 21
r("c = two(k, 7.0, .3, 2.9, 42, .2, 0); S = WK(c, lt, mode='fry')", "c = two(k, 8.6, .3, 2.9, 44, .2, .05); S = WK(c, lt, mode='fry')")
r("pv(CHEER, handR='grab'), bounce(lt, 2.2)), expr='laugh'); ", "pv(CHEER, handR='open'), bounce(lt, 2.2)), expr='laugh')")
r("armL=(2.2, -.3, .6), handL='open'), bounce(lt + .3, 2.2))", "armL=(2.4, .5, .4), handL='open'), bounce(lt + .3, 2.2))")
r("return holo(img, S, (0, 4.6, .2), pan, (420, 150), k=st / .2, col=GRN)", "return holo(img, S, (0, 5.3, .2), pan, (420, 150), k=st / .2, col=GRN)")
# 23
r("c = two(k, 6.8, .2, 2.9, 42, .1, 0); S = WK(c, lt, view='alps', mode='swiss')", "c = two(k, 8.2, .2, 2.9, 44, .1, .1); S = WK(c, lt, view='alps', mode='swiss')")
r("armL=(1.4, -.4, 1.1), handL='open', head=(.1, .2, 0))", "armL=(1.4, .4, 1.1), handL='open', head=(.1, .2, 0))")
r("I.prop_in_hand(S, h, 'r', 'box', '#e8e8ec', .55)", "I.prop_in_hand(S, h, 'r', 'box', '#e8e8ec', .55)\n        lp = hand(h, 'r', (0, -.05, .48)); C.tbox(S, lp, (.2, .1, .01), '#ffffff', C.timg('milklab', lambda: C._sign_img('MILK', (240, 160), (240, 240, 236), (40, 90, 170), fs=70)), em=.1)")
# 24
r("""    for nm, pp, yy, P in I.hug('peter', 'nestle', (0, 0, .2), st):
        guy(S, nm, pp, yy, P=P, expr='love')""", """    for nm, pp, yy, P in I.hug('peter', 'nestle', (0, 0, .2), st, d=1.05):
        o = .52 if nm == 'peter' else -.52
        P = pv(P, head=(.05, -.25 if nm == 'peter' else .25, 0))
        P = I.reach(nm, pp, yy, P, 'r', (o, 2.15, .02)); P = I.reach(nm, pp, yy, P, 'l', (o, 1.85, .02))
        guy(S, nm, pp, yy, P=P, expr='love')
    C.bar(S, (0, 1.30, -2.15), 1.6, None, '#2a5aa8', '#f4e4b0', .5)""")
r("pan_big('INVENTED', 'MILK CHOCOLATE!', 'cocoa + sugar + milk', GRN, BRN, '1875', YEL, 54)", "pan_big('INVENTED', 'MILK CHOCOLATE!', 'cocoa + sugar + milk', GRN, BRN, '1875', YEL, 40)")
# 26
r("""    P = I.reach('lindt', LI, 0.0, pz(handR='grab', head=(-.05, 0, 0), armL=(1.0, .5, 1.5), handL='open'), 'r', (LI[0] + .08, 2.62, LI[2] + .42))
    h = guy(S, 'lindt', LI, 0.0, P=ST(P, st), expr='love', eyes='closed'); I.prop_in_hand(S, h, 'r', 'spoon', '#5a301c', .5)""",
"""    P = I.reach('lindt', LI, 0.0, pz(handR='grab', head=(-.05, 0, 0), armL=(1.0, .5, 1.5), handL='open'), 'r', (LI[0] + .15, 2.45, LI[2] + .5))
    h = guy(S, 'lindt', LI, 0.0, P=ST(P, st), expr='love', eyes='closed')
    m = (LI[0] + .03, 2.66, LI[2] + .3); S.rs.cap(V(*hand(h, 'r', (0, 0, .04))), V(*m), .015, M('#c8ccd4', .8)); S.rs.ell(V(*m), V(.05, .02, .04), M('#5a301c', .5))""")
r("pan_big('RESULT', 'SUPER SMOOTH', 'melts in your mouth', PINK, WHT, 'CONCHE', PINK, 56)", "pan_big('RESULT', 'SUPER SMOOTH', 'melts in your mouth', PINK, WHT, 'CONCHE', PINK, 46)")
# 27
r("if nm == 'lindt': P = I.reach(nm, (1.4, 0, -3.25), 0.0, P, 'r', (1.2, 1.42, -2.25)); guy(S, nm, (1.4, 0, -3.25), 0.0, P=P, expr='determined', look=(0, -.6)); continue",
  "if nm == 'lindt': P = I.reach(nm, (1.4, 0, -3.05), 0.0, P, 'r', (1.05, 1.36, -2.35)); P = I.reach(nm, (1.4, 0, -3.05), 0.0, P, 'l', (1.75, 1.36, -2.45)); guy(S, nm, (1.4, 0, -3.05), 0.0, P=P, expr='determined', look=(0, -.6)); continue")
# 28
r("armL=(1.5, -.3, .9), handL='open'))]), st), expr=I.expr_blend(st, [(0, 'smug')", "armL=(1.5, .3, .9), handL='open'))]), st), expr=I.expr_blend(st, [(0, 'smug')")
# 29
r("c = two(k, 7.6, -.3, 3.0, 44, .2, 0); S = SP(c, lt)", "c = two(k, 8.4, -.3, 3.0, 44, .2, 0); S = SP(c, lt)")
r("return holo(img, S, (0, 5.0, .3), pan_big('NOW', 'ANYONE CAN BUY', 'one bar = a few coins', GRN, WHT, 'SNACK', GRN, 50), (480, 140), k=(st - .25) / .2, col=GRN)",
  "return holo(img, S, None, pan_big('NOW', 'ANYONE CAN BUY', 'one bar = a few coins', GRN, WHT, 'SNACK', GRN, 42), (480, 140), k=(st - .25) / .2, col=GRN, beam=False)")
# 30
r("'r', (p[0] + .18, 2.0 + .12 * bite, p[2] + .45))", "'r', (p[0] + .06, 1.86 + .06 * bite, p[2] + .36))")
# 31
r("guy(S, 'seller', (2.2, 0, -3.2), 0.0, P=pv(wave(lt)", "guy(S, 'seller', (1.6, 0, -3.2), 0.0, P=pv(wave(lt)")
r("I.money_rain(S, (0, 0, -.6), lt, 30, 6.0, 5, '#6a3a22')", "I.money_rain(S, (0, 0, -1.6), lt, 30, 6.0, 5, '#6a3a22')")
# 32
r("""        P = pz(handR='grab', handL='grab', torso=(.3, 0), head=(.3, 0, 0))
        P = I.reach('ama', (.9, 0, -1.2), -.2, P, 'r', (.55, 1.0, -1.9)); P = I.reach('ama', (.9, 0, -1.2), -.2, P, 'l', (1.2, 1.0, -1.9))
        guy(S, 'ama', (.9, 0, -1.2), -.2,""", """        P = pz(handR='flat', handL='flat', torso=(.55, 0), head=(.3, 0, 0))
        P = I.reach('ama', (.9, 0, -.92), -.2, P, 'r', (.6, .93, -1.6)); P = I.reach('ama', (.9, 0, -.92), -.2, P, 'l', (1.2, .93, -1.6))
        guy(S, 'ama', (.9, 0, -.92), -.2,""")
# 33
r("c = cam(k, ((-.4, 3.0, 5.6), (0, 2.5, -.2), 42), ((.2, 2.9, 4.8), (0, 2.6, -.2), 38), pb=1.0)", "c = cam(k, ((-.4, 2.9, 6.4), (-.3, 2.2, -.2), 44), ((.2, 2.8, 5.6), (-.3, 2.3, -.2), 40), pb=1.0)")
# 34
r("'r', (p[0] - .32, 1.15 + .9 * ease(up), p[2] + .25 + .2 * up))", "'r', (p[0] - .30, 1.15 + .6 * ease(up), p[2] + .30 + .15 * up))")
# 35
r("'r', (p[0] + .2, 2.0, p[2] + .45))", "'r', (p[0] + .08, 1.82, p[2] + .40))")
# 36
r("""        for nm, pp, yy, P in I.piggyback('seller', 'kidc1', (0, 0, .2), st):
            h = guy""", """        for nm, pp, yy, P in I.piggyback('seller', 'kidc1', (0, 0, .2), st):
            if nm == 'seller': P = pv(P, handL='open', handR='open')
            h = guy""")
r("pan_big('REMEMBER', 'CHOCOLATE = MONEY', 'once upon a time', YEL, YEL, 'TRUE', GRN, 44)", "pan_big('REMEMBER', 'CHOCOLATE = MONEY', 'once upon a time', YEL, YEL, 'TRUE', GRN, 34)")
# 37
r("""    for nm, pp, yy, P in I.shoulders(['kidc2', 'seller', 'kidc1'], (0, 0, .5), st, gap=.95):
        h = guy""", """    for nm, pp, yy, P in I.shoulders(['kidc2', 'seller', 'kidc1'], (0, 0, .5), st, gap=.95):
        if nm == 'seller': P = I.reach('seller', pp, yy, I.reach('seller', pp, yy, P, 'r', (1.20, 1.80, .38)), 'l', (-1.20, 1.80, .38))
        h = guy""")
open('body10.py', 'w').write(b)

s = open('choc_sets.py').read()
def q(a, c):
    global s
    assert a in s, a; s = s.replace(a, c)
q("S.rs.cvx(V(p[0], p[1] + .25 * s, p[2]), _cyl(.1 * s, .2 * s, 10, .05 * s), M(GOLD, .85))\n    S.rs.cvx(V(p[0], p[1] + .34 * s, p[2]), _cyl(.09 * s, .01, 10), M('#6a3a1c', .4))",
  "S.rs.cvx(V(p[0], p[1] + .25 * s, p[2]), _cyl(.05 * s, .2 * s, 10, .11 * s), M(GOLD, .85))\n    S.rs.cvx(V(p[0], p[1] + .34 * s, p[2]), _cyl(.1 * s, .01, 10), M('#6a3a1c', .4))")
q("sugar_bowl(S, (.6, 1.26, -2.0), 1.2)", "sugar_bowl(S, (.45, 1.26, -2.3), 1.2)")
q("box(S, (0, 1.22, -2.1), (3.0, .04, .55), '#f4f0e4', .15)", "box(S, (0, 1.22, -2.1), (3.0, .04, .55), '#ddd2bc', .15)")
q("    S.rs.cap(O + V(0, 2.0 - y, 0), O + V(0, 3.9, 0), .07, M('#8a8a90', .8))\n    a = t * 1.5 * run\n    for k in (0, 1): S.rs.cap(O + V(math.cos(a + k * PI / 2) * .9, 3.75, math.sin(a + k * PI / 2) * .9), O + V(-math.cos(a + k * PI / 2) * .9, 3.75, -math.sin(a + k * PI / 2) * .9), .04, M('#5a5a60', .7))",
  "    S.rs.cap(O + V(0, 2.0 - y, 0), O + V(0, 3.45, 0), .07, M('#8a8a90', .8))\n    a = PI / 2 + .6 * math.sin(t * 1.5 * run)\n    S.rs.cap(O + V(math.cos(a) * .9, 2.75 - y, -math.sin(a) * .9), O + V(-math.cos(a) * .9, 2.75 - y, math.sin(a) * .9), .04, M('#5a5a60', .7))")
q("    S.rs.cap(V(p[0] + x, 1.2, p[2]), V(p[0], 2.4, p[2] - .6), .04, M('#4a4a50', .7))", "    S.rs.cap(V(p[0] + x, 1.2, p[2]), V(p[0], 2.4, p[2] - .6), .04, M('#4a4a50', .7))\n    S.rs.cap(V(p[0], 0, p[2] - .6), V(p[0], 2.4, p[2] - .6), .07, M('#4a4a50', .7))")
q("box(S, (p[0], 1.06, p[2]), (1.2, .04, .4), '#5a301c', .5)", "box(S, (p[0], 1.12, p[2]), (1.2, .03, .4), '#5a301c', .5)")
q("S.rs.ell(V(p[0] - 1 + k * .55 + .1 * math.sin(t * 4 + k), 1.1, p[2])", "S.rs.ell(V(p[0] - 1 + k * .55 + .1 * math.sin(t * 4 + k), 1.15, p[2])")
q("box(S, (2.2, 1.3, -2.3), (1.7, .04, .5), '#e8dcc8', .3)", "box(S, (2.2, 1.3, -2.3), (1.7, .04, .5), '#cfc2ae', .3)")
open('choc_sets.py', 'w').write(s)
print('ok')
