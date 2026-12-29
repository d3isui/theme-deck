"""Cascade — a theoretical physicist's first day at a vast desert research complex, when an experiment goes very wrong:
beige and blue-grey institutional walls, yellow-and-black hazard stripes, an orange hazard suit with an amber HUD, an
underground tram, and the green glow of something from another world. Light 'Facility' by default, dark 'Borderworld'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BEIGE, BLUEG, HAZY, HAZK, SUIT, HUDA, XEN = (214, 206, 186), (110, 126, 140), (240, 200, 40), (26, 26, 26), (226, 110, 30), (250, 170, 40), (120, 230, 120)

FAC = variant('Cascade', 'facility', 'Facility (light)', False,
    win=(224, 220, 208), view=(238, 236, 228), surf=(208, 202, 188), text=(30, 32, 34), muted=(104, 106, 106),
    accent=(200, 90, 20), selbg=(70, 90, 110), link=(40, 90, 150), visited=(150, 80, 30), pos=(60, 130, 60), neu=(190, 140, 10), neg=(190, 40, 30),
    line=(170, 166, 154), solid='#8c9aa8', title_on=(30, 32, 34), title_off=(156, 154, 146), shadow=(20, 24, 30), band=(216, 210, 196))
BORDER = variant('Cascade', 'borderworld', 'Borderworld (dark)', True,
    win=(22, 20, 30), view=(14, 12, 20), surf=(34, 30, 46), text=(226, 230, 220), muted=(140, 140, 156),
    accent=XEN, selbg=(60, 40, 90), link=(150, 220, 200), visited=(230, 160, 220), pos=XEN, neu=HUDA, neg=(240, 80, 60),
    line=(0, 0, 0), solid='#1a1626', title_on=(232, 240, 226), title_off=(110, 106, 126), shadow=(0, 0, 0), band=(30, 26, 40))
V = (FAC, BORDER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of yellow-and-black hazard tape along the foot: diagonal stripes on a 6 px pitch"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 5
    out = [band_rect(n, bx0, by0, bw, y, 5, hexp(HAZY, a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        l, r = t, t + 3
        if l < x0 or r + 5 > x1: continue
        out.append(pth(f'M{l:.2f},{y + 5:.2f} L{r:.2f},{y + 5:.2f} L{r + 5:.2f},{y:.2f} L{l + 5:.2f},{y:.2f} Z', fill=HAZK, op=0.92 * a))
    return out

def btn(P, kind, st, bw, bh):
    """hazard-suit badges: an orange rounded square with a dark rim; close is the same badge striped with hazard tape"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = mix(SUIT, WHITE, 0.25) if hov else SUIT
    out = [rr(cx - 8.6, cy - 8.6, 17.2, 17.2, 4, (40, 34, 30), op), rr(cx - 7.4, cy - 7.4, 14.8, 14.8, 3, col if kind != 'close' else HAZY, op)]
    if kind == 'close':
        for x in (cx - 6.5, cx - 1.5, cx + 3):
            out.append(pth(f'M{x - 0.5:.2f},{cy + 6.4:.2f} L{x + 1.6:.2f},{cy + 6.4:.2f} L{x + 4:.2f},{cy - 6.4:.2f} L{x + 1.9:.2f},{cy - 6.4:.2f} Z', fill=HAZK, op=op * 0.85))
        out.append(rr(cx - 4.6, cy - 4.6, 9.2, 9.2, 2, (40, 34, 30), op))
    out.append(glyph(kind, cx, cy, 2.0, (255, 255, 255) if kind != 'close' else HAZY, op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a short length of hazard tape across the top-right corner of popups"""
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 26:.2f},{y + 2:.2f} L{x + w_ - 18:.2f},{y + 2:.2f} L{x + w_ - 2:.2f},{y + 18:.2f} L{x + w_ - 2:.2f},{y + 26:.2f} Z', fill=HAZY, op=0.85),
            pth(f'M{x + w_ - 16:.2f},{y + 4:.2f} L{x + w_ - 12:.2f},{y + 4:.2f} L{x + w_ - 4:.2f},{y + 12:.2f} L{x + w_ - 4:.2f},{y + 16:.2f} Z', fill=HAZK, op=0.85)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(HAZY, 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(HAZK, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(SUIT, 0.16), extra=pill_extra(side, hexp(SUIT if not P['dark'] else XEN), 3, 2))
    return None

S = dict(name='Cascade', slug='cascade', default='facility', aliases='light=facility dark=borderworld', variants=V,
         widget=('org.kde.cascade.hev', 'Hev', '120,100,480,420'),
         font=('Sarpanch', 600, 14, 'sarpanch', 'Sarpanch-SemiBold.ttf'),
         wm_font='Sarpanch,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Beige and blue-grey institutional walls, hazard stripes, an orange hazard suit and an amber HUD.',
         deco_desc='A beige title band over yellow-and-black hazard tape; orange hazard-suit badge buttons, the close striped',
         lnf_desc='A physicist\'s first day at a vast desert research complex, when an experiment goes very wrong.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='cascade', sub='the test chamber is ready', style='bar', letter=8, weight='Font.DemiBold', size=64),
         icon_cols=[SUIT, HAZY, BLUEG, XEN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
