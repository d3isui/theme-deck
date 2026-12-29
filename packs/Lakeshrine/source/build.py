"""Lakeshrine — a 90s countryside sci-fi comedy mood: a sleepy family shrine at the top of a long flight of stone steps
above a calm lake, cherry trees, a vegetable garden and farm fields, summer cicadas, and a sky that keeps dropping
starships and princesses from distant worlds into the household. Light 'Hillside' by default (summer greens, shrine
red and lake blue), dark 'Starlake' (the lake under a crowded violet night sky)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SHRINE, LEAFL, LAKE, PETAL, CARROT = (200, 56, 44), (110, 170, 70), (70, 140, 190), (246, 190, 204), (240, 130, 40)

HILL = variant('Lakeshrine', 'hillside', 'Hillside (light)', False,
    win=(244, 244, 232), view=(252, 252, 244), surf=(228, 232, 212), text=(36, 44, 30), muted=(110, 120, 96),
    accent=SHRINE, selbg=(150, 50, 40), link=(40, 100, 160), visited=(130, 70, 110), pos=(70, 140, 50), neu=(210, 150, 30), neg=(190, 50, 40),
    line=(226, 230, 210), solid='#eef0e0', title_on=(36, 44, 30), title_off=(160, 168, 146), shadow=(40, 60, 30), band=(236, 240, 222), leaf=(80, 150, 50), root=CARROT)
STAR = variant('Lakeshrine', 'starlake', 'Starlake (dark)', True,
    win=(22, 20, 40), view=(13, 12, 26), surf=(34, 31, 58), text=(236, 232, 248), muted=(150, 144, 180),
    accent=PETAL, selbg=(90, 50, 100), link=(150, 200, 240), visited=(220, 180, 220), pos=(150, 210, 140), neu=(240, 200, 100), neg=(240, 100, 100),
    line=(0, 0, 0), solid='#161428', title_on=(240, 236, 250), title_off=(104, 98, 136), shadow=(0, 0, 0), band=(28, 26, 50), leaf=(110, 170, 90), root=(230, 120, 50))
V = (HILL, STAR)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a garden row along the foot of the band: a carrot top poking up out of the soil every 24 px, three leaves each"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 1.5
    out = []
    for b in bases:
        cx = b + 12
        out.append(pth(f'M{cx - 3:.2f},{yb:.2f} L{cx + 3:.2f},{yb:.2f} L{cx:.2f},{yb - 3.6:.2f} Z', fill=P['root'], op=a))
        for dx, h in ((-3, 6), (0, 8.5), (3, 6)):
            out.append(pth(f'M{cx:.2f},{yb - 3:.2f} Q{cx + dx * 0.4:.2f},{yb - h * 0.6:.2f} {cx + dx:.2f},{yb - 3 - h:.2f}', stroke=P['leaf'], sw=1.1, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """round brass shrine bells with a slit and a red cord; close is a lacquer-red bell"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    col = SHRINE if kind == 'close' else (214, 172, 70)
    if hov: col = mix(col, WHITE, 0.3)
    return (pth(f'M{cx:.2f},{cy - 10:.2f} L{cx:.2f},{cy - 7:.2f}', stroke=SHRINE, sw=1.4, sop=op) + circ(cx, cy, 7, col, op)
            + pth(f'M{cx - 4:.2f},{cy + 2.6:.2f} L{cx + 4:.2f},{cy + 2.6:.2f}', stroke=mix(col, (0, 0, 0), 0.45), sw=1.2, sop=op)
            + circ(cx - 2.4, cy - 2.6, 1.4, WHITE, op * 0.5) + glyph(kind, cx, cy - 1, 1.5, (40, 24, 10), op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 9, 3.2, PETAL, 0.9), circ(x + w_ - 10, y + 9, 1, (250, 230, 120), 0.9)] if n == 'topright' else []

S = dict(name='Lakeshrine', slug='lakeshrine', default='hillside', aliases='light=hillside dark=starlake', variants=V,
         widget=('org.kde.lakeshrine.garden', 'Garden', '120,100,460,440'),
         font=('Kalam', 400, 15, 'kalam', 'Kalam-Regular.ttf'),
         wm_font='Kalam,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A sleepy countryside shrine above a calm lake: stone steps, cherry trees, a vegetable garden and a sky full of visitors.',
         deco_desc='A pale summer title band with a garden row along its foot, a carrot top poking up every 24 px; brass shrine-bell buttons',
         lnf_desc='A 90s countryside sci-fi comedy mood: a hilltop shrine, a calm lake, a vegetable garden and falling stars.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=8, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(SHRINE, 2, 0.9), ('leaf', 1, 0.85)]),
         task=focus_task(SHRINE, 'leaf', r=8), pop_r=8, panel_r=8,
         splash=dict(title='lakeshrine', sub='another visitor fell out of the sky today', style='dots', letter=2, weight='Font.Normal', size=66),
         icon_cols=[SHRINE, LEAFL, LAKE, PETAL])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
