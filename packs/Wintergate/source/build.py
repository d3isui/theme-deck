"""Wintergate — a 1950 children's fantasy: four children step through a heavy wardrobe of fur coats in an old country
house and come out into a snowbound wood held in an endless winter, a lone iron lamp burning among
the trees, sledge bells, stone statues in a courtyard and the thaw coming at last. Light 'Frost' by default (snow white,
pine and lamp gold), dark 'Nightwood' (snow under a blue night)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PINEW, LAMPW, SNOWWG, WALNUT, BERRY = (50, 84, 70), (250, 200, 110), (244, 248, 252), (90, 56, 34), (190, 40, 50)

FROST = variant('Wintergate', 'frost', 'Frost (light)', False,
    win=(236, 240, 244), view=(248, 250, 252), surf=(222, 228, 234), text=(30, 40, 44), muted=(104, 118, 126),
    accent=(50, 100, 84), selbg=(50, 80, 70), link=(50, 90, 130), visited=(120, 70, 90), pos=(60, 120, 80), neu=(190, 140, 40), neg=BERRY,
    line=(214, 222, 230), solid='#e8eef2', title_on=(30, 40, 44), title_off=(150, 162, 170), shadow=(20, 40, 50), band=(242, 246, 250), tree=PINEW)
NW = variant('Wintergate', 'nightwood', 'Nightwood (dark)', True,
    win=(18, 24, 38), view=(10, 14, 24), surf=(28, 36, 54), text=(230, 236, 244), muted=(130, 146, 170),
    accent=LAMPW, selbg=(60, 70, 100), link=(190, 210, 240), visited=(210, 180, 200), pos=(150, 210, 170), neu=LAMPW, neg=(240, 110, 110),
    line=(0, 0, 0), solid='#10162a', title_on=(236, 242, 250), title_off=(86, 98, 126), shadow=(0, 0, 0), band=(22, 30, 48), tree=(60, 90, 90))
V = (FROST, NW)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a line of small snow-laden fir trees along the foot of the band, two to every 24 px, on a drift of snow"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 2
    out = [band_rect(n, bx0, by0, bw, yb, 2, hexp(SNOWWG if P['dark'] else (220, 230, 240), a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        for dx, h in ((7, 11), (18, 8)):
            x = b + dx
            out.append(pth(f'M{x:.2f},{yb - h:.2f} L{x + h * 0.4:.2f},{yb:.2f} L{x - h * 0.4:.2f},{yb:.2f} Z', fill=P['tree'], op=a))
            out.append(pth(f'M{x:.2f},{yb - h:.2f} L{x + h * 0.18:.2f},{yb - h * 0.55:.2f} L{x - h * 0.18:.2f},{yb - h * 0.55:.2f} Z', fill=SNOWWG, op=0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round brass wardrobe knobs set in walnut; close has a red berry centre"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    brass = (240, 200, 110) if hov else (210, 170, 90)
    return (circ(cx, cy, 8.6, WALNUT, op) + circ(cx, cy, 6.2, mix(brass, (0, 0, 0), 0.25), op) + circ(cx - 0.4, cy - 0.6, 5.4, brass, op)
            + (circ(cx, cy, 2.6, BERRY, op) if kind == 'close' else '') + glyph(kind, cx, cy, 1.8, (60, 40, 20) if kind != 'close' else WHITE, op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 12, y + 10
    return [circ(cx, cy, 4, LAMPW, 0.25), circ(cx, cy, 2, LAMPW, 0.95)]

S = dict(name='Wintergate', slug='wintergate', default='frost', aliases='light=frost dark=nightwood', variants=V,
         widget=('org.kde.wintergate.wardrobe', 'Wardrobe', '120,100,460,440'),
         font=('Prata', 400, 15, 'prata', 'Prata-Regular.ttf'),
         wm_font='Prata,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Through a wardrobe of fur coats into a snowbound wood: a lone iron lamp among the firs, sledge bells and a thaw.',
         deco_desc='A snow-white title band with small snow-laden firs along its foot on a drift; brass wardrobe-knob buttons',
         lnf_desc='A children\'s fantasy of a wardrobe that opens onto a snowbound wood and a lone lamp among the trees.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('tree', 2, 0.9), (LAMPW, 1, 0.8)]),
         task=focus_task('tree', BERRY, r=4), pop_r=4, panel_r=4,
         splash=dict(title='Wintergate', sub='mind the coats on the way through', style='dots', letter=3, weight='Font.Normal', size=66),
         icon_cols=[PINEW, LAMPW, SNOWWG, WALNUT])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
