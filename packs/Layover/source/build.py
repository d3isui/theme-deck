"""Layover — an early-40s wartime romance in a North African port city where everyone is waiting for papers to fly on: a
smoky American café with a piano and a ceiling fan, Moorish arches and tiles, white-washed walls in hard sun, searchlights
sweeping at night and a propeller plane waiting in the fog. Dark 'Café' by default (smoky silver and lamplight gold),
light 'Midday' (white-wash and zellige blue)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
LAMPL, SMOKEL, ZELL, SANDL, FEZ = (232, 190, 110), (170, 168, 162), (40, 90, 150), (226, 210, 180), (170, 40, 40)

CAFE = variant('Layover', 'cafe', 'Café (dark)', True,
    win=(26, 24, 22), view=(16, 15, 14), surf=(38, 36, 33), text=(234, 228, 216), muted=(146, 140, 128),
    accent=LAMPL, selbg=(84, 70, 50), link=(220, 200, 160), visited=(200, 170, 170), pos=(160, 190, 150), neu=LAMPL, neg=(220, 100, 80),
    line=(0, 0, 0), solid='#1a1816', title_on=(240, 234, 222), title_off=(100, 96, 88), shadow=(0, 0, 0), band=(30, 28, 25), arch=SMOKEL)
MID = variant('Layover', 'midday', 'Midday (light)', False,
    win=(244, 240, 230), view=(252, 250, 244), surf=(232, 224, 208), text=(34, 34, 40), muted=(110, 108, 110),
    accent=ZELL, selbg=(40, 70, 120), link=(30, 80, 150), visited=(120, 60, 90), pos=(50, 120, 90), neu=(190, 140, 40), neg=FEZ,
    line=(226, 218, 200), solid='#f0eadc', title_on=(34, 34, 40), title_off=(160, 156, 150), shadow=(40, 40, 50), band=(248, 244, 234), arch=ZELL)
V = (CAFE, MID)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a colonnade of little pointed Moorish arches along the foot of the band, two in every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 1.6, 1.6, hexp(P['arch'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        for dx in (0, 12):
            x = b + dx
            out.append(pth(f'M{x + 1.4:.2f},{yb - 1.6:.2f} L{x + 1.4:.2f},{yb - 5:.2f} Q{x + 1.4:.2f},{yb - 9.4:.2f} {x + 6:.2f},{yb - 11:.2f} Q{x + 10.6:.2f},{yb - 9.4:.2f} {x + 10.6:.2f},{yb - 5:.2f} L{x + 10.6:.2f},{yb - 1.6:.2f}', stroke=P['arch'], sw=1, sop=0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """eight-pointed zellige tile stars; the close star is fez red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = FEZ if kind == 'close' else (ZELL if not P['dark'] else (120, 150, 190))
    if hov: col = mix(col, WHITE, 0.3)
    sq = lambda r, rot: f'<rect x="{cx - r:.2f}" y="{cy - r:.2f}" width="{2 * r:.2f}" height="{2 * r:.2f}" transform="rotate({rot} {cx:.2f} {cy:.2f})" style="fill:{hx(col)};fill-opacity:{op:.2f}"/>'
    return sq(6.2, 0) + sq(6.2, 45) + circ(cx, cy, 4.4, SANDL, op) + glyph(kind, cx, cy, 1.6, (40, 36, 34), op, 1.2)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 16, y + 12
    return [pth(f'M{cx - 5:.2f},{cy + 5:.2f} L{cx - 5:.2f},{cy - 1:.2f} Q{cx - 5:.2f},{cy - 5:.2f} {cx:.2f},{cy - 7:.2f} Q{cx + 5:.2f},{cy - 5:.2f} {cx + 5:.2f},{cy - 1:.2f} L{cx + 5:.2f},{cy + 5:.2f}', stroke=P['arch'], sw=1.2, sop=0.8)]

S = dict(name='Layover', slug='layover', default='cafe', aliases='dark=cafe light=midday', variants=V,
         widget=('org.kde.layover.departures', 'Departures', '120,100,460,440'),
         font=('Satisfy', 400, 16, 'satisfy', 'Satisfy-Regular.ttf'),
         wm_font='Satisfy,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A smoky café with a piano and a ceiling fan in a wartime port city, Moorish arches and a plane waiting in the fog.',
         deco_desc='A smoky title band with a colonnade of little Moorish arches along its foot; zellige-star buttons',
         lnf_desc='An early-40s wartime romance: a smoky café, Moorish arches, searchlights and a plane in the fog.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('arch', 2, 0.9), (LAMPL, 1, 0.8)]),
         task=focus_task('arch', LAMPL, r=6), pop_r=6, panel_r=6,
         splash=dict(title='Layover', sub='waiting on the evening plane', style='dots', letter=1, weight='Font.Normal', size=76),
         icon_cols=[LAMPL, SMOKEL, ZELL, FEZ])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
