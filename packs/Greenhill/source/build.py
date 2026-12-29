"""Greenhill — a small, comfortable people who live in round-doored homes dug into green hills, and the long walk east
that begins when one of them inherits a plain gold ring: grass and garden green, brass, warm wood, pipe smoke, a gold glint,
and the cold blue light of elven silver in dark mines. Light 'Shire' by default, dark 'Mines'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GRASSG, DOORG, BRASSG, WOODG, RINGG, ELVEN = (110, 160, 70), (40, 100, 60), (210, 170, 70), (120, 80, 46), (230, 190, 60), (140, 190, 240)

SHIRE = variant('Greenhill', 'shire', 'Shire (light)', False,
    win=(240, 236, 216), view=(248, 246, 232), surf=(226, 222, 196), text=(44, 40, 26), muted=(118, 112, 88),
    accent=(60, 120, 60), selbg=(60, 110, 60), link=(50, 100, 60), visited=(130, 90, 40), pos=(60, 130, 50), neu=(180, 130, 30), neg=(170, 50, 30),
    line=(196, 190, 160), solid='#9cc070', title_on=(44, 40, 26), title_off=(160, 154, 130), shadow=(40, 50, 20), band=(232, 228, 204), hill=GRASSG)
MINES = variant('Greenhill', 'mines', 'Mines (dark)', True,
    win=(20, 22, 26), view=(12, 13, 16), surf=(32, 34, 40), text=(222, 228, 236), muted=(128, 138, 150),
    accent=ELVEN, selbg=(40, 60, 90), link=ELVEN, visited=(220, 190, 110), pos=(140, 200, 140), neu=RINGG, neg=(220, 90, 70),
    line=(0, 0, 0), solid='#16181c', title_on=(230, 236, 244), title_off=(96, 104, 116), shadow=(0, 0, 6), band=(28, 30, 36), hill=(60, 68, 82))
V = (SHIRE, MINES)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """rolling green hills along the foot with a little round door dug into every other one"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    out = []
    for base in range(int(k0), int(x1) + 12, 12):
        if base < x0 or base + 12 > x1: continue
        i = int(round((base - origin) / 12))
        h = 7 if i % 2 == 0 else 5
        out.append(pth(f'M{base:.2f},{yb:.2f} Q{base + 6:.2f},{yb - h * 1.6:.2f} {base + 12:.2f},{yb:.2f} Z', fill=P['hill'], op=0.95 * a))
        if i % 2 == 0:
            out.append(circ(base + 6, yb - 1.6, 2, DOORG if not P['dark'] else ELVEN, a))
            out.append(circ(base + 6, yb - 1.6, 0.5, BRASSG, a))
    return out

def btn(P, kind, st, bw, bh):
    """round green doors with a brass knob in the middle; the close is a plain gold ring"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        col = (255, 220, 110) if hov else RINGG
        return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="6.2" style="fill:none;stroke:{hx(col)};stroke-width:2.6;stroke-opacity:{op:.2f}"/>'
                + circ(cx - 2.4, cy - 3.6, 1, WHITE, op * 0.8))
    door = DOORG if not hov else (60, 140, 80)
    return (circ(cx, cy, 8.4, WOODG, op) + circ(cx, cy, 7.2, door, op)
            + circ(cx + 4.6, cy + 0.6, 1.1, BRASSG, op) + glyph(kind, cx - 0.6, cy, 1.8, (244, 236, 210), op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    """a curl of pipe smoke at the top-right of popups"""
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 12:.2f},{y + 22:.2f} Q{x + w_ - 20:.2f},{y + 14:.2f} {x + w_ - 12:.2f},{y + 10:.2f} T{x + w_ - 14:.2f},{y + 2:.2f}', stroke=P['muted'], sw=1.2, sop=0.5)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(P['hill'], 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(BRASSG, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(GRASSG if not P['dark'] else ELVEN, 0.16), extra=pill_extra(side, hexp(RINGG), 3, 3))
    return None

S = dict(name='Greenhill', slug='greenhill', default='shire', aliases='light=shire dark=mines', variants=V,
         widget=('org.kde.greenhill.hill', 'Hill', '120,100,460,420'),
         font=('Amarante', 400, 15, 'amarante', 'Amarante-Regular.ttf'),
         wm_font='Amarante,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Grass and garden green, round doors and brass, warm wood, pipe smoke, a gold glint and elven blue.',
         deco_desc='A warm title band over rolling green hills with round doors dug into them; round door buttons and a gold-ring close',
         lnf_desc='Round-doored homes in green hills, and a long walk east that begins with a plain gold ring.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=5, rtop=10, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=10, panel_r=10,
         splash=dict(title='greenhill', sub='a long walk east', style='dots', letter=4, weight='Font.Normal', size=64),
         icon_cols=[GRASSG, DOORG, RINGG, ELVEN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
