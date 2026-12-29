"""Crateyard — a round-based team shooter on a sun-baked desert map: sandstone walls and archways, stacked wooden crates
stencilled with lot numbers, two bomb sites, a round timer, money and a plain HUD of numbers in the corner.
Light 'Dust' by default, dark 'Nightops' (the same map under floodlights and a blue night)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SANDC, SANDD, CRATE, CRATE_D, HUDC, TEAMT, TEAMC = (220, 194, 146), (170, 140, 96), (170, 120, 70), (110, 74, 40), (240, 200, 90), (220, 150, 60), (90, 140, 210)

DUST = variant('Crateyard', 'dust', 'Dust (light)', False,
    win=(234, 222, 196), view=(244, 236, 218), surf=(222, 206, 174), text=(40, 30, 20), muted=(120, 100, 76),
    accent=(170, 80, 20), selbg=(110, 74, 40), link=(40, 90, 150), visited=(140, 60, 40), pos=(70, 120, 50), neu=(180, 130, 20), neg=(180, 50, 30),
    line=(196, 178, 140), solid='#d4b88a', title_on=(40, 30, 20), title_off=(164, 148, 120), shadow=(70, 40, 10), band=(226, 210, 178))
NIGHTO = variant('Crateyard', 'nightops', 'Nightops (dark)', True,
    win=(20, 24, 32), view=(12, 15, 21), surf=(30, 36, 48), text=(226, 222, 210), muted=(140, 140, 140),
    accent=HUDC, selbg=(60, 50, 30), link=(130, 180, 240), visited=(230, 160, 110), pos=(140, 200, 110), neu=HUDC, neg=(240, 90, 60),
    line=(0, 0, 0), solid='#161c26', title_on=(236, 230, 214), title_off=(110, 112, 118), shadow=(0, 0, 0), band=(28, 34, 46))
V = (DUST, NIGHTO)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a row of wooden crates along the foot, one 24 px crate after another, each with its X brace"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 7
    out = [band_rect(n, bx0, by0, bw, y, 7, hexp(CRATE, 0.95 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        if base < x0 or base + 12 > x1: continue
        out.append(rect(base, y, 1, 7, hexp(CRATE_D, a)))
        out.append(pth(f'M{base + 1.5:.2f},{y + 0.8:.2f} L{base + 10.5:.2f},{y + 6.2:.2f} M{base + 10.5:.2f},{y + 0.8:.2f} L{base + 1.5:.2f},{y + 6.2:.2f}', stroke=CRATE_D, sw=0.9, sop=0.8 * a))
    out.append(band_rect(n, bx0, by0, bw, y, 0.8, hexp(CRATE_D, a)))
    return out

def btn(P, kind, st, bw, bh):
    """small wooden crates with a stencilled mark; close is stencilled in red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    wood = mix(CRATE, WHITE, 0.2) if hov else CRATE
    out = [rect(cx - 8.6, cy - 8.6, 17.2, 17.2, hexp(CRATE_D, op)), rect(cx - 7.4, cy - 7.4, 14.8, 14.8, hexp(wood, op)),
           rect(cx - 7.4, cy - 7.4, 14.8, 1.6, hexp(CRATE_D, op * 0.8)), rect(cx - 7.4, cy + 5.8, 14.8, 1.6, hexp(CRATE_D, op * 0.8))]
    out.append(glyph(kind, cx, cy, 2.1, (180, 30, 20) if kind == 'close' else (40, 26, 14), op, 1.8))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a stencilled site letter in the top-right corner of popups"""
    if n != 'topright': return []
    cx, cy = x + w_ - 14, y + 13
    return [f'<rect x="{cx - 7:.2f}" y="{cy - 7:.2f}" width="14" height="14" style="fill:none;stroke:{hx(P["muted"])};stroke-width:1.2;stroke-opacity:0.7"/>',
            pth(f'M{cx - 3.6:.2f},{cy + 4:.2f} L{cx:.2f},{cy - 4.4:.2f} L{cx + 3.6:.2f},{cy + 4:.2f} M{cx - 2:.2f},{cy + 1:.2f} L{cx + 2:.2f},{cy + 1:.2f}', stroke=P['muted'], sw=1.4, sop=0.8)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(CRATE, 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(CRATE_D, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=1, fill=hexp(HUDC, 0.16), extra=pill_extra(side, hexp(TEAMT), 3, 0))
    return None

S = dict(name='Crateyard', slug='crateyard', default='dust', aliases='light=dust dark=nightops', variants=V,
         widget=('org.kde.crateyard.round', 'Round', '120,100,480,420'),
         font=('Stardos Stencil', 700, 15, 'stardosstencil', 'StardosStencil-Bold.ttf'),
         wm_font='Stardos Stencil,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Sandstone walls and archways, stacked wooden crates, two bomb sites, a round timer and money.',
         deco_desc='A sand title band over a row of braced wooden crates; small crate buttons, the close stencilled red',
         lnf_desc='A round-based team shooter on a sun-baked desert map: sandstone, crates, bomb sites and a round timer.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=0, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0,
         splash=dict(title='crateyard', sub='round start', style='blocks', letter=6, weight='Font.Bold', size=70),
         icon_cols=[CRATE, SANDC, HUDC, TEAMC])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
