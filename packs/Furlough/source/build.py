"""Furlough — a late-90s war picture told quietly: a desaturated grey-green summer of 1944, hedgerows and orchards, a
squad walking a long road inland with a folded letter and one name to find, and an old man at a field of white markers
years later. Light 'Overcast' by default (bleached khaki and grey), dark 'Dusk' (olive drab at evening)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
OLIVE, KHAKI, STEELF, CANVAS, BRASSF = (86, 92, 64), (190, 182, 150), (120, 126, 124), (204, 196, 170), (170, 140, 80)

OVER = variant('Furlough', 'overcast', 'Overcast (light)', False,
    win=(222, 220, 208), view=(236, 234, 224), surf=(206, 204, 190), text=(36, 38, 30), muted=(110, 110, 96),
    accent=(90, 100, 66), selbg=(70, 76, 54), link=(60, 80, 90), visited=(110, 80, 70), pos=(80, 110, 66), neu=(160, 130, 50), neg=(150, 70, 50),
    line=(200, 198, 184), solid='#d8d6c8', title_on=(36, 38, 30), title_off=(150, 150, 136), shadow=(30, 30, 20), band=(212, 210, 196), trim=OLIVE)
DUSKF = variant('Furlough', 'dusk', 'Dusk (dark)', True,
    win=(34, 36, 28), view=(22, 24, 18), surf=(46, 48, 38), text=(222, 220, 204), muted=(140, 140, 120),
    accent=(176, 168, 120), selbg=(80, 84, 60), link=(190, 196, 170), visited=(200, 170, 150), pos=(150, 180, 120), neu=(210, 180, 100), neg=(210, 110, 80),
    line=(0, 0, 0), solid='#22241c', title_on=(226, 224, 208), title_off=(100, 100, 86), shadow=(0, 0, 0), band=(40, 42, 32), trim=KHAKI)
V = (OVER, DUSKF)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a dashed march line along the foot of the band, like a route drawn on a field map, with a small waypoint every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 4
    out = []
    for b in bases:
        out.append(rect(b + 2, yb, 6, 1.2, hexp(P['trim'], 0.8 * a)))
        out.append(rect(b + 16, yb, 6, 1.2, hexp(P['trim'], 0.8 * a)))
        out.append(circ(b + 12, yb + 0.6, 2, None, a, stroke=P['trim'], sw=1, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """olive canvas patches with a stencilled mark; close is a faded red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    col = (140, 70, 56) if kind == 'close' else OLIVE
    if hov: col = mix(col, WHITE, 0.25)
    return (rr(cx - 8, cy - 8, 16, 16, 2.4, col, op) + rr(cx - 6.4, cy - 6.4, 12.8, 12.8, 1.6, None, op, stroke=CANVAS, sw=0.6, sop=op * 0.5)
            + glyph(kind, cx, cy, 2.2, CANVAS, op, 1.6))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 16, y + 12
    return [circ(cx, cy, 5, None, 0.8, stroke=P['trim'], sw=1, sop=0.8), pth(f'M{cx:.2f},{cy - 4:.2f} L{cx + 1.4:.2f},{cy:.2f} L{cx:.2f},{cy + 4:.2f} L{cx - 1.4:.2f},{cy:.2f} Z', fill=P['trim'], op=0.9)]

S = dict(name='Furlough', slug='furlough', default='overcast', aliases='light=overcast dark=dusk', variants=V,
         widget=('org.kde.furlough.field', 'Field', '120,100,460,440'),
         font=('Barlow Condensed', 700, 14, 'barlowcondensed', 'BarlowCondensed-Bold.ttf'),
         wm_font='Barlow Condensed,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A quiet, desaturated summer of 1944: hedgerows, orchards, a long road inland and a folded letter.',
         deco_desc='A bleached khaki title band with a dashed route line and a waypoint every 24 px; olive canvas buttons',
         lnf_desc='A war picture told quietly: grey-green fields, a long road inland and a letter carried home.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('trim', 2, 0.9)]),
         task=focus_task('trim', 'trim', r=2), pop_r=2, panel_r=2,
         splash=dict(title='FURLOUGH', sub='the long road home', style='bar', letter=12, weight='Font.Bold', size=60),
         icon_cols=[OLIVE, KHAKI, STEELF, BRASSF])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
