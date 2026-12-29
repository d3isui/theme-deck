"""Relay — a space opera about assembling a crew for a mission nobody comes back from: deep space black and steel blue,
an orange holographic glow from a wrist-mounted tool, cut corners, and the two-sided conversation wheel where blue is the
the kind answer and red the hard one. Dark 'Galaxy' by default, light 'Station'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
HOLO, HOLO_D, PARA, RENE = (255, 140, 50), (180, 80, 20), (60, 140, 255), (230, 60, 60)

GALAXY = variant('Relay', 'galaxy', 'Galaxy (dark)', True,
    win=(14, 18, 26), view=(8, 11, 17), surf=(24, 30, 42), text=(226, 234, 244), muted=(130, 145, 165),
    accent=HOLO, selbg=(40, 110, 190), link=(110, 180, 255), visited=(255, 140, 120), pos=(120, 210, 150), neu=(240, 200, 80), neg=RENE,
    line=(0, 0, 0), solid='#070b16', title_on=(236, 242, 250), title_off=(100, 112, 130), shadow=(0, 8, 24), band=(20, 26, 38), holo=HOLO)
STATION = variant('Relay', 'station', 'Station (light)', False,
    win=(232, 236, 240), view=(244, 246, 248), surf=(214, 220, 228), text=(24, 30, 40), muted=(96, 108, 124),
    accent=(226, 110, 30), selbg=(30, 100, 190), link=(30, 100, 190), visited=(190, 60, 60), pos=(30, 130, 80), neu=(170, 120, 0), neg=(200, 50, 50),
    line=(150, 160, 176), solid='#1d3a6b', title_on=(24, 30, 40), title_off=(140, 148, 160), shadow=(10, 30, 70), band=(222, 228, 236), holo=(226, 110, 30))
V = (GALAXY, STATION)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a thin holo line along the foot with a brighter dash every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 2, 1.2, hexp(P['holo'], 0.8 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for x in range(int(k0), int(x1) + 24, 24):
        lo, hi = max(x0, x + 4), min(x1, x + 10)
        if hi > lo: out.append(rect(lo, by0 + TT - 4, hi - lo, 2, hexp(P['holo'], a)))
    return out

def hexa(cx, cy, r):
    return 'M' + ' L'.join(f'{cx + r * math.cos(math.radians(30 + 60 * k)):.2f},{cy + r * math.sin(math.radians(30 + 60 * k)):.2f}' for k in range(6)) + ' Z'

def btn(P, kind, st, bw, bh):
    """holo hexagons: orange outlines, red for close; pointing fills them"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = RENE if kind == 'close' else P['holo']
    out = []
    if hov or prs: out.append(pth(hexa(cx, cy, 8.4), fill=col, op=op * 0.3))
    out += [pth(hexa(cx, cy, 8.4), stroke=col, sw=1.5, sop=op), glyph(kind, cx, cy, 2.5, col, op, 1.6)]
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """bright holo ticks on the cut corners of popups"""
    c = P['holo']
    if n == 'topleft': return [pth(f'M{x + 3:.2f},{y + 18:.2f} L{x + 3:.2f},{y + 12:.2f} L{x + 12:.2f},{y + 3:.2f} L{x + 18:.2f},{y + 3:.2f}', stroke=c, sw=1.8, cap='butt')]
    if n == 'topright': return [pth(f'M{x + w_ - 3:.2f},{y + 18:.2f} L{x + w_ - 3:.2f},{y + 12:.2f} L{x + w_ - 12:.2f},{y + 3:.2f} L{x + w_ - 18:.2f},{y + 3:.2f}', stroke=c, sw=1.8, cap='butt')]
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.2, hexp(P['holo'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=-4, fill=hexp(P['holo'], 0.14), extra=pill_extra(side, hexp(P['holo']), 2, 4))
    return None

S = dict(name='Relay', slug='relay', default='galaxy', aliases='dark=galaxy light=station', variants=V,
         widget=('org.kde.relay.wheel', 'Wheel', '120,100,440,440'),
         font=('Electrolize', 400, 13, 'electrolize', 'Electrolize-Regular.ttf'),
         wm_font='Electrolize,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Deep space black and steel blue, an orange holo glow and cut corners.',
         deco_desc='A steel title band with cut corners over a thin orange holo line; hexagonal holo buttons',
         lnf_desc='A space opera crew on a one-way mission: deep space, orange holo glow, kind blue and hard red.',
         geo=dict(title_edge=(5, 9), edges=(18, 26), bw=22, spacing=4, rtop=-10, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=-12, panel_r=-6,
         splash=dict(title='relay', sub='assemble the crew', style='bar', letter=8, weight='Font.Normal', size=64),
         icon_cols=[HOLO, PARA, RENE, (120, 210, 150)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
