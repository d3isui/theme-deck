"""Wormhole — a near-future voyage: dust storms over failing cornfields, a ring-shaped ship spinning in the dark, a black
hole wearing a bright lensed ring of fire, a water world with mountain-high waves and a bookshelf seen from the other side
of time. Dark 'Endurance' by default (black, white and the hot amber ring), light 'Dustbowl' (dust tan and corn gold)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
RING, HOT, CORN, DUST, HULL = (240, 170, 90), (255, 226, 180), (214, 180, 90), (190, 168, 132), (200, 200, 196)

ENDU = variant('Wormhole', 'endurance', 'Endurance (dark)', True,
    win=(16, 16, 17), view=(8, 8, 9), surf=(28, 28, 30), text=(232, 230, 226), muted=(140, 138, 134),
    accent=RING, selbg=(110, 70, 30), link=(250, 200, 140), visited=(200, 170, 210), pos=(150, 200, 160), neu=(240, 200, 100), neg=(240, 100, 80),
    line=(0, 0, 0), solid='#0c0c0d', title_on=(240, 238, 232), title_off=(96, 94, 92), shadow=(0, 0, 0), band=(12, 12, 13), trim=RING)
DUSTV = variant('Wormhole', 'dustbowl', 'Dustbowl (light)', False,
    win=(232, 222, 202), view=(242, 234, 218), surf=(218, 204, 178), text=(52, 42, 30), muted=(122, 106, 86),
    accent=(170, 120, 40), selbg=(110, 84, 50), link=(140, 96, 30), visited=(110, 80, 100), pos=(90, 120, 60), neu=(170, 130, 30), neg=(170, 70, 40),
    line=(206, 190, 162), solid='#e4d6bc', title_on=(52, 42, 30), title_off=(160, 146, 124), shadow=(70, 50, 30), band=(226, 214, 190), trim=(150, 120, 70))
V = (ENDU, DUSTV)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a fine hairline along the foot of the band with a tiny ringed dark world sitting on it every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.3
    yb = by0 + TT - 4
    col = P['trim']
    out = [band_rect(n, bx0, by0, bw, yb, 0.8, hexp(col, 0.55 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        cx = base + 12
        if cx - 6 < x0 or cx + 6 > x1: continue
        out.append(pth(f'M{cx - 5.5:.2f},{yb + 0.4:.2f} A5.5,1.6 0 0,0 {cx + 5.5:.2f},{yb + 0.4:.2f}', stroke=col, sw=0.9, sop=a))
        out.append(circ(cx, yb + 0.4, 2.4, (0, 0, 0) if P['dark'] else (60, 50, 40), a))
        out.append(pth(f'M{cx - 3.4:.2f},{yb - 1.4:.2f} A3.4,3.2 0 0,1 {cx + 3.4:.2f},{yb - 1.4:.2f}', stroke=HOT if P['dark'] else col, sw=0.7, sop=0.8 * a))
        out.append(pth(f'M{cx - 5.5:.2f},{yb + 0.4:.2f} A5.5,1.6 0 0,1 {cx + 5.5:.2f},{yb + 0.4:.2f}', stroke=col, sw=0.9, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """dark spheres with a thin glowing ring around them; close glows hotter"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    ring = (255, 120, 80) if kind == 'close' else P['trim']
    if hov: ring = mix(ring, WHITE, 0.4)
    out = [circ(cx, cy, 8.6, ring, op * 0.18), circ(cx, cy, 7, ring, op, stroke=None), circ(cx, cy, 5.8, (10, 10, 10), op),
           glyph(kind, cx, cy, 2, mix(ring, WHITE, 0.3), op, 1.3)]
    if hov or prs: out.insert(0, circ(cx, cy, 10.5, ring, op * 0.2))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 16, y + 12
    return [pth(f'M{cx - 7:.2f},{cy:.2f} A7,2 0 0,0 {cx + 7:.2f},{cy:.2f} A7,2 0 0,0 {cx - 7:.2f},{cy:.2f}', stroke=P['trim'], sw=1, sop=0.8), circ(cx, cy, 2.6, (0, 0, 0) if P['dark'] else (60, 50, 40), 1)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['trim'], 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=10, fill=hexp(P['trim'], 0.12), extra=pill_extra(side, hexp(P['trim']), 2, 1))
    return None

S = dict(name='Wormhole', slug='wormhole', default='endurance', aliases='dark=endurance light=dustbowl', variants=V,
         widget=('org.kde.wormhole.horizon', 'Horizon', '120,100,460,440'),
         font=('Sora', 500, 14, 'sora', 'Sora[wght].ttf'),
         wm_font='Sora,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Dust storms over cornfields, a ring-shaped ship spinning in the dark and a black hole wearing a ring of fire.',
         deco_desc='A near-black title band with a hairline along its foot and a tiny ringed dark world every 24 px; ringed-sphere buttons',
         lnf_desc='A near-future voyage: dust over cornfields, a spinning ring of a ship and a black hole lensed in fire.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=8, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=8, panel_r=8,
         splash=dict(title='wormhole', sub='the long way home', style='bar', letter=12, weight='Font.Medium', size=58),
         icon_cols=[RING, HOT, CORN, DUST])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
