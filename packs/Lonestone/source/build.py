"""Lonestone — a lone rider in a forbidden land of fog and ruins, hunting giants made of stone and moss: bleached ochre
and grey mist, worn granite, moss, a shaft of sword-light and a pale pink grip that fades as your strength runs out.
Light 'Mist' by default, dark 'Dusk'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GRANITE, GRANITE_D, MOSS, GRIP, LIGHT, OCHRE = (150, 146, 136), (88, 86, 80), (110, 124, 84), (236, 150, 170), (250, 244, 220), (196, 168, 116)

MIST = variant('Lonestone', 'mist', 'Mist (light)', False,
    win=(226, 224, 216), view=(238, 236, 230), surf=(210, 207, 198), text=(44, 44, 40), muted=(116, 114, 106),
    accent=(150, 118, 70), selbg=(110, 104, 92), link=(80, 100, 110), visited=(150, 90, 100), pos=(90, 120, 70), neu=(170, 130, 50), neg=(170, 70, 70),
    line=(160, 156, 146), solid='#a8a294', title_on=(56, 54, 48), title_off=(160, 156, 148), shadow=(40, 36, 30), band=(218, 214, 204), stone=GRANITE)
DUSK = variant('Lonestone', 'dusk', 'Dusk (dark)', True,
    win=(36, 34, 32), view=(26, 24, 23), surf=(50, 47, 44), text=(232, 226, 212), muted=(160, 152, 138),
    accent=OCHRE, selbg=(96, 84, 64), link=(170, 190, 200), visited=(230, 170, 180), pos=(150, 180, 120), neu=(220, 190, 110), neg=(220, 110, 100),
    line=(10, 10, 9), solid='#2e2b28', title_on=(236, 226, 204), title_off=(116, 110, 100), shadow=(0, 0, 0), band=(44, 41, 38), stone=GRANITE_D)
V = (MIST, DUSK)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a worn stone lintel: a weathered granite band with moss gathering on its upper edge"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 6, 6, hexp(P['stone'], 0.9 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):   # moss tufts and cracks on a 24 px repeat
        for dx, w_ in ((2, 7), (13, 4), (19, 3)):
            lo, hi = max(x0, base + dx), min(x1, base + dx + w_)
            if hi > lo: out.append(rect(lo, by0 + TT - 7, hi - lo, 2, hexp(MOSS, 0.9 * a)))
        if x0 <= base + 9 and base + 10 <= x1: out.append(rect(base + 9, by0 + TT - 5, 1, 4, hexp((0, 0, 0), 0.25 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """smooth river stones; the close stone is the pale pink of the grip"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        stone, mark = GRIP, (60, 40, 44)
    elif P['dark']:
        stone, mark = mix(GRANITE, WHITE, 0.2), (40, 38, 34)
    else:
        stone, mark = (108, 104, 96), (244, 240, 230)
    if hov: stone = mix(stone, LIGHT, 0.35)
    return (f'<ellipse cx="{cx:.2f}" cy="{cy + 0.8:.2f}" rx="8.6" ry="7.0" style="fill:#000000;fill-opacity:{op * 0.2:.2f}"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="8.4" ry="6.8" style="fill:{hx(stone)};fill-opacity:{op:.2f}"/>'
            f'<ellipse cx="{cx - 2.4:.2f}" cy="{cy - 2.6:.2f}" rx="3.4" ry="1.6" style="fill:#ffffff;fill-opacity:{op * 0.35:.2f}"/>'
            + glyph(kind, cx, cy, 2.4, mark, op, 1.8))

def pop_ex(P, n, x, y, w_, h_):
    """a shaft of sword-light falls across the top-right corner of popups"""
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 6:.2f},{y + 4:.2f} L{x + w_ - 2:.2f},{y + 4:.2f} L{x + 6:.2f},{y + h_:.2f} L{x + 2:.2f},{y + h_:.2f} Z', fill=LIGHT, op=0.5)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.4, hexp(MOSS, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=8, fill=hexp(LIGHT, 0.2 if P['dark'] else 0.5), extra=pill_extra(side, hexp(GRIP), 2, 4))
    return None

S = dict(name='Lonestone', slug='lonestone', default='mist', aliases='light=mist dark=dusk', variants=V,
         widget=('org.kde.lonestone.grip', 'Grip', '120,100,460,400'),
         font=('Tenor Sans', 400, 14, 'tenorsans', 'TenorSans-Regular.ttf'),
         wm_font='Tenor Sans,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Fog, worn granite, moss, a shaft of sword-light and a pale pink grip.',
         deco_desc='A mist-grey title band over a worn granite lintel with moss on it; smooth river-stone buttons',
         lnf_desc='A lone rider in a land of fog and ruins, hunting giants of stone and moss.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=5, rtop=8, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=8, panel_r=8,
         splash=dict(title='lonestone', sub='hold on', style='bar', letter=12, weight='Font.Normal', size=56),
         icon_cols=[GRANITE, MOSS, GRIP, OCHRE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
