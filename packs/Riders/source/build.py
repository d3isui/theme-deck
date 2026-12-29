"""Riders — a kingdom of horse-lords in a golden hall on a green hill, two small travellers among walking trees, and a long
rain-soaked night defending a fortress in a gorge: thatch gold and grass green, carved wood with horse-head gables, green
banners with a running white horse, pointed palisade stakes, and rain. Light 'Goldenhall' by default, dark 'Stormnight'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
THATCH, GREENR, WOODR, BANNER, HORSE, RAINR = (214, 176, 90), (90, 130, 60), (110, 72, 40), (40, 100, 50), (240, 236, 224), (120, 140, 160)

HALL = variant('Riders', 'goldenhall', 'Goldenhall (light)', False,
    win=(240, 232, 208), view=(248, 244, 228), surf=(228, 216, 182), text=(44, 34, 20), muted=(120, 104, 76),
    accent=BANNER, selbg=(60, 100, 50), link=(60, 90, 50), visited=(130, 80, 40), pos=(60, 120, 50), neu=(180, 130, 30), neg=(170, 50, 30),
    line=(200, 186, 150), solid='#c8b070', title_on=(44, 34, 20), title_off=(166, 152, 124), shadow=(60, 40, 10), band=(232, 222, 192), stake=WOODR)
STORMN = variant('Riders', 'stormnight', 'Stormnight (dark)', True,
    win=(22, 26, 28), view=(13, 15, 16), surf=(34, 40, 42), text=(224, 228, 224), muted=(132, 140, 140),
    accent=THATCH, selbg=(40, 70, 46), link=(170, 200, 210), visited=(220, 170, 120), pos=(140, 190, 120), neu=THATCH, neg=(220, 90, 70),
    line=(0, 0, 0), solid='#161a1c', title_on=(232, 234, 228), title_off=(100, 108, 108), shadow=(0, 0, 0), band=(30, 35, 37), stake=(80, 66, 50))
V = (HALL, STORMN)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a wooden palisade along the foot: pointed stakes every 6 px, bound by a cross-rail, with a taller gate post every 24"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    out = []
    for t in range(int(k0), int(x1) + 6, 6):
        if t + 0.5 < x0 or t + 5.5 > x1: continue
        tall = int(round((t - origin) / 6)) % 4 == 0
        h = 10 if tall else 7
        out.append(pth(f'M{t + 0.5:.2f},{yb:.2f} L{t + 0.5:.2f},{yb - h + 2:.2f} L{t + 3:.2f},{yb - h:.2f} L{t + 5.5:.2f},{yb - h + 2:.2f} L{t + 5.5:.2f},{yb:.2f} Z', fill=P['stake'], op=0.95 * a))
    out.append(band_rect(n, bx0, by0, bw, yb - 4, 1.2, hexp(mix(P['stake'], (0, 0, 0), 0.4), a)))
    return out

def btn(P, kind, st, bw, bh):
    """round wooden shields with a gold boss; the close shield is painted green with a white stripe"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    face = BANNER if kind == 'close' else WOODR
    if hov: face = mix(face, THATCH, 0.35)
    out = [circ(cx, cy, 8.6, (60, 40, 20), op), circ(cx, cy, 7.6, face, op)]
    if kind == 'close': out.append(rect(cx - 7.6, cy - 1, 15.2, 2, hexp(HORSE, op)))
    out += [circ(cx, cy, 2.6, THATCH, op), glyph(kind, cx, cy, 1.4, (60, 40, 20), op, 1.1)]
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a green pennant flying from the top-left of popups"""
    if n != 'topleft': return []
    return [rect(x + 6, y + 4, 1, 16, hexp(WOODR, 0.8)), pth(f'M{x + 7:.2f},{y + 4:.2f} L{x + 22:.2f},{y + 7:.2f} L{x + 7:.2f},{y + 11:.2f} Z', fill=BANNER, op=0.85)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(BANNER, 0.95)), rect(x + i0, y + 3, w_ - i0 - i1, 1.4, hexp(THATCH, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(THATCH, 0.2), extra=pill_extra(side, hexp(BANNER if not P['dark'] else THATCH), 3, 1))
    return None

S = dict(name='Riders', slug='riders', default='goldenhall', aliases='light=goldenhall dark=stormnight', variants=V,
         widget=('org.kde.riders.banners', 'Banners', '120,100,460,420'),
         font=('Eagle Lake', 400, 14, 'eaglelake', 'EagleLake-Regular.ttf'),
         wm_font='Eagle Lake,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Thatch gold and grass green, carved wood, green banners with a white horse, palisade stakes and rain.',
         deco_desc='A golden title band over a pointed wooden palisade; round wooden shield buttons, the close painted green',
         lnf_desc='A kingdom of horse-lords in a golden hall, and a long rain-soaked night defending a fortress.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='riders', sub='hold the wall', style='bar', letter=8, weight='Font.Normal', size=70),
         icon_cols=[THATCH, BANNER, WOODR, HORSE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
