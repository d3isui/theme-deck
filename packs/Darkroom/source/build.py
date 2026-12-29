"""Darkroom — an early-2000s Brazilian crime saga told by a young photographer: a sun-blasted hillside of stacked,
brightly painted houses, saturated 70s colour, football in a dusty street, a chicken making a run for it, and photographs
coming up in a red-lit darkroom. Light 'Sunburnt' by default (hot yellow-orange), dark 'Safelight' (darkroom red)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SUND, TERRA, TURQ, LIME, SAFE = (246, 196, 60), (206, 96, 50), (40, 170, 170), (150, 190, 60), (190, 30, 24)
HOUSES = ((0, 7, 8, TERRA), (8, 10, 7, TURQ), (15, 6, 9, (236, 120, 150)))

SUNB = variant('Darkroom', 'sunburnt', 'Sunburnt (light)', False,
    win=(248, 232, 196), view=(252, 244, 222), surf=(238, 214, 168), text=(52, 30, 14), muted=(140, 100, 60),
    accent=TERRA, selbg=(160, 70, 30), link=(30, 120, 130), visited=(150, 60, 100), pos=(90, 130, 40), neu=(200, 140, 20), neg=(190, 50, 30),
    line=(230, 206, 160), solid='#f4e0b2', title_on=(52, 30, 14), title_off=(176, 146, 104), shadow=(90, 50, 10), band=(250, 218, 130), roof=(120, 60, 30))
SAFEV = variant('Darkroom', 'safelight', 'Safelight (dark)', True,
    win=(28, 10, 8), view=(16, 4, 4), surf=(42, 16, 12), text=(250, 210, 196), muted=(176, 110, 96),
    accent=(240, 70, 50), selbg=(120, 24, 18), link=(250, 160, 130), visited=(230, 150, 170), pos=(200, 200, 120), neu=(250, 190, 90), neg=(255, 90, 70),
    line=(0, 0, 0), solid='#1c0806', title_on=(255, 214, 200), title_off=(130, 70, 60), shadow=(0, 0, 0), band=(40, 12, 10), roof=(20, 6, 4))
V = (SUNB, SAFEV)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a hillside of little stacked painted houses along the foot of the band, each with a dark window"""
    nn, x0, x1, bases = cells(n, bx0, bw, 24)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        for dx, w, h, col in HOUSES:
            c = col if not P['dark'] else mix(col, SAFE, 0.6)
            out.append(rect(b + dx, yb - h, w, h, hexp(c, 0.95 * a)))
            out.append(rect(b + dx, yb - h - 1, w, 1, hexp(P['roof'], a)))
            out.append(rect(b + dx + w / 2 - 1, yb - h + 2, 2, 2, hexp(P['roof'], 0.8 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """camera lenses: a black barrel with a glass eye; close has a red glint"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    glass = (220, 60, 40) if kind == 'close' else (60, 120, 140)
    if hov: glass = mix(glass, WHITE, 0.3)
    return (circ(cx, cy, 8.6, (24, 22, 20), op) + circ(cx, cy, 6.8, None, op, stroke=(120, 116, 110), sw=0.8, sop=op) + circ(cx, cy, 5, glass, op)
            + circ(cx - 1.8, cy - 1.8, 1.4, WHITE, op * 0.6) + glyph(kind, cx, cy, 1.6, (250, 246, 236), op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topleft': return []
    return [rect(x + 8 + k * 7, y + 5, 4, 3, hexp(P['muted'], 0.7)) for k in range(4)]

S = dict(name='Darkroom', slug='darkroom', default='sunburnt', aliases='light=sunburnt dark=safelight', variants=V,
         widget=('org.kde.darkroom.contact', 'Contact', '120,100,460,440'),
         font=('Chivo', 700, 14, 'chivo', 'Chivo[wght].ttf'),
         wm_font='Chivo,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A sun-blasted hillside of stacked painted houses in saturated 70s colour, and photographs coming up in red light.',
         deco_desc='A sun-yellow title band with a hillside of little painted houses along its foot; camera-lens buttons',
         lnf_desc='A Brazilian crime saga told by a young photographer: painted hillside houses, hot sun and a red-lit darkroom.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(TERRA, 2, 0.95), (TURQ, 1, 0.9)]),
         task=focus_task(TERRA, TURQ, r=4), pop_r=4, panel_r=4,
         splash=dict(title='darkroom', sub='one more roll before dark', style='blocks', letter=4, weight='Font.Bold', size=62),
         icon_cols=[SUND, TERRA, TURQ, SAFE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
