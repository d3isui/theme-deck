"""Sanctum — a dark action role-player at the end of the millennium, hunting a demon lord from a ruined monastery across
a scorching desert into hell itself: carved stone panels, a gold serif, a red life orb and a blue mana orb, a belt of
potions, and torchlight. Dark 'Hellforge' by default, light 'Sandstone' (desert stone and sun)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CARVE, CARVE_L, GOLDD, LIFE, MANA, TORCH = (60, 56, 52), (110, 104, 96), (200, 170, 100), (180, 20, 20), (30, 50, 190), (230, 140, 50)

FORGE = variant('Sanctum', 'hellforge', 'Hellforge (dark)', True,
    win=(18, 16, 15), view=(10, 9, 8), surf=(30, 27, 25), text=(214, 204, 186), muted=(136, 126, 110),
    accent=GOLDD, selbg=(100, 24, 20), link=(140, 150, 230), visited=(210, 130, 110), pos=(120, 190, 90), neu=GOLDD, neg=(220, 50, 40),
    line=(0, 0, 0), solid='#141210', title_on=(220, 196, 140), title_off=(106, 98, 86), shadow=(0, 0, 0), band=(28, 26, 24), stone=CARVE)
SAND = variant('Sanctum', 'sandstone', 'Sandstone (light)', False,
    win=(226, 212, 184), view=(238, 228, 206), surf=(212, 196, 164), text=(42, 30, 20), muted=(120, 100, 76),
    accent=(140, 40, 20), selbg=(120, 70, 30), link=(40, 50, 150), visited=(140, 50, 40), pos=(70, 110, 40), neu=(170, 120, 30), neg=LIFE,
    line=(190, 170, 136), solid='#c4a676', title_on=(42, 30, 20), title_off=(160, 144, 116), shadow=(60, 40, 20), band=(218, 202, 170), stone=(150, 126, 90))
V = (FORGE, SAND)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a carved stone border along the foot: a bevelled band with a gold-studded diamond every 24 px between notched joints"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 7
    out = [band_rect(n, bx0, by0, bw, y, 7, hexp(P['stone'], a)), band_rect(n, bx0, by0, bw, y, 1, hexp(mix(P['stone'], WHITE, 0.3), a)),
           band_rect(n, bx0, by0, bw, y + 6, 1, hexp((0, 0, 0), 0.5 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        cx = base + 12
        if cx - 3 >= x0 and cx + 3 <= x1:
            out.append(pth(f'M{cx - 3:.2f},{y + 3.5:.2f} L{cx:.2f},{y + 0.8:.2f} L{cx + 3:.2f},{y + 3.5:.2f} L{cx:.2f},{y + 6.2:.2f} Z', fill=GOLDD, op=0.9 * a))
        if base + 1 >= x0 and base + 2 <= x1: out.append(rect(base + 1, y + 1, 1, 5, hexp((0, 0, 0), 0.45 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """potion flasks: blue mana minimises, a pale rejuvenation purple maximises, red life closes"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    col = {'minimize': MANA, 'maximize': (150, 60, 170), 'restore': (150, 60, 170)}.get(kind, LIFE)
    if hov: col = mix(col, WHITE, 0.3)
    glass = (200, 200, 210)
    out = [rect(cx - 2, cy - 9, 4, 3, hexp((120, 90, 60), op)), rect(cx - 1.6, cy - 6.4, 3.2, 3, hexp(glass, op * 0.6)),
           circ(cx, cy + 2.6, 6.6, glass, op * 0.6), circ(cx, cy + 2.6, 5.6, col, op), circ(cx - 2, cy + 0.6, 1.4, WHITE, op * 0.6)]
    out.append(glyph(kind, cx, cy + 2.6, 1.7, (255, 255, 255), op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """gold corner studs on popups, like a framed stone tablet"""
    if n == 'topleft': return [pth(f'M{x + 6:.2f},{y + 10:.2f} L{x + 10:.2f},{y + 6:.2f} L{x + 14:.2f},{y + 10:.2f} L{x + 10:.2f},{y + 14:.2f} Z', fill=GOLDD, op=0.85)]
    if n == 'topright': return [pth(f'M{x + w_ - 6:.2f},{y + 10:.2f} L{x + w_ - 10:.2f},{y + 6:.2f} L{x + w_ - 14:.2f},{y + 10:.2f} L{x + w_ - 10:.2f},{y + 14:.2f} Z', fill=GOLDD, op=0.85)]
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 4, hexp(P['stone'], 0.95)), rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(GOLDD, 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(TORCH, 0.14), extra=pill_extra(side, hexp(GOLDD), 3, 1))
    return None

S = dict(name='Sanctum', slug='sanctum', default='hellforge', aliases='dark=hellforge light=sandstone', variants=V,
         widget=('org.kde.sanctum.orbs', 'Orbs', '120,100,480,400'),
         font=('MedievalSharp', 400, 15, 'medievalsharp', 'MedievalSharp.ttf'),
         wm_font='MedievalSharp,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Carved stone panels, a gold serif, a red life orb and a blue mana orb, potions and torchlight.',
         deco_desc='A dark title band over a carved stone border with gold-studded diamonds; potion-flask buttons',
         lnf_desc='A dark action role-player: carved stone, a gold serif, life and mana orbs and a belt of potions.',
         geo=dict(title_edge=(5, 13), edges=(16, 24), bw=22, spacing=4, rtop=1, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='sanctum', sub='the torches are lit', style='bar', letter=6, weight='Font.Normal', size=70),
         icon_cols=[LIFE, MANA, GOLDD, CARVE_L])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
