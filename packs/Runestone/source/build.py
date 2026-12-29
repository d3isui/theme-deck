"""Runestone — a grieving father and his son carrying ashes to the highest peak in a frozen Norse world: frost blue and
slate, carved knotwork, runes that glow with a cold blue light, a frosted axe edge and one hard streak of blood red.
Dark 'Frost' by default, light 'Snow'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
FROST, FROST_D, BLOOD, SLATE, BONE, WOOD = (140, 200, 236), (60, 110, 150), (176, 30, 30), (58, 66, 74), (228, 222, 206), (110, 80, 52)

FROSTV = variant('Runestone', 'frost', 'Frost (dark)', True,
    win=(26, 30, 36), view=(16, 19, 24), surf=(38, 44, 52), text=(226, 232, 238), muted=(140, 154, 168),
    accent=FROST, selbg=(150, 28, 28), link=(150, 210, 240), visited=(220, 160, 140), pos=(130, 200, 140), neu=(220, 190, 110), neg=(230, 80, 70),
    line=(0, 0, 0), solid='#1a222c', title_on=(226, 236, 246), title_off=(110, 120, 130), shadow=(0, 6, 14), band=(36, 42, 50), knot=FROST_D)
SNOW = variant('Runestone', 'snow', 'Snow (light)', False,
    win=(236, 238, 240), view=(248, 249, 250), surf=(220, 224, 228), text=(30, 36, 44), muted=(104, 114, 124),
    accent=(150, 28, 28), selbg=(150, 28, 28), link=(40, 100, 140), visited=(110, 70, 40), pos=(40, 120, 70), neu=(160, 120, 30), neg=(180, 40, 30),
    line=(150, 158, 166), solid='#5c6c7c', title_on=(30, 38, 46), title_off=(150, 156, 162), shadow=(30, 40, 50), band=(226, 230, 234), knot=SLATE)
V = (FROSTV, SNOW)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def knotwork(x0, x1, y, h, col, a, origin=0):
    """a plaited knotwork band: two cords crossing on a 12 px pitch"""
    out = []
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        if base < x0 - 0.01 or base + 12 > x1 + 0.01: continue
        out.append(pth(f'M{base:.2f},{y:.2f} C{base + 6:.2f},{y:.2f} {base + 6:.2f},{y + h:.2f} {base + 12:.2f},{y + h:.2f}', stroke=col, sw=1.6, sop=a))
        out.append(pth(f'M{base:.2f},{y + h:.2f} C{base + 6:.2f},{y + h:.2f} {base + 6:.2f},{y:.2f} {base + 12:.2f},{y:.2f}', stroke=col, sw=1.6, sop=a))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a carved knotwork band along the foot with a single blood-red line under it"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    origin = bx0 + bw if nn == 'topleft' else bx0
    return knotwork(x0, x1, by0 + TT - 10, 6, P['knot'], 0.95 * a, origin) + [band_rect(n, bx0, by0, bw, by0 + TT - 2, 2, hexp(BLOOD, a))]

def btn(P, kind, st, bw, bh):
    """carved rune-stones: slate hexagons with a frost-blue rune mark that glows; close bleeds red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    glow = BLOOD if kind == 'close' else FROST
    if hov: glow = mix(glow, WHITE, 0.3)
    hexd = 'M' + ' L'.join(f'{cx + 8.4 * math.cos(math.radians(60 * k)):.2f},{cy + 8.4 * math.sin(math.radians(60 * k)):.2f}' for k in range(6)) + ' Z'
    out = [pth(hexd, fill=SLATE if P['dark'] else (120, 128, 136), op=op), pth(hexd, stroke=glow, sw=1.2, sop=op * 0.8)]
    if hov or prs: out.insert(0, circ(cx, cy, 10, glow, op * 0.25))
    out.append(glyph(kind, cx, cy, 2.6, glow, op, 1.8))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """knotwork along the top of popups"""
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
    origin = x + w_ if n == 'topleft' else x
    return knotwork(x + i0, x + w_ - i1, y + 4, 5, P['knot'], 0.9, origin)

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.4, hexp(FROST if P['dark'] else SLATE, 0.85)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(BLOOD, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(FROST, 0.14), extra=pill_extra(side, hexp(FROST if P['dark'] else BLOOD), 3, 4))
    return None

S = dict(name='Runestone', slug='runestone', default='frost', aliases='dark=frost light=snow', variants=V,
         widget=('org.kde.runestone.stone', 'Stone', '120,100,440,440'),
         font=('Germania One', 400, 15, 'germaniaone', 'GermaniaOne-Regular.ttf'),
         wm_font='Germania One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Frost blue and slate, carved knotwork, runes glowing cold blue and a streak of blood red.',
         deco_desc='A slate title band over carved knotwork and a blood-red line; hexagonal rune-stone buttons that glow',
         lnf_desc='A frozen Norse journey: frost, slate, knotwork, glowing runes and blood red.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=17),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='runestone', sub='to the highest peak', style='bar', letter=6, weight='Font.Normal', size=70),
         icon_cols=[FROST, BLOOD, SLATE, BONE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
