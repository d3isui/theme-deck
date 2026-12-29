"""Bathysphere — a utopia built at the bottom of the sea and gone badly wrong: art-deco brass and gold, stepped chevrons
and sunbursts, cold teal water pressing on every porthole and the glow of old neon signs. Dark 'Abyss' by default, light
'Gilded' (cream marble and gold)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GOLD, GOLD_D, BRASS, TEAL, TEAL_D, NEON = (222, 184, 96), (140, 104, 40), (184, 140, 64), (40, 120, 130), (12, 40, 48), (120, 230, 220)

ABYSS = variant('Bathysphere', 'abyss', 'Abyss (dark)', True,
    win=(14, 26, 30), view=(8, 18, 22), surf=(22, 40, 46), text=(232, 228, 210), muted=(150, 160, 150),
    accent=GOLD, selbg=(28, 96, 104), link=NEON, visited=(230, 170, 120), pos=(130, 210, 160), neu=(230, 196, 100), neg=(230, 90, 80),
    line=(0, 0, 0), solid='#0a2228', title_on=(240, 218, 160), title_off=(110, 120, 110), shadow=(0, 10, 14), band=(18, 34, 40), deco=GOLD)
GILDED = variant('Bathysphere', 'gilded', 'Gilded (light)', False,
    win=(240, 234, 220), view=(248, 244, 234), surf=(226, 218, 198), text=(30, 34, 36), muted=(110, 108, 100),
    accent=(150, 110, 30), selbg=TEAL, link=(20, 100, 110), visited=(150, 80, 40), pos=(40, 130, 80), neu=(170, 120, 20), neg=(180, 50, 40),
    line=(160, 140, 100), solid='#1c4a52', title_on=(34, 36, 36), title_off=(150, 144, 130), shadow=(20, 40, 50), band=(232, 222, 198), deco=GOLD_D)
V = (ABYSS, GILDED)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def chevrons(x0, x1, y, h, col, a, origin=0):
    """stepped art-deco chevrons on a 12 px pitch along a strip"""
    out = [rect(x0, y + h - 1.2, x1 - x0, 1.2, hexp(col, a))]
    k0 = int((x0 - origin) // 12) * 12 + origin
    for x in range(int(k0), int(x1) + 12, 12):
        pts = [(x, y + h - 1.2), (x + 6, y), (x + 12, y + h - 1.2)]
        lo, hi = max(x0, x), min(x1, x + 12)
        if hi - lo < 11.9: continue
        out.append(pth(f'M{pts[0][0]:.2f},{pts[0][1]:.2f} L{pts[1][0]:.2f},{pts[1][1]:.2f} L{pts[2][0]:.2f},{pts[2][1]:.2f}', stroke=col, sw=1.1, sop=a, cap='butt'))
        out.append(pth(f'M{x + 3:.2f},{y + h - 1.2:.2f} L{x + 6:.2f},{y + h * 0.45:.2f} L{x + 9:.2f},{y + h - 1.2:.2f}', stroke=col, sw=0.9, sop=a * 0.8, cap='butt'))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a row of stepped gold chevrons above a gold rule along the foot of the band"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    origin = bx0 + bw if nn == 'topleft' else bx0
    return chevrons(x0, x1, by0 + TT - 9, 7, P['deco'], a, origin) + [band_rect(n, bx0, by0, bw, by0 + TT - 1.5, 1.5, hexp(P['deco'], a))]

def btn(P, kind, st, bw, bh):
    """brass portholes: a riveted brass ring round dark sea glass; the close porthole glows red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    glass = (150, 30, 30) if kind == 'close' else TEAL_D
    if hov: glass = mix(glass, NEON if kind != 'close' else (255, 90, 80), 0.4)
    out = [circ(cx, cy, 8.2, GOLD_D, op), circ(cx, cy, 7.2, BRASS, op), circ(cx, cy, 5.2, glass, op)]
    for k in range(6):
        a = math.radians(k * 60 + 30)
        out.append(circ(cx + 6.2 * math.cos(a), cy + 6.2 * math.sin(a), 0.7, (255, 230, 170), op))
    out.append(glyph(kind, cx, cy, 2.0, (230, 250, 245), op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small gold sunburst fanning out of the top corners of popups"""
    out = []
    if n in ('topleft', 'topright'):
        ox = x + 4 if n == 'topleft' else x + w_ - 4
        for k in range(5):
            ang = math.radians(90 / 4 * k)
            dx = math.cos(ang) * (1 if n == 'topleft' else -1); dy = math.sin(ang)
            out.append(pth(f'M{ox:.2f},{y + 4:.2f} L{ox + dx * 16:.2f},{y + 4 + dy * 16:.2f}', stroke=P['deco'], sw=1.1, sop=0.9, cap='butt'))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.2, hexp(P['deco'], 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 0.8, hexp(P['deco'], 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(GOLD, 0.16), extra=pill_extra(side, hexp(P['deco']), 2, 4))
    return None

S = dict(name='Bathysphere', slug='bathysphere', default='abyss', aliases='dark=abyss light=gilded', variants=V,
         widget=('org.kde.bathysphere.gauges', 'Gauges', '120,100,460,420'),
         font=('Poiret One', 400, 15, 'poiretone', 'PoiretOne-Regular.ttf'),
         wm_font='Poiret One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Art-deco brass and gold, stepped chevrons, teal water on every porthole and old neon.',
         deco_desc='A deep teal (marble) title band over gold stepped chevrons; riveted brass porthole buttons',
         lnf_desc='A utopia at the bottom of the sea, gone wrong: art deco, brass, teal water and neon.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=17),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='bathysphere', sub='going down', style='bar', letter=8, weight='Font.Normal', size=64),
         icon_cols=[GOLD, TEAL, NEON, (230, 90, 80)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
