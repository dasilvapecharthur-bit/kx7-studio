def window_wall(S, x, z, col='#3a3f7a', w=5, h=5, win=(0, 2.4, 1.1, .9)):
    wx, wy, ww, wh = win
    S.rs.box(V(x, h - (h - (wy + wh)) / 2 + 0, z), V(w, (h - (wy + wh)) / 2, .15), _m(col, .3))     # above
    S.rs.box(V(x, (wy - wh) / 2, z), V(w, (wy - wh) / 2, .15), _m(col, .3))                         # below
    S.rs.box(V(x - (w + ww) / 2 - 0, wy, z), V((w - ww) / 2, wh, .15), _m(col, .3))
    S.rs.box(V(x + (w + ww) / 2, wy, z), V((w - ww) / 2, wh, .15), _m(col, .3))
    for dx, dy, ex, ey in ((0, wh, ww + .1, .08), (0, -wh, ww + .1, .08), (-ww, 0, .08, wh), (ww, 0, .08, wh), (0, 0, .04, wh)):
        S.rs.box(V(x + wx + dx, wy + dy, z + .18), V(ex, ey, .06), _m('#f4ecd8', .3))
CUP = lambda t: dict(armL=(-1.2, .55, 2.3), armR=(-1.2, .55, 2.3), head=(.15, 0, 0), lean=-.08, bob=.03 * math.sin(t * 20))
