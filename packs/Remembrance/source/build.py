"""Remembrance — a businessman who spent his fortune saving the lives of the people on his list: stark black and white,
typewritten names on onion-skin paper, the single colour of a small red coat, and memorial candles burning in the dark.
Quiet and restrained on purpose. Light 'Ash' by default (grey paper and ink), dark 'Candle'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INKR, PAPERR, GREYR, REDCOAT, FLAME_ = (30, 30, 30), (226, 224, 218), (130, 130, 128), (170, 30, 34), (250, 200, 110)

ASH = variant('Remembrance', 'ash', 'Ash (light)', False,
    win=(224, 224, 220), view=(236, 236, 232), surf=(210, 210, 206), text=INKR, muted=(104, 104, 102),
    accent=REDCOAT, selbg=(70, 70, 70), link=(60, 60, 60), visited=(100, 100, 100), pos=(80, 100, 80), neu=(130, 120, 90), neg=REDCOAT,
    line=(176, 176, 172), solid='#9c9c98', title_on=INKR, title_off=(156, 156, 152), shadow=(0, 0, 0), band=(216, 216, 212), rule=(150, 150, 146))
CANDLE = variant('Remembrance', 'candle', 'Candle (dark)', True,
    win=(18, 18, 18), view=(10, 10, 10), surf=(30, 30, 30), text=(222, 222, 218), muted=(130, 130, 128),
    accent=(200, 70, 70), selbg=(60, 60, 60), link=(200, 200, 196), visited=(160, 160, 156), pos=(160, 180, 160), neu=FLAME_, neg=(210, 80, 80),
    line=(0, 0, 0), solid='#121212', title_on=(232, 232, 228), title_off=(100, 100, 98), shadow=(0, 0, 0), band=(24, 24, 24), rule=(90, 90, 88))
V = (ASH, CANDLE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a single typewritten rule along the foot, the dashes of a typed list, one 6 px dash at a time"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 3
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    out = []
    for t in range(int(k0), int(x1) + 6, 6):
        if t + 1 < x0 or t + 5 > x1: continue
        out.append(rect(t + 1, y, 4, 0.9, hexp(P['rule'], 0.9 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """plain grey discs like typewriter keys; close is the one red key"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        col = mix(REDCOAT, WHITE, 0.2) if hov else REDCOAT
        return circ(cx, cy, 7.4, col, op) + glyph(kind, cx, cy, 1.8, (240, 236, 232), op, 1.4)
    rim = (60, 60, 60) if not P['dark'] else (170, 170, 166)
    face = (240, 240, 236) if not P['dark'] else (44, 44, 44)
    if hov: face = mix(face, (128, 128, 128), 0.2)
    return circ(cx, cy, 7.6, rim, op) + circ(cx, cy, 6.4, face, op) + glyph(kind, cx, cy, 1.8, rim, op, 1.4)

def pop_ex(P, n, x, y, w_, h_):
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['rule'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=1, fill=hexp(GREYR, 0.16), extra=pill_extra(side, hexp(REDCOAT), 2, 0))
    return None

S = dict(name='Remembrance', slug='remembrance', default='ash', aliases='light=ash dark=candle', variants=V,
         widget=('org.kde.remembrance.candles', 'Candles', '120,100,440,420'),
         font=('Libre Caslon Text', 400, 14, 'librecaslon', 'LibreCaslonText[wght].ttf'),
         wm_font='Libre Caslon Text,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Stark black and white, typewritten lists on thin paper, one small red accent and candlelight.',
         deco_desc='A grey title band over a single typewritten dashed rule; plain typewriter-key buttons and one red key to close',
         lnf_desc='A list that saved lives, told in black and white with one small red accent and candlelight.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=5, rtop=0, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0,
         splash=dict(title='remembrance', sub='', style='dots', letter=8, weight='Font.Normal', size=52),
         icon_cols=[INKR, GREYR, REDCOAT, FLAME_])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
