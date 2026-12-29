"""Hilltop — a sunny sixteen-bit island of round green hills, dotted paths between levels, berry bushes, puffy clouds and
chunky outlined sprites on a sky-blue backdrop. Light 'Island' by default; dark 'Starlight' is the same island at night,
under a sky of twinkling stars."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GRASS, DIRT, SKYB, BERRY_R, BERRY_B, BERRY_P, SUN = (80, 190, 70), (200, 130, 60), (110, 190, 250), (230, 50, 50), (60, 110, 230), (230, 100, 190), (250, 210, 50)

ISLAND = variant('Hilltop', 'island', 'Island (light)', False,
    win=(234, 246, 252), view=(250, 253, 255), surf=(214, 236, 248), text=(24, 30, 40), muted=(96, 110, 126),
    accent=(30, 130, 220), selbg=(40, 150, 70), link=(30, 100, 200), visited=(160, 60, 160), pos=(40, 150, 50), neu=(200, 140, 20), neg=(210, 40, 40),
    line=(170, 196, 214), solid='#6ebefa', title_on=(24, 30, 40), title_off=(150, 166, 180), shadow=(20, 60, 100), band=(206, 234, 250), outline=(24, 30, 40))
STAR = variant('Hilltop', 'starlight', 'Starlight (dark)', True,
    win=(20, 26, 52), view=(12, 16, 36), surf=(30, 38, 72), text=(236, 240, 255), muted=(150, 160, 200),
    accent=SUN, selbg=(50, 110, 60), link=(130, 190, 255), visited=(230, 150, 220), pos=(120, 220, 110), neu=SUN, neg=(250, 90, 90),
    line=(0, 0, 0), solid='#182044', title_on=(240, 244, 255), title_off=(110, 120, 160), shadow=(0, 0, 12), band=(26, 34, 66), outline=(6, 8, 18))
V = (ISLAND, STAR)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of grassy ground along the foot: a dirt band under a scalloped grass edge, one bump every 12 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 7
    out = [band_rect(n, bx0, by0, bw, y + 3, 4, hexp(DIRT, a)), band_rect(n, bx0, by0, bw, y + 1, 2.5, hexp(GRASS, a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        if base < x0 or base + 12 > x1: continue
        out.append(pth(f'M{base:.2f},{y + 1.5:.2f} Q{base + 6:.2f},{y - 3:.2f} {base + 12:.2f},{y + 1.5:.2f} Z', fill=GRASS, op=a))
        if int(round((base - origin) / 12)) % 2 == 0:
            out.append(circ(base + 6, y + 5, 0.9, mix(DIRT, (0, 0, 0), 0.3), a))
    return out

def btn(P, kind, st, bw, bh):
    """berries with a leaf, outlined like a sprite: blue minimises, pink maximises, red closes"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    col = {'close': BERRY_R, 'maximize': BERRY_P, 'restore': BERRY_P, 'minimize': BERRY_B}.get(kind, GRASS)
    if hov: col = mix(col, WHITE, 0.25)
    dy = 0.8 if prs else 0
    out = [pth(f'M{cx:.2f},{cy - 6.5 + dy:.2f} Q{cx + 5:.2f},{cy - 12 + dy:.2f} {cx + 6:.2f},{cy - 9 + dy:.2f} Q{cx + 3:.2f},{cy - 6 + dy:.2f} {cx:.2f},{cy - 6.5 + dy:.2f} Z', fill=GRASS, op=op),
           circ(cx, cy + dy, 7.6, P['outline'], op), circ(cx, cy + dy, 6.2, col, op), circ(cx - 2.2, cy - 2.2 + dy, 1.8, WHITE, op * 0.85)]
    out.append(glyph(kind, cx, cy + 0.6 + dy, 1.9, (255, 255, 255), op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a little puffy cloud at the top-right of popups"""
    if n != 'topright': return []
    cx, cy = x + w_ - 24, y + 12
    col = (255, 255, 255) if not P['dark'] else (60, 70, 120)
    return [circ(cx - 6, cy + 1, 4.4, col, 0.95), circ(cx, cy - 2, 5.6, col, 0.95), circ(cx + 6, cy + 1, 4.4, col, 0.95), rect(cx - 10, cy + 1, 20, 4.4, hexp(col, 0.95))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(GRASS, 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 2, hexp(DIRT, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=8, fill=hexp(SUN, 0.22), extra=pill_extra(side, hexp(GRASS), 4, 4))
    return None

S = dict(name='Hilltop', slug='hilltop', default='island', aliases='light=island dark=starlight', variants=V,
         widget=('org.kde.hilltop.map', 'Map', '120,100,460,420'),
         font=('DynaPuff', 600, 14, 'dynapuff', 'DynaPuff[wdth,wght].ttf'),
         wm_font='DynaPuff,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Round green hills, dotted paths, berry bushes, puffy clouds and chunky outlined sprites.',
         deco_desc='A sky-blue title band standing on a strip of grassy ground; berry buttons with a leaf, outlined like sprites',
         lnf_desc='A sunny sixteen-bit island of round hills, dotted paths, berries and puffy clouds.',
         geo=dict(title_edge=(5, 13), edges=(16, 24), bw=22, spacing=4, rtop=10, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=10, panel_r=10,
         splash=dict(title='hilltop', sub='a new island', style='dots', letter=2, weight='Font.DemiBold', size=72),
         icon_cols=[GRASS, SKYB, BERRY_R, SUN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
