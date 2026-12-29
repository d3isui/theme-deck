"""Ghillie — a modern special-forces night raid seen through the goggles: phosphor green on black, a compass heading
strip, bracketed reticles, a sweeping recon radar and stencilled ammo counts. Dark 'NVG' by default; light 'Desert' is
sun-bleached tan and olive, as on a daytime patrol.
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PHOS, PHOS_D, OLIVE, TAN, HOSTILE = (120, 255, 120), (40, 110, 50), (86, 96, 60), (206, 190, 150), (230, 60, 50)

NVG = variant('Ghillie', 'nvg', 'NVG (dark)', True,
    win=(10, 18, 12), view=(4, 10, 6), surf=(18, 30, 20), text=(190, 250, 190), muted=(100, 150, 104),
    accent=PHOS, selbg=(30, 90, 40), link=(150, 240, 170), visited=(200, 230, 120), pos=PHOS, neu=(230, 220, 90), neg=HOSTILE,
    line=(0, 0, 0), solid='#08120a', title_on=(170, 255, 170), title_off=(70, 110, 74), shadow=(0, 0, 0), band=(14, 26, 16), tick=PHOS)
DESERT = variant('Ghillie', 'desert', 'Desert (light)', False,
    win=(226, 216, 190), view=(238, 230, 208), surf=(212, 200, 170), text=(40, 42, 30), muted=(110, 106, 84),
    accent=OLIVE, selbg=(86, 96, 60), link=(60, 90, 70), visited=(130, 90, 50), pos=(70, 110, 50), neu=(170, 130, 40), neg=(180, 50, 40),
    line=(160, 150, 120), solid='#7c7a5a', title_on=(40, 42, 30), title_off=(150, 144, 120), shadow=(40, 34, 20), band=(214, 202, 172), tick=OLIVE)
V = (NVG, DESERT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a compass heading strip along the foot: a tick every 6 px and a tall one every 24"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 1, 1, hexp(P['tick'], 0.7 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 1 > x1: continue
        tall = int(round((t - origin) / 6)) % 4 == 0
        h = 6 if tall else 3
        out.append(rect(t, by0 + TT - 1 - h, 1, h, hexp(P['tick'], (0.9 if tall else 0.6) * a)))
    return out

def btn(P, kind, st, bw, bh):
    """bracketed reticles: four corner brackets around the glyph; close is marked hostile red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = HOSTILE if kind == 'close' else P['tick']
    if hov: col = mix(col, WHITE, 0.3)
    s, l = 8, 3.4
    d = ''
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = cx + sx * s, cy + sy * s
            d += f'M{x - sx * l:.2f},{y:.2f} L{x:.2f},{y:.2f} L{x:.2f},{y - sy * l:.2f} '
    out = []
    if hov or prs: out.append(rect(cx - s, cy - s, 2 * s, 2 * s, hexp(col, op * 0.18)))
    out.append(pth(d, stroke=col, sw=1.4, sop=op))
    out.append(glyph(kind, cx, cy, 2.4, col, op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """reticle brackets in the top corners of popups"""
    if n == 'topleft':
        return [pth(f'M{x + 6:.2f},{y + 14:.2f} L{x + 6:.2f},{y + 6:.2f} L{x + 14:.2f},{y + 6:.2f}', stroke=P['tick'], sw=1.4, sop=0.8)]
    if n == 'topright':
        return [pth(f'M{x + w_ - 14:.2f},{y + 6:.2f} L{x + w_ - 6:.2f},{y + 6:.2f} L{x + w_ - 6:.2f},{y + 14:.2f}', stroke=P['tick'], sw=1.4, sop=0.8)]
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['tick'], 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=0, fill=hexp(P['tick'], 0.12), extra=pill_extra(side, hexp(P['tick']), 2, 0))
    return None

S = dict(name='Ghillie', slug='ghillie', default='nvg', aliases='dark=nvg light=desert', variants=V,
         widget=('org.kde.ghillie.recon', 'Recon', '120,100,460,420'),
         font=('Allerta Stencil', 400, 13, 'allertastencil', 'AllertaStencil-Regular.ttf'),
         wm_font='Allerta Stencil,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Phosphor green on black, a compass heading strip, bracketed reticles and stencilled counts.',
         deco_desc='A dark title band over a compass heading strip; bracketed reticle buttons, the close marked hostile red',
         lnf_desc='A special-forces night raid seen through the goggles: phosphor green, compass, reticles and radar.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=0, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0,
         splash=dict(title='ghillie', sub='stay low', style='bar', letter=10, weight='Font.Normal', size=60),
         icon_cols=[PHOS, OLIVE, TAN, HOSTILE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
