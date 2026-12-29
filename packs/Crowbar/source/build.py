"""Crowbar — an occupied Eastern European city under an alien regime: blue-grey concrete and slate, the cold blue of the
occupiers, and a scientist's suit HUD in warm amber on dark glass, its power draining a segment at a time. Dark 'Curfew'
by default, light 'Concrete'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
AMBER, AMBER_D, OCC, OCC_D = (255, 200, 56), (170, 120, 20), (110, 160, 210), (50, 80, 120)

CURFEW = variant('Crowbar', 'curfew', 'Curfew (dark)', True,
    win=(26, 30, 34), view=(16, 19, 22), surf=(38, 44, 50), text=(226, 232, 236), muted=(140, 150, 160),
    accent=AMBER, selbg=(170, 110, 16), link=OCC, visited=(220, 170, 90), pos=(140, 210, 120), neu=AMBER, neg=(240, 90, 60),
    line=(0, 0, 0), solid='#1d2a33', title_on=(255, 214, 96), title_off=(120, 120, 100), shadow=(0, 6, 12),
    band=(30, 35, 40), glass=(10, 12, 14))
CONCRETE = variant('Crowbar', 'concrete', 'Concrete (light)', False,
    win=(200, 204, 204), view=(220, 222, 222), surf=(184, 188, 190), text=(28, 32, 36), muted=(90, 98, 104),
    accent=(200, 120, 0), selbg=OCC_D, link=(40, 90, 140), visited=(140, 90, 30), pos=(60, 130, 60), neu=(170, 120, 0), neg=(190, 60, 40),
    line=(120, 124, 128), solid='#53626b', title_on=(28, 32, 36), title_off=(124, 130, 134), shadow=(20, 30, 40),
    band=(186, 190, 192), glass=(60, 66, 72))
V = (CURFEW, CONCRETE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def segments(x0, x1, y, h, col, a, origin=0, step=6, seg=4):
    """a suit-power bar: short segments on a 6 px pitch"""
    out = []
    k0 = int((x0 - origin) // step) * step + origin
    for x in range(int(k0), int(x1) + step, step):
        lo, hi = max(x0, x), min(x1, x + seg)
        if hi > lo: out.append(rect(lo, y, hi - lo, h, hexp(col, a)))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a row of amber power segments along the foot of the band, on dark glass"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    origin = bx0 + bw if nn == 'topleft' else bx0
    return [band_rect(n, bx0, by0, bw, by0 + TT - 7, 7, hexp(P['glass'], 0.55 * a))] + segments(x0, x1, by0 + TT - 5, 3, AMBER if P['dark'] else (200, 120, 0), 0.9 * a, origin)

def btn(P, kind, st, bw, bh):
    """HUD boxes: dark glass with rounded corners and an amber mark; close turns red when you point at it"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    mark = AMBER if P['dark'] else (200, 120, 0)
    fill = P['glass']
    if hov: mark = (255, 90, 60) if kind == 'close' else (255, 236, 150)
    return ''.join([rr(cx - 9.5, cy - 8, 19, 16, 4, fill, op * 0.85), rr(cx - 9.5, cy - 8, 19, 16, 4, None, op, stroke=mark, sw=1, sop=op * 0.45),
                    glyph(kind, cx, cy, 2.8, mark, op, 1.8)])

def pop_ex(P, n, x, y, w_, h_):
    """amber power segments along the foot of popups"""
    if n not in ('bottom', 'bottomleft', 'bottomright'): return []
    i0 = 12 if n == 'bottomleft' else 0; i1 = 12 if n == 'bottomright' else 0
    origin = x + w_ if n == 'bottomleft' else x
    return segments(x + i0, x + w_ - i1, y + h_ - 9, 3, AMBER if P['dark'] else (200, 120, 0), 0.8, origin)

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return segments(x + i0, x + w_ - i1, y + 2, 2, AMBER if P['dark'] else (200, 120, 0), 0.75, x + w_ if n == 'topleft' else x)
    return []

def task(P, name, side):
    if name == 'focus':
        c = AMBER if P['dark'] else (200, 120, 0)
        return dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(c, 0.14), extra=pill_extra(side, hexp(c), 3, 4))
    return None

S = dict(name='Crowbar', slug='crowbar', default='curfew', aliases='dark=curfew light=concrete', variants=V,
         widget=('org.kde.crowbar.suit', 'Suit', '120,100,460,360'),
         font=('Tomorrow', 700, 14, 'tomorrow', 'Tomorrow-Bold.ttf'),
         wm_font='Tomorrow,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Blue-grey concrete, the cold blue of the occupiers and an amber suit HUD on dark glass.',
         deco_desc='A concrete title band with a row of amber power segments on dark glass; HUD-box buttons with amber marks',
         lnf_desc='An occupied city in blue-grey concrete, and a scientist\'s amber suit HUD.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=4, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=8, panel_r=6,
         splash=dict(title='crowbar', sub='suit online', style='bar', letter=5, weight='Font.Bold', size=70),
         icon_cols=[AMBER, OCC, (240, 90, 60), (140, 210, 120)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
