"""Carousel — a 1951 novel of a restless teenager's three days loose in New York just before Christmas: a red hunting cap
worn backwards, cold hotel rooms, jazz bars, the ducks on the frozen pond in the park and where they go in winter, a museum of
natural history that never changes, and a carousel turning in the rain. Light 'Redcap' by default (cream and hunting-cap
red), dark 'Rainpark' (wet night in the park, carousel lights)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CAPRED, CREAMC, GOLDC, POND, FIR = (200, 40, 40), (244, 236, 216), (210, 170, 80), (100, 130, 150), (50, 80, 60)

REDCAP = variant('Carousel', 'redcap', 'Redcap (light)', False,
    win=(244, 238, 224), view=(250, 247, 238), surf=(232, 222, 202), text=(36, 30, 26), muted=(120, 108, 94),
    accent=CAPRED, selbg=(120, 40, 36), link=(50, 90, 130), visited=(110, 60, 90), pos=(70, 120, 70), neu=(190, 140, 40), neg=CAPRED,
    line=(230, 220, 200), solid='#f0e8d6', title_on=(36, 30, 26), title_off=(170, 158, 142), shadow=(60, 40, 30), band=(242, 232, 212), scal=CAPRED)
RAINP = variant('Carousel', 'rainpark', 'Rainpark (dark)', True,
    win=(24, 26, 32), view=(14, 15, 19), surf=(34, 37, 45), text=(236, 232, 222), muted=(140, 140, 146),
    accent=(240, 90, 80), selbg=(110, 36, 34), link=(190, 200, 220), visited=(210, 170, 190), pos=(150, 200, 150), neu=GOLDC, neg=(240, 90, 80),
    line=(0, 0, 0), solid='#16181e', title_on=(240, 236, 228), title_off=(96, 98, 106), shadow=(0, 0, 0), band=(30, 32, 40), scal=(200, 50, 46))
V = (REDCAP, RAINP)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the scalloped edge of a carousel canopy along the foot of the band, a little bulb in every scallop"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.35
    yb = by0 + TT - 8
    out = [band_rect(n, bx0, by0, bw, yb - 2, 2, hexp(P['scal'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} A6,5 0 0,0 {b + 12:.2f},{yb:.2f} Z', fill=P['scal'], op=a))
        out.append(circ(b + 6, yb + 2.6, 1, GOLDC, a))
    return out

def btn(P, kind, st, bw, bh):
    """striped canopy tops seen from above: red and cream segments round a gold finial; close is all red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    seg = ''
    for k in range(8):
        col = CAPRED if (k % 2 == 0 or kind == 'close') else CREAMC
        if hov: col = mix(col, WHITE, 0.25)
        a0, a1 = k * math.pi / 4, (k + 1) * math.pi / 4
        seg += pth(f'M{cx:.2f},{cy:.2f} L{cx + 8 * math.cos(a0):.2f},{cy + 8 * math.sin(a0):.2f} A8,8 0 0,1 {cx + 8 * math.cos(a1):.2f},{cy + 8 * math.sin(a1):.2f} Z', fill=col, op=op)
    return seg + circ(cx, cy, 8, None, op, stroke=CAPRED, sw=1, sop=op) + circ(cx, cy, 3.6, GOLDC, op) + glyph(kind, cx, cy, 1.6, (60, 30, 20), op, 1.2)

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 14 + k * 4, y + 9, 1, GOLDC, 0.9) for k in range(3)] if n == 'topright' else []

S = dict(name='Carousel', slug='carousel', default='redcap', aliases='light=redcap dark=rainpark', variants=V,
         widget=('org.kde.carousel.roundabout', 'Roundabout', '120,100,460,440'),
         font=('Rokkitt', 600, 15, 'rokkitt', 'Rokkitt[wght].ttf'),
         wm_font='Rokkitt,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A red hunting cap in a cold New York December, ducks on a frozen pond and a carousel turning in the rain.',
         deco_desc='A cream title band with the scalloped edge of a carousel canopy along its foot, a bulb in every scallop; canopy-top buttons',
         lnf_desc='A 1951 novel of three restless days in New York: hunting-cap red, a frozen pond and a carousel in the rain.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('scal', 2, 0.95), (GOLDC, 1, 0.8)]),
         task=focus_task('scal', GOLDC, r=4), pop_r=4, panel_r=4,
         splash=dict(title='carousel', sub='round and round in the rain', style='bar', letter=6, weight='Font.DemiBold', size=64),
         icon_cols=[CAPRED, CREAMC, GOLDC, POND])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
