"""Standoff — three gunslingers chasing buried gold through a war-torn frontier, ending in a three-way duel inside a
circular cemetery: an Italian-made poster of scorched yellow-orange, flat black silhouettes, sun-cracked desert, a poncho
stripe, cartridge belts and a chiming pocket watch. Light 'Noon' by default, dark 'Cemetery' (cold dusk among the graves)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SUNO, SUNY, BLKS, BLOOD, BRASSO, PONCHO = (232, 120, 40), (244, 196, 70), (24, 18, 14), (170, 30, 24), (200, 160, 80), (120, 90, 50)

NOON = variant('Standoff', 'noon', 'Noon (light)', False,
    win=(244, 222, 170), view=(250, 236, 200), surf=(234, 206, 146), text=BLKS, muted=(120, 90, 54),
    accent=BLOOD, selbg=(160, 70, 26), link=(130, 50, 20), visited=(110, 60, 40), pos=(80, 110, 40), neu=(190, 120, 20), neg=BLOOD,
    line=(206, 176, 120), solid='#e89c3c', title_on=BLKS, title_off=(170, 140, 100), shadow=(90, 40, 10), band=(240, 212, 150), belt=PONCHO)
CEM = variant('Standoff', 'cemetery', 'Cemetery (dark)', True,
    win=(30, 24, 22), view=(18, 14, 13), surf=(44, 36, 32), text=(240, 226, 200), muted=(160, 136, 110),
    accent=SUNO, selbg=(120, 40, 20), link=(240, 190, 120), visited=(220, 140, 110), pos=(160, 180, 110), neu=SUNY, neg=(230, 70, 50),
    line=(0, 0, 0), solid='#241c1a', title_on=(246, 232, 206), title_off=(120, 100, 86), shadow=(0, 0, 0), band=(40, 32, 29), belt=(100, 76, 48))
V = (NOON, CEM)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a leather cartridge belt along the foot, a brass shell standing in a loop every 6 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 5
    out = [band_rect(n, bx0, by0, bw, y, 5, hexp(P['belt'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        if t + 1.5 < x0 or t + 4.5 > x1: continue
        out.append(rect(t + 1.5, y - 3, 3, 5, hexp(BRASSO, a)))
        out.append(rect(t + 1.5, y - 3.6, 3, 1, hexp((150, 110, 60), a)))
    return out

def btn(P, kind, st, bw, bh):
    """spur rowels: a spiked brass wheel; close is a rowel stained red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = BLOOD if kind == 'close' else BRASSO
    if hov: col = mix(col, WHITE, 0.3)
    pts = []
    for k in range(16):
        r = 8.6 if k % 2 == 0 else 5.4
        a_ = math.radians(22.5 * k)
        pts.append(f'{cx + r * math.cos(a_):.2f},{cy + r * math.sin(a_):.2f}')
    return pth('M' + ' L'.join(pts) + ' Z', fill=col, op=op) + circ(cx, cy, 4.4, BLKS, op) + glyph(kind, cx, cy, 1.5, col, op, 1.2)

def pop_ex(P, n, x, y, w_, h_):
    """a poncho stripe across the top of popups"""
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
    return [rect(x + i0, y + 3, w_ - i0 - i1, 1.4, hexp(BLOOD, 0.7)), rect(x + i0, y + 5, w_ - i0 - i1, 1, hexp(SUNY, 0.7))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(BLOOD, 0.9)), rect(x + i0, y + 3, w_ - i0 - i1, 1.4, hexp(SUNY, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=1, fill=hexp(SUNO, 0.18), extra=pill_extra(side, hexp(BLOOD), 3, 0))
    return None

S = dict(name='Standoff', slug='standoff', default='noon', aliases='light=noon dark=cemetery', variants=V,
         widget=('org.kde.standoff.circle', 'Circle', '120,100,460,440'),
         font=('Smokum', 400, 15, 'smokum', 'Smokum-Regular.ttf'),
         wm_font='Smokum,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Scorched yellow-orange, flat black silhouettes, cracked desert, cartridge belts and a pocket watch.',
         deco_desc='A sun-scorched title band over a leather cartridge belt; spiked brass spur-rowel buttons, the close stained red',
         lnf_desc='Three gunslingers, buried gold and a three-way duel in a circular cemetery, on an Italian poster.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=1, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='standoff', sub='three ways to split it', style='bar', letter=8, weight='Font.Normal', size=70),
         icon_cols=[SUNO, BLKS, BLOOD, SUNY])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
