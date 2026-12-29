"""Pitlane — a sixteen-bit go-kart grand prix: chunky karts on flat tracks, checkered flags, red-and-white kerbs, a row of
start lights, spinning item boxes, coins and big bold place numbers. Light 'Raceday' by default (green grass and blue
sky), dark 'Starway' (a rainbow track floating in the night)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
KERB_R, KERB_W, ASPH, GRASSK, COIN, LIGHT_R, LIGHT_Y, LIGHT_G = (220, 40, 40), (250, 250, 250), (90, 90, 100), (70, 170, 60), (250, 200, 30), (230, 40, 40), (250, 200, 30), (60, 200, 70)
RAINBOW = [(230, 60, 60), (250, 150, 40), (250, 220, 60), (80, 200, 90), (70, 150, 240), (150, 90, 220)]

RACE = variant('Pitlane', 'raceday', 'Raceday (light)', False,
    win=(238, 242, 236), view=(250, 252, 248), surf=(222, 230, 218), text=(24, 26, 30), muted=(100, 106, 110),
    accent=(210, 40, 40), selbg=(40, 120, 210), link=(30, 100, 200), visited=(150, 60, 160), pos=(50, 150, 50), neu=(210, 150, 0), neg=(210, 40, 40),
    line=(180, 190, 176), solid='#58b44a', title_on=(24, 26, 30), title_off=(150, 156, 150), shadow=(20, 40, 20), band=(232, 238, 228))
STAR = variant('Pitlane', 'starway', 'Starway (dark)', True,
    win=(16, 14, 36), view=(8, 8, 22), surf=(28, 24, 56), text=(240, 238, 255), muted=(150, 146, 190),
    accent=COIN, selbg=(120, 60, 200), link=(130, 190, 255), visited=(240, 150, 220), pos=(110, 220, 110), neu=COIN, neg=(250, 80, 80),
    line=(0, 0, 0), solid='#141030', title_on=(244, 242, 255), title_off=(110, 106, 150), shadow=(0, 0, 10), band=(24, 20, 50))
V = (RACE, STAR)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a racing kerb along the foot — red and white blocks every 6 px — or, in Starway, a six-colour rainbow strip"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 5
    out = []
    if P['dark']:
        for i, col in enumerate(RAINBOW):
            out.append(band_rect(n, bx0, by0, bw, y - 1 + i, 1, hexp(col, 0.95 * a)))
        return out
    out.append(band_rect(n, bx0, by0, bw, y, 5, hexp(KERB_W, a)))
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        l, r = max(x0, base), min(x1, base + 6)
        if r > l: out.append(rect(l, y, r - l, 5, hexp(KERB_R, a)))
    return out

def btn(P, kind, st, bw, bh):
    """start lights in a black housing: amber minimises, green maximises, red closes"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'minimize': LIGHT_Y, 'maximize': LIGHT_G, 'restore': LIGHT_G}.get(kind, LIGHT_R)
    lamp = col if (hov or prs) else mix(col, (0, 0, 0), 0.15)
    out = [rr(cx - 9, cy - 9, 18, 18, 4, (26, 26, 30), op)]
    if hov or prs: out.append(circ(cx, cy, 9, col, op * 0.35))
    out += [circ(cx, cy, 6.6, lamp, op), circ(cx - 2, cy - 2, 2, WHITE, op * 0.6)]
    out.append(glyph(kind, cx, cy, 1.9, (255, 255, 255) if kind != 'minimize' else (40, 30, 0), op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small checkered flag in the top-right corner of popups"""
    if n != 'topright': return []
    fx, fy = x + w_ - 22, y + 6
    out = [rect(fx - 1, fy, 1.2, 14, hexp(P['text'], 0.8))]
    for r in range(3):
        for c in range(4):
            out.append(rect(fx + c * 3, fy + r * 3, 3, 3, hexp((20, 20, 20) if (r + c) % 2 else (250, 250, 250), 0.9)))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        if P['dark']:
            return [rect(x + i0, y + 1 + i * 0.8, w_ - i0 - i1, 0.8, hexp(col, 0.95)) for i, col in enumerate(RAINBOW)]
        return [rect(x + i0, y + 1, w_ - i0 - i1, 4, hexp(KERB_R, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=4, fill=hexp(COIN, 0.18), extra=pill_extra(side, hexp(KERB_R if not P['dark'] else COIN), 3, 2))
    return None

S = dict(name='Pitlane', slug='pitlane', default='raceday', aliases='light=raceday dark=starway', variants=V,
         widget=('org.kde.pitlane.lap', 'Lap', '120,100,460,420'),
         font=('Chango', 400, 13, 'chango', 'Chango-Regular.ttf'),
         wm_font='Chango,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Chunky karts, checkered flags, red-and-white kerbs, start lights, coins and a rainbow track.',
         deco_desc='A light title band over a red-and-white racing kerb (a rainbow strip in Starway); start-light buttons',
         lnf_desc='A sixteen-bit go-kart grand prix: kerbs, checkered flags, start lights, coins and a rainbow track.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=4, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=4, panel_r=4,
         splash=dict(title='pitlane', sub='ready, set', style='blocks', letter=2, weight='Font.Normal', size=60),
         icon_cols=[KERB_R, COIN, GRASSK, RAINBOW[4]])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
