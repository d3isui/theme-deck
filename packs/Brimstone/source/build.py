"""Brimstone — a lone marine on a moon base that has opened a door to hell: a brown-grey stone status bar with fat red
digits, rivets, hazard keycards in red, yellow and blue, molten lava and a flickering firelight glow.
Dark 'Inferno' by default, light 'Base' (the grey-tan tech base before it fell)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
DIGIT, LAVA, EMBER, STONE, STONE_D, CARD_B, CARD_Y = (210, 30, 20), (250, 120, 20), (255, 200, 60), (116, 104, 88), (60, 52, 44), (40, 70, 220), (230, 200, 30)

INF = variant('Brimstone', 'inferno', 'Inferno (dark)', True,
    win=(28, 20, 18), view=(18, 12, 11), surf=(42, 30, 26), text=(236, 220, 200), muted=(160, 136, 120),
    accent=LAVA, selbg=(150, 24, 16), link=(250, 160, 80), visited=(220, 120, 140), pos=(140, 200, 80), neu=EMBER, neg=(240, 50, 30),
    line=(0, 0, 0), solid='#1c1210', title_on=(255, 226, 190), title_off=(120, 96, 84), shadow=(10, 0, 0), band=(40, 30, 26), stone=STONE_D, flame=LAVA)
BASE = variant('Brimstone', 'base', 'Base (light)', False,
    win=(210, 204, 192), view=(226, 222, 212), surf=(194, 186, 172), text=(34, 28, 24), muted=(106, 96, 86),
    accent=(170, 30, 20), selbg=(150, 30, 20), link=(140, 50, 20), visited=(110, 60, 90), pos=(60, 110, 40), neu=(170, 120, 20), neg=(180, 30, 20),
    line=(150, 140, 126), solid='#746858', title_on=(34, 28, 24), title_off=(150, 142, 130), shadow=(30, 20, 10), band=(196, 188, 174), stone=STONE, flame=DIGIT)
V = (INF, BASE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a stone ledge along the foot with tongues of fire licking up from it, one big and one small per 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 4
    out = [band_rect(n, bx0, by0, bw, y, 4, hexp(P['stone'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for dx, w_, h in ((2, 10, 7), (14, 7, 4)):
            l, r = base + dx, base + dx + w_
            if l < x0 or r > x1: continue
            m = (l + r) / 2
            out.append(pth(f'M{l:.2f},{y:.2f} Q{l + 1:.2f},{y - h * 0.5:.2f} {m:.2f},{y - h:.2f} Q{r - 1:.2f},{y - h * 0.5:.2f} {r:.2f},{y:.2f} Z', fill=P['flame'], op=0.85 * a))
            out.append(pth(f'M{l + 2:.2f},{y:.2f} Q{m:.2f},{y - h * 0.6:.2f} {r - 2:.2f},{y:.2f} Z', fill=EMBER, op=0.8 * a))
    return out

def btn(P, kind, st, bw, bh):
    """hazard keycards: blue maximises, yellow minimises, red closes — each a small card with a stripe"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'close': DIGIT, 'maximize': CARD_B, 'restore': CARD_B, 'minimize': CARD_Y}.get(kind, STONE)
    if hov: col = mix(col, WHITE, 0.25)
    out = [rr(cx - 7.4, cy - 8.4, 14.8, 16.8, 2, (0, 0, 0), op * 0.5),
           rr(cx - 7, cy - 8, 14, 16, 2, col, op),
           rect(cx - 7, cy - 5, 14, 2.2, hexp((255, 255, 255), op * 0.5))]
    out.append(glyph(kind, cx, cy + 2, 2.2, (255, 255, 255) if kind != 'minimize' else (30, 20, 10), op, 1.8))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a strip of lava along the top of popups"""
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
    return [rect(x + i0, y + 2, w_ - i0 - i1, 2.5, hexp(P['flame'], 0.85))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 4 if n == 'topleft' else 0; i1 = 4 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(P['stone'], 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(P['flame'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=2, fill=hexp(LAVA, 0.16), extra=pill_extra(side, hexp(P['flame']), 4, 1))
    return None

S = dict(name='Brimstone', slug='brimstone', default='inferno', aliases='dark=inferno light=base', variants=V,
         widget=('org.kde.brimstone.statusbar', 'Statusbar', '120,100,520,340'),
         font=('Metal Mania', 400, 15, 'metalmania', 'MetalMania-Regular.ttf'),
         wm_font='Metal Mania,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Brown-grey stone, fat red digits, hazard keycards, lava and flickering firelight.',
         deco_desc='A stone title band with tongues of fire along its ledge; red, yellow and blue keycard buttons',
         lnf_desc='A moon base that opened a door to hell: stone, red digits, keycards, lava and firelight.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=17),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='brimstone', sub='the gate is open', style='blocks', letter=4, weight='Font.Normal', size=72),
         icon_cols=[DIGIT, LAVA, STONE, CARD_B])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
