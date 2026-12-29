"""Samovar — an 1869 epic of Russian families through the Napoleonic wars: candlelit St Petersburg ballrooms, a first
waltz, country estates among birch woods, a hunt in autumn, a wounded prince staring up at an endless sky, a city burning
and a long frozen retreat — and tea from the samovar through all of it. Light 'Ballroom' by default (white and gold with a
pale blue), dark 'Twelve' (the winter of 1812: snow, birch and lamplight)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GILT, ICEB, BIRCH, BRASSS, LACQ = (200, 160, 70), (170, 196, 220), (236, 234, 226), (196, 150, 70), (170, 30, 30)

BALL = variant('Samovar', 'ballroom', 'Ballroom (light)', False,
    win=(244, 244, 240), view=(250, 250, 248), surf=(230, 232, 228), text=(30, 34, 46), muted=(104, 110, 124),
    accent=(150, 110, 40), selbg=(60, 80, 110), link=(50, 80, 140), visited=(120, 70, 100), pos=(70, 120, 80), neu=(190, 140, 40), neg=LACQ,
    line=(226, 228, 222), solid='#eef0ee', title_on=(30, 34, 46), title_off=(150, 156, 168), shadow=(30, 40, 60), band=(236, 240, 244), trunk=(196, 190, 176), mark=(40, 40, 40))
TWELVE = variant('Samovar', 'twelve', 'Twelve (dark)', True,
    win=(22, 26, 34), view=(13, 15, 20), surf=(32, 37, 48), text=(232, 234, 238), muted=(136, 144, 160),
    accent=GILT, selbg=(70, 60, 40), link=(190, 206, 230), visited=(210, 180, 200), pos=(150, 200, 170), neu=GILT, neg=(240, 100, 90),
    line=(0, 0, 0), solid='#141820', title_on=(238, 240, 244), title_off=(90, 96, 112), shadow=(0, 0, 0), band=(26, 31, 41), trunk=(210, 210, 204), mark=(20, 20, 24))
V = (BALL, TWELVE)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a stand of slender birch trunks along the foot of the band, white with dark marks, three to every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        for dx, h in ((4, 11), (12, 8), (19, 12)):
            out.append(rect(b + dx, yb - h, 2, h, hexp(P['trunk'], a)))
            out.append(rect(b + dx, yb - h * 0.7, 2, 0.8, hexp(P['mark'], 0.8 * a))); out.append(rect(b + dx, yb - h * 0.35, 1.2, 0.8, hexp(P['mark'], 0.8 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """lacquered roundels like a painted box lid: red ground, gold rim, a small gold flourish; close is black lacquer"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    ground = (24, 20, 20) if kind == 'close' else LACQ
    if hov: ground = mix(ground, WHITE, 0.2)
    return (circ(cx, cy, 8.2, GILT, op) + circ(cx, cy, 7, ground, op)
            + pth(f'M{cx - 4:.2f},{cy + 4:.2f} Q{cx - 5:.2f},{cy:.2f} {cx - 2:.2f},{cy - 2:.2f}', stroke=GILT, sw=0.6, sop=op * 0.8) + glyph(kind, cx, cy, 2, (250, 236, 200), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 16 + k * 4, y + 4, 1.6, 10 - k * 2, hexp(P['trunk'], 0.9)) for k in range(3)] if n == 'topright' else []

S = dict(name='Samovar', slug='samovar', default='ballroom', aliases='light=ballroom dark=twelve', variants=V,
         widget=('org.kde.samovar.teaglass', 'Teaglass', '120,100,460,440'),
         font=('Oranienbaum', 400, 16, 'oranienbaum', 'Oranienbaum-Regular.ttf'),
         wm_font='Oranienbaum,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Candlelit St Petersburg ballrooms, a first waltz, birch woods on a country estate and tea from the samovar.',
         deco_desc='A white-and-gold title band with slender birch trunks along its foot; red-lacquer roundel buttons with gold rims',
         lnf_desc='An 1869 Russian epic of families, ballrooms and war: white and gold, birch woods and the winter of 1812.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(GILT, 2, 0.9), (ICEB, 1, 0.8)]),
         task=focus_task(GILT, LACQ, r=4), pop_r=4, panel_r=4,
         splash=dict(title='Samovar', sub='the tea is still hot', style='dots', letter=3, weight='Font.Normal', size=72),
         icon_cols=[GILT, ICEB, BIRCH, LACQ])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
