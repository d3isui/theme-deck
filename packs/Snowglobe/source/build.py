"""Snowglobe — the rise and fall of a newspaper magnate, told by everyone except him: deep-focus black and white, banner
headlines and newsprint, a vast unfinished palace on a hill, and the little glass snow globe he dropped at the very end.
Light 'Newsprint' by default (paper and ink), dark 'Palace' (shadowed halls in noir grey)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INKN, PAPERN, GREYN, SNOWN, GLASS = (20, 20, 20), (236, 232, 220), (120, 120, 116), (248, 248, 246), (200, 214, 222)

NEWS = variant('Snowglobe', 'newsprint', 'Newsprint (light)', False,
    win=PAPERN, view=(246, 244, 236), surf=(222, 218, 204), text=INKN, muted=(100, 98, 94),
    accent=(30, 30, 30), selbg=(50, 50, 50), link=(40, 40, 40), visited=(90, 90, 90), pos=(60, 90, 60), neu=(130, 110, 60), neg=(140, 40, 40),
    line=(170, 166, 156), solid='#b4b0a6', title_on=INKN, title_off=(150, 148, 142), shadow=(0, 0, 0), band=(228, 224, 210), ink=INKN)
PAL = variant('Snowglobe', 'palace', 'Palace (dark)', True,
    win=(24, 24, 24), view=(12, 12, 12), surf=(38, 38, 38), text=(228, 228, 224), muted=(136, 136, 132),
    accent=(220, 220, 214), selbg=(70, 70, 70), link=(200, 200, 196), visited=(160, 160, 156), pos=(160, 190, 160), neu=(200, 180, 130), neg=(210, 120, 120),
    line=(0, 0, 0), solid='#1c1c1c', title_on=(240, 240, 236), title_off=(110, 110, 106), shadow=(0, 0, 0), band=(32, 32, 32), ink=(210, 210, 204))
V = (NEWS, PAL)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a newspaper's masthead rule along the foot: a thick and a thin rule, with columns of grey print every 24 px between"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 9
    out = [band_rect(n, bx0, by0, bw, y, 1.6, hexp(P['ink'], a)), band_rect(n, bx0, by0, bw, y + 8, 0.7, hexp(P['ink'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for row, ln in ((0, 20), (2, 16), (4, 19)):
            l, r = base + 2, base + 2 + ln
            l2, r2 = max(x0, l), min(x1, r)
            if r2 - l2 > 1: out.append(rect(l2, y + 2.4 + row, r2 - l2, 1, hexp(P['ink'], 0.5 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """little glass snow globes on black wooden bases; close has a red ribbon on the base"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    out = [circ(cx, cy, 7.2, GLASS if not hov else (230, 240, 246), op * 0.85), f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="7.2" style="fill:none;stroke:{hx(P["ink"])};stroke-width:1;stroke-opacity:{op:.2f}"/>',
           rect(cx - 6, cy + 6, 12, 4, hexp((30, 24, 20), op))]
    if kind == 'close': out.append(rect(cx - 6, cy + 7.2, 12, 1.4, hexp((170, 30, 30), op)))
    out += [circ(cx - 2.6, cy + 1, 0.7, WHITE, op), circ(cx + 2.2, cy - 2, 0.6, WHITE, op), circ(cx + 1, cy + 3, 0.6, WHITE, op)]
    out.append(glyph(kind, cx, cy, 1.7, INKN, op, 1.3))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a thick masthead rule across the top of popups"""
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
    return [rect(x + i0, y + 3, w_ - i0 - i1, 1.6, hexp(P['ink'], 0.85)), rect(x + i0, y + 6, w_ - i0 - i1, 0.6, hexp(P['ink'], 0.7))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.6, hexp(P['ink'], 0.9)), rect(x + i0, y + 4, w_ - i0 - i1, 0.6, hexp(P['ink'], 0.7))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=0, fill=hexp(GREYN, 0.18), extra=pill_extra(side, hexp(P['ink']), 2, 0))
    return None

S = dict(name='Snowglobe', slug='snowglobe', default='newsprint', aliases='light=newsprint dark=palace', variants=V,
         widget=('org.kde.snowglobe.globe', 'Globe', '120,100,440,460'),
         font=('Old Standard TT', 700, 14, 'oldstandard', 'OldStandard-Bold.ttf'),
         wm_font='Old Standard TT,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Deep-focus black and white, banner headlines and newsprint, and a little glass snow globe.',
         deco_desc='A paper title band over a masthead rule with columns of print; snow-globe buttons on black wooden bases',
         lnf_desc='The rise and fall of a newspaper magnate in black and white: headlines, a palace and a snow globe.',
         geo=dict(title_edge=(5, 13), edges=(16, 24), bw=22, spacing=4, rtop=0, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0,
         splash=dict(title='snowglobe', sub='late edition', style='dots', letter=6, weight='Font.Bold', size=60),
         icon_cols=[INKN, GLASS, GREYN, PAPERN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
