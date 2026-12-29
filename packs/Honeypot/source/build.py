"""Honeypot — a 1920s children's book of gentle stories in an English forest, drawn in soft pencil and pale watercolour:
honey pots on a shelf, a little wooden footbridge where you drop sticks on one side and race to the other, a blustery
day, a balloon, a house in a tree and a sandy pit where nothing much happens. Light 'Sketchbook' by default (cream paper,
pencil and watercolour), dark 'Starrywood' (a warm night in the wood)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
HONEYH, POTH, PENCIL, LEAFH, SKYH = (236, 170, 50), (200, 150, 90), (90, 84, 76), (150, 180, 110), (170, 200, 220)

SKETCH = variant('Honeypot', 'sketchbook', 'Sketchbook (light)', False,
    win=(250, 245, 230), view=(254, 251, 242), surf=(240, 232, 212), text=(60, 54, 46), muted=(130, 122, 108),
    accent=(200, 130, 30), selbg=(110, 96, 70), link=(80, 110, 150), visited=(130, 80, 100), pos=(100, 140, 70), neu=(210, 150, 40), neg=(190, 70, 50),
    line=(234, 226, 206), solid='#f6eedc', title_on=(60, 54, 46), title_off=(176, 168, 150), shadow=(80, 70, 50), band=(248, 240, 220), pot=POTH)
STARRY = variant('Honeypot', 'starrywood', 'Starrywood (dark)', True,
    win=(30, 34, 30), view=(20, 23, 20), surf=(42, 48, 42), text=(240, 232, 212), muted=(156, 156, 136),
    accent=HONEYH, selbg=(90, 74, 40), link=(200, 210, 180), visited=(210, 180, 190), pos=(170, 200, 140), neu=HONEYH, neg=(230, 120, 90),
    line=(0, 0, 0), solid='#1c201c', title_on=(244, 236, 216), title_off=(104, 108, 96), shadow=(0, 0, 0), band=(36, 40, 34), pot=(200, 160, 100))
V = (SKETCH, STARRY)

def pot(cx, yb, col, op, s=1.0):
    return (pth(f'M{cx - 4 * s:.2f},{yb - 7 * s:.2f} Q{cx - 5.4 * s:.2f},{yb - 3 * s:.2f} {cx - 3.4 * s:.2f},{yb:.2f} L{cx + 3.4 * s:.2f},{yb:.2f} Q{cx + 5.4 * s:.2f},{yb - 3 * s:.2f} {cx + 4 * s:.2f},{yb - 7 * s:.2f} Z', fill=col, op=op, stroke=PENCIL, sw=0.5, sop=op * 0.6)
            + rect(cx - 4.4 * s, yb - 8.4 * s, 8.8 * s, 1.6 * s, hexp(mix(col, (0, 0, 0), 0.2), op)) + rect(cx - 2 * s, yb - 5 * s, 4 * s, 2 * s, hexp((250, 246, 236), op * 0.85)))

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a pencil-line shelf along the foot of the band with a little honey pot on it every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 2
    out = [band_rect(n, bx0, by0, bw, yb, 0.8, hexp(PENCIL, 0.6 * a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases: out.append(pot(b + 12, yb, P['pot'], 0.95 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round watercolour blots with a pencil ring: leaf green, sky blue, and honey for close"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = HONEYH if kind == 'close' else (LEAFH if kind == 'minimize' else SKYH)
    if hov: col = mix(col, WHITE, 0.25)
    return (circ(cx + 0.6, cy + 0.4, 7.6, col, op * 0.55) + circ(cx, cy, 7, col, op * 0.85) + circ(cx - 0.3, cy - 0.2, 7.2, None, op, stroke=PENCIL, sw=0.6, sop=op * 0.7)
            + glyph(kind, cx, cy, 2, PENCIL, op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    return [pot(x + w_ - 10, y + 13, P['pot'], 0.85, 0.8)] if n == 'topright' else []

S = dict(name='Honeypot', slug='honeypot', default='sketchbook', aliases='light=sketchbook dark=starrywood', variants=V,
         widget=('org.kde.honeypot.footbridge', 'Footbridge', '120,100,460,440'),
         font=('Short Stack', 400, 13, 'shortstack', 'ShortStack-Regular.ttf'),
         wm_font='Short Stack,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Soft pencil and pale watercolour in an English forest: honey pots, a little footbridge and a blustery day.',
         deco_desc='A cream title band with a pencil shelf along its foot and a little honey pot every 24 px; watercolour-blot buttons',
         lnf_desc='A 1920s children\'s book of the forest: pencil and watercolour, honey pots and sticks raced under a bridge.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=10, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(HONEYH, 2, 0.8), (PENCIL, 1, 0.4)]),
         task=focus_task(HONEYH, PENCIL, r=10), pop_r=10, panel_r=10,
         splash=dict(title='honeypot', sub='nothing much to do today, which is nice', style='dots', letter=1, weight='Font.Normal', size=56),
         icon_cols=[HONEYH, POTH, LEAFH, SKYH])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
