"""Wingbell — a 1940s small-town Christmas picture: snow falling on a main street of lit shop windows, a footbridge over a
cold river, a little savings office with its ledgers, a tree hung with small bells and a crowd of neighbours pouring in at
the end. Dark 'Snowfall' by default (night blue with warm gold windows), light 'Evergreen' (cream card, pine and holly)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BELLG, PINE, HOLLY, SNOWW, WINDOW = (228, 186, 90), (40, 90, 60), (180, 36, 44), (240, 244, 250), (255, 206, 120)

SNOWF = variant('Wingbell', 'snowfall', 'Snowfall (dark)', True,
    win=(20, 26, 44), view=(12, 16, 30), surf=(30, 38, 60), text=(240, 236, 226), muted=(150, 156, 176),
    accent=BELLG, selbg=(80, 66, 40), link=(200, 216, 240), visited=(220, 170, 190), pos=(140, 200, 150), neu=(240, 200, 100), neg=(240, 100, 100),
    line=(0, 0, 0), solid='#141a2c', title_on=(248, 240, 222), title_off=(100, 106, 130), shadow=(0, 0, 0), band=(24, 30, 52), rope=(60, 110, 80))
EVER = variant('Wingbell', 'evergreen', 'Evergreen (light)', False,
    win=(246, 240, 226), view=(252, 248, 238), surf=(236, 226, 206), text=(36, 40, 32), muted=(116, 110, 96),
    accent=HOLLY, selbg=(40, 80, 54), link=(40, 90, 60), visited=(130, 60, 80), pos=PINE, neu=(180, 130, 30), neg=HOLLY,
    line=(222, 210, 186), solid='#f4ecdc', title_on=(36, 40, 32), title_off=(170, 160, 140), shadow=(50, 40, 20), band=(242, 234, 216), rope=PINE)
V = (SNOWF, EVER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a pine garland draped along the foot of the band, a tiny gold bell hanging from each 24 px swag"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT - 7
    out = []
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        if base < x0 or base + 24 > x1: continue
        out.append(pth(f'M{base:.2f},{yb:.2f} Q{base + 12:.2f},{yb + 6:.2f} {base + 24:.2f},{yb:.2f}', stroke=P['rope'], sw=2.2, sop=a))
        out.append(circ(base, yb, 1.3, HOLLY, a))
        cx = base + 12
        out.append(pth(f'M{cx - 2.4:.2f},{yb + 6.6:.2f} Q{cx - 2.2:.2f},{yb + 2.6:.2f} {cx:.2f},{yb + 2.4:.2f} Q{cx + 2.2:.2f},{yb + 2.6:.2f} {cx + 2.4:.2f},{yb + 6.6:.2f} Z', fill=BELLG, op=a))
        out.append(circ(cx, yb + 7, 0.7, mix(BELLG, (0, 0, 0), 0.4), a))
    return out

def btn(P, kind, st, bw, bh):
    """small gold bells; close has a holly-red bow on top"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    gold = mix(BELLG, WHITE, 0.3) if hov else BELLG
    rot = 12 if hov else 0
    bell = (f'M{cx - 7.6:.2f},{cy + 5.4:.2f} Q{cx - 6.6:.2f},{cy + 3.8:.2f} {cx - 6:.2f},{cy - 0.6:.2f} Q{cx - 5.4:.2f},{cy - 7.4:.2f} {cx:.2f},{cy - 7.6:.2f} '
            f'Q{cx + 5.4:.2f},{cy - 7.4:.2f} {cx + 6:.2f},{cy - 0.6:.2f} Q{cx + 6.6:.2f},{cy + 3.8:.2f} {cx + 7.6:.2f},{cy + 5.4:.2f} Z')
    out = [f'<g transform="rotate({rot} {cx:.2f} {cy - 8:.2f})">', pth(bell, fill=gold, op=op, stroke=mix(BELLG, (0, 0, 0), 0.35), sw=0.8, sop=op),
           circ(cx, cy + 6.4, 1.6, mix(BELLG, (0, 0, 0), 0.4), op), pth(f'M{cx - 3:.2f},{cy - 4:.2f} Q{cx - 3.6:.2f},{cy:.2f} {cx - 4:.2f},{cy + 3:.2f}', stroke=WHITE, sw=1, sop=op * 0.5),
           glyph(kind, cx, cy, 1.8, (70, 50, 20), op, 1.3), '</g>']
    if kind == 'close':
        out.insert(1, pth(f'M{cx:.2f},{cy - 8:.2f} L{cx - 5:.2f},{cy - 11:.2f} L{cx - 4.6:.2f},{cy - 6.4:.2f} Z M{cx:.2f},{cy - 8:.2f} L{cx + 5:.2f},{cy - 11:.2f} L{cx + 4.6:.2f},{cy - 6.4:.2f} Z', fill=HOLLY, op=op))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 16, y + 12
    return [circ(cx - 3, cy, 3, HOLLY, 0.9), circ(cx + 2, cy + 1, 3, HOLLY, 0.9), circ(cx, cy - 4, 3, HOLLY, 0.9)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(P['rope'], 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(BELLG, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=6, fill=hexp(BELLG, 0.16), extra=pill_extra(side, hexp(HOLLY), 3, 2))
    return None

S = dict(name='Wingbell', slug='wingbell', default='snowfall', aliases='dark=snowfall light=evergreen', variants=V,
         widget=('org.kde.wingbell.mainstreet', 'Mainstreet', '120,100,460,440'),
         font=('Mountains of Christmas', 700, 15, 'mountainsxmas', 'MountainsofChristmas-Bold.ttf'),
         wm_font='Mountains of Christmas,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Snow on a small-town main street of lit windows, a tree hung with little bells and neighbours pouring in.',
         deco_desc='A night-blue title band with a pine garland swagged along its foot and a gold bell in every swag; bell buttons',
         lnf_desc='A 1940s small-town Christmas: snowfall, warm windows, a footbridge and a tree full of little bells.',
         geo=dict(title_edge=(5, 14), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=6, panel_r=6,
         splash=dict(title='Wingbell', sub='every window lit tonight', style='dots', letter=2, weight='Font.Bold', size=68),
         icon_cols=[BELLG, PINE, HOLLY, WINDOW])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
