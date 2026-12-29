"""Vigilante — a masked vigilante and an agent of chaos fighting over a rotten city: gunmetal blue skyscrapers at night, a
building burning in the shape of something, shattered glass, smoke, and a searchlight scraping the low clouds.
Dark 'Midnight' by default, light 'Steel' (the cold grey of the same city by day)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
NIGHTV, STEELV, FIREV, EMBERV, GLASSV, CHAOS = (14, 20, 30), (90, 104, 120), (240, 110, 30), (255, 190, 80), (150, 180, 210), (90, 150, 70)

MID = variant('Vigilante', 'midnight', 'Midnight (dark)', True,
    win=(16, 20, 28), view=(8, 11, 16), surf=(26, 32, 42), text=(214, 222, 232), muted=(116, 130, 146),
    accent=FIREV, selbg=(40, 56, 80), link=GLASSV, visited=(210, 150, 110), pos=(140, 190, 130), neu=EMBERV, neg=(230, 80, 50),
    line=(0, 0, 0), solid='#0e141c', title_on=(226, 232, 240), title_off=(90, 102, 118), shadow=(0, 0, 4), band=(22, 28, 38), sky=(40, 52, 70))
STEEL = variant('Vigilante', 'steel', 'Steel (light)', False,
    win=(220, 224, 228), view=(236, 238, 241), surf=(204, 210, 216), text=(20, 26, 34), muted=(96, 106, 118),
    accent=(200, 80, 20), selbg=(50, 66, 90), link=(40, 80, 130), visited=(150, 80, 40), pos=(50, 120, 60), neu=(180, 120, 20), neg=(190, 50, 30),
    line=(170, 176, 184), solid='#7a8694', title_on=(20, 26, 34), title_off=(150, 156, 164), shadow=(10, 16, 24), band=(210, 214, 220), sky=(120, 132, 146))
V = (MID, STEEL)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a night skyline along the foot: towers of varied height every 6 px with a few lit windows, and one burning"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    base = by0 + TT
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    hs = [5, 9, 6, 11]
    out = []
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 5 > x1: continue
        i = int(round((t - origin) / 6)) % 4
        h = hs[i]
        out.append(rect(t, base - h, 5, h, hexp(P['sky'], 0.95 * a)))
        out.append(rect(t + 1, base - h + 2, 1, 1, hexp(EMBERV, 0.7 * a)))
        if i == 3: out.append(rect(t + 1, base - h - 2, 3, 2, hexp(FIREV, 0.9 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """armour plates cut at sharp angles in gunmetal; close glows with fire"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    plate = (52, 62, 76) if P['dark'] else (96, 108, 122)
    if kind == 'close': plate = FIREV if hov else mix(FIREV, (0, 0, 0), 0.25)
    elif hov: plate = mix(plate, GLASSV, 0.35)
    d = f'M{cx - 8:.2f},{cy - 6:.2f} L{cx - 3:.2f},{cy - 8.6:.2f} L{cx + 8:.2f},{cy - 8.6:.2f} L{cx + 8:.2f},{cy + 6:.2f} L{cx + 3:.2f},{cy + 8.6:.2f} L{cx - 8:.2f},{cy + 8.6:.2f} Z'
    return pth(d, fill=plate, op=op) + pth(d, stroke=(0, 0, 0), sw=0.8, sop=op * 0.6) + glyph(kind, cx, cy, 2.0, (236, 240, 246), op, 1.6)

def pop_ex(P, n, x, y, w_, h_):
    """a crack running across the glass at the top-right corner of popups"""
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 4:.2f},{y + 4:.2f} L{x + w_ - 12:.2f},{y + 10:.2f} L{x + w_ - 10:.2f},{y + 16:.2f} L{x + w_ - 20:.2f},{y + 22:.2f} M{x + w_ - 12:.2f},{y + 10:.2f} L{x + w_ - 22:.2f},{y + 8:.2f}',
                stroke=GLASSV, sw=0.8, sop=0.6)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(P['sky'], 0.95)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(FIREV, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=1, fill=hexp(FIREV, 0.14), extra=pill_extra(side, hexp(FIREV), 3, 0))
    return None

S = dict(name='Vigilante', slug='vigilante', default='midnight', aliases='dark=midnight light=steel', variants=V,
         widget=('org.kde.vigilante.skyline', 'Skyline', '120,100,460,440'),
         font=('Big Shoulders Display', 800, 15, 'bigshoulders', 'BigShouldersDisplay[wght].ttf'),
         wm_font='Big Shoulders Display,12,-1,5,800,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Gunmetal skyscrapers at night, a burning building, shattered glass, smoke and a searchlight.',
         deco_desc='A night-blue title band over a city skyline with lit windows and a tower on fire; angled armour-plate buttons',
         lnf_desc='A masked vigilante and an agent of chaos fighting over a rotten city at night.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=1, title_size=17),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='vigilante', sub='the city never sleeps', style='bar', letter=10, weight='Font.ExtraBold', size=70),
         icon_cols=[FIREV, STEELV, GLASSV, NIGHTV])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
