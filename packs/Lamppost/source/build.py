"""Lamppost — a 1950s Technicolor musical: dancing down a rainy street at night, swinging round a lamppost, splashing through
puddles with a closed umbrella, bright yellow raincoats, a studio full of painted backdrops and tap shoes clattering on a
soundstage. Light 'Puddle' by default (candy-bright colours on cream), dark 'Soundstage' (rainy night blue, warm lamp gold)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SLICKER, CHERRY, TEAL, LAMPG, NAVY = (248, 204, 40), (222, 50, 80), (40, 160, 170), (255, 214, 130), (24, 32, 64)

PUDDLE = variant('Lamppost', 'puddle', 'Puddle (light)', False,
    win=(250, 244, 230), view=(255, 251, 242), surf=(240, 230, 210), text=(30, 34, 60), muted=(110, 110, 130),
    accent=CHERRY, selbg=(170, 40, 70), link=(30, 110, 170), visited=(140, 60, 130), pos=(40, 140, 90), neu=(200, 140, 20), neg=CHERRY,
    line=(226, 214, 190), solid='#f8efdc', title_on=(30, 34, 60), title_off=(170, 164, 150), shadow=(40, 30, 50), band=(250, 238, 210), drop=TEAL)
STAGE = variant('Lamppost', 'soundstage', 'Soundstage (dark)', True,
    win=(22, 28, 50), view=(14, 18, 34), surf=(32, 40, 66), text=(240, 236, 220), muted=(150, 156, 180),
    accent=SLICKER, selbg=(70, 60, 110), link=(150, 210, 240), visited=(220, 160, 210), pos=(140, 210, 160), neu=(250, 210, 90), neg=(250, 100, 110),
    line=(0, 0, 0), solid='#161c32', title_on=(250, 244, 226), title_off=(100, 106, 134), shadow=(0, 0, 0), band=(26, 32, 58), drop=(140, 180, 220))
V = (PUDDLE, STAGE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """slanting streaks of rain down the band with a puddle ripple at the foot of every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 10)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.3
    yb = by0 + TT - 3
    out = []
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for dx, y0, ln in ((4, 2, 3), (12, 4, 2.4), (19, 1.6, 3)):
            x = base + dx
            if x - 2 < x0 or x + 1 > x1: continue
            out.append(pth(f'M{x:.2f},{by0 + y0:.2f} L{x - 0.8:.2f},{by0 + y0 + ln:.2f}', stroke=P['drop'], sw=1, sop=0.4 * a))
        cx = base + 12
        if cx - 6 < x0 or cx + 6 > x1: continue
        out.append(pth(f'M{cx - 6:.2f},{yb:.2f} A6,1.6 0 0,0 {cx + 6:.2f},{yb:.2f}', stroke=P['drop'], sw=0.8, sop=0.7 * a))
        out.append(pth(f'M{cx - 3:.2f},{yb - 0.4:.2f} A3,0.9 0 0,0 {cx + 3:.2f},{yb - 0.4:.2f}', stroke=P['drop'], sw=0.8, sop=0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """little open umbrellas seen from the side, scalloped canopy and a crook handle: yellow, teal, and cherry for close"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2
    col = {'close': CHERRY, 'minimize': SLICKER}.get(kind, TEAL)
    if hov: col = mix(col, WHITE, 0.3)
    canopy = (f'M{cx - 9:.2f},{cy - 1:.2f} A9,8 0 0,1 {cx + 9:.2f},{cy - 1:.2f} '
              f'A3,2 0 0,0 {cx + 3:.2f},{cy - 1:.2f} A3,2 0 0,0 {cx - 3:.2f},{cy - 1:.2f} A3,2 0 0,0 {cx - 9:.2f},{cy - 1:.2f} Z')
    handle = f'M{cx:.2f},{cy - 1:.2f} L{cx:.2f},{cy + 6:.2f} Q{cx:.2f},{cy + 8.4:.2f} {cx - 2:.2f},{cy + 7.6:.2f}'
    return (pth(handle, stroke=NAVY if not P['dark'] else (220, 220, 210), sw=1.2, sop=op) + pth(canopy, fill=col, op=op)
            + pth(f'M{cx:.2f},{cy - 9:.2f} L{cx:.2f},{cy - 11:.2f}', stroke=col, sw=1.2, sop=op)
            + glyph(kind, cx, cy - 4.6, 1.6, NAVY if kind == 'minimize' else WHITE, op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 14 - k * 6:.2f},{y + 4 + k * 3:.2f} L{x + w_ - 16 - k * 6:.2f},{y + 12 + k * 3:.2f}', stroke=P['drop'], sw=1, sop=0.6) for k in range(3)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(SLICKER, 0.95)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(CHERRY, 0.7))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=12, fill=hexp(SLICKER, 0.18), extra=pill_extra(side, hexp(CHERRY), 3, 3))
    return None

S = dict(name='Lamppost', slug='lamppost', default='puddle', aliases='light=puddle dark=soundstage', variants=V,
         widget=('org.kde.lamppost.puddles', 'Puddles', '120,100,460,440'),
         font=('Lobster Two', 700, 15, 'lobstertwo', 'LobsterTwo-Bold.ttf'),
         wm_font='Lobster Two,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Dancing down a rainy street at night, swinging round a lamppost, yellow raincoats and puddles to splash through.',
         deco_desc='A cream title band with a light patter of rain along its top and a puddle ripple every 24 px; little open-umbrella buttons',
         lnf_desc='A 1950s Technicolor musical: rain, a lamppost, an umbrella and a street to dance down.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=24, spacing=3, rtop=12, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=12, panel_r=12,
         splash=dict(title='Lamppost', sub='splash through every puddle', style='dots', letter=1, weight='Font.Bold', size=74),
         icon_cols=[SLICKER, CHERRY, TEAL, LAMPG])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
