"""Curtaincall — an eight-bit platformer staged like a children's play: red velvet curtains with gold fringe, a checkered
floor, painted wooden scenery bolted to the backdrop, chunky bolted blocks in candy colours and a run meter of arrows.
Light 'Matinee' by default (cream stage under the lights), dark 'Airship' (night sky, wood planks and brass bolts)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
VELVET, FRINGE, BLK_O, BLK_C, BLK_G, BOLT = (190, 30, 40), (240, 196, 70), (240, 150, 60), (90, 190, 220), (110, 190, 80), (40, 30, 30)

MAT = variant('Curtaincall', 'matinee', 'Matinee (light)', False,
    win=(250, 240, 220), view=(255, 250, 238), surf=(240, 226, 200), text=(36, 24, 24), muted=(130, 106, 96),
    accent=VELVET, selbg=(60, 110, 200), link=(40, 90, 190), visited=(150, 60, 140), pos=(60, 140, 50), neu=(200, 140, 20), neg=VELVET,
    line=(210, 190, 160), solid='#f0dcb4', title_on=(36, 24, 24), title_off=(176, 156, 140), shadow=(80, 30, 20), band=(248, 234, 208), fringe=FRINGE)
AIR = variant('Curtaincall', 'airship', 'Airship (dark)', True,
    win=(30, 24, 30), view=(18, 14, 20), surf=(44, 34, 42), text=(240, 228, 214), muted=(160, 140, 136),
    accent=FRINGE, selbg=(150, 30, 40), link=(140, 200, 240), visited=(240, 150, 200), pos=(140, 210, 110), neu=FRINGE, neg=(240, 70, 70),
    line=(0, 0, 0), solid='#22182a', title_on=(246, 232, 210), title_off=(120, 104, 110), shadow=(0, 0, 0), band=(44, 32, 36), fringe=FRINGE)
V = (MAT, AIR)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a velvet valance along the foot: a swag of red curtain every 12 px with gold fringe below it"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 9
    out = [band_rect(n, bx0, by0, bw, y, 3, hexp(VELVET, a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        if base < x0 or base + 12 > x1: continue
        out.append(pth(f'M{base:.2f},{y + 3:.2f} Q{base + 6:.2f},{y + 9:.2f} {base + 12:.2f},{y + 3:.2f} Z', fill=VELVET, op=a))
        for j in range(4):
            fx = base + 1.5 + j * 3
            out.append(rect(fx, y + 3 + 6 * (1 - ((fx - base - 6) / 6) ** 2) * 0.95, 1, 2, hexp(P['fringe'], a)))
    return out

def btn(P, kind, st, bw, bh):
    """chunky bolted blocks in candy colours — green minimises, cyan maximises, orange closes — a screw in each corner"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'minimize': BLK_G, 'maximize': BLK_C, 'restore': BLK_C}.get(kind, BLK_O)
    if hov: col = mix(col, WHITE, 0.25)
    dy = 1 if prs else 0
    out = [rr(cx - 8.6, cy - 8.6 + 1.6, 17.2, 17.2, 2.4, (20, 14, 14), op * 0.7), rr(cx - 8.6, cy - 8.6 + dy, 17.2, 17.2, 2.4, BOLT, op),
           rr(cx - 7.4, cy - 7.4 + dy, 14.8, 14.8, 1.6, col, op), rect(cx - 7.4, cy - 7.4 + dy, 14.8, 2, hexp(WHITE, op * 0.35))]
    for sx in (-1, 1):
        for sy in (-1, 1): out.append(circ(cx + sx * 5, cy + sy * 5 + dy, 0.9, BOLT, op))
    out.append(glyph(kind, cx, cy + dy, 2.0, (255, 255, 255), op, 1.7))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """little curtain tie-backs in the top corners of popups"""
    if n == 'topleft': return [pth(f'M{x + 2:.2f},{y + 2:.2f} L{x + 14:.2f},{y + 2:.2f} Q{x + 6:.2f},{y + 10:.2f} {x + 4:.2f},{y + 24:.2f} L{x + 2:.2f},{y + 24:.2f} Z', fill=VELVET, op=0.85), circ(x + 7, y + 12, 1.8, FRINGE, 0.9)]
    if n == 'topright': return [pth(f'M{x + w_ - 2:.2f},{y + 2:.2f} L{x + w_ - 14:.2f},{y + 2:.2f} Q{x + w_ - 6:.2f},{y + 10:.2f} {x + w_ - 4:.2f},{y + 24:.2f} L{x + w_ - 2:.2f},{y + 24:.2f} Z', fill=VELVET, op=0.85), circ(x + w_ - 7, y + 12, 1.8, FRINGE, 0.9)]
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(VELVET, 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1.4, hexp(FRINGE, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(FRINGE, 0.2), extra=pill_extra(side, hexp(VELVET if not P['dark'] else FRINGE), 3, 2))
    return None

S = dict(name='Curtaincall', slug='curtaincall', default='matinee', aliases='light=matinee dark=airship', variants=V,
         widget=('org.kde.curtaincall.stage', 'Stage', '120,100,460,420'),
         font=('Bigshot One', 400, 14, 'bigshotone', 'BigshotOne-Regular.ttf'),
         wm_font='Bigshot One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Red velvet curtains with gold fringe, a checkered floor and bolted blocks in candy colours.',
         deco_desc='A cream title band with a velvet valance and gold fringe along its foot; chunky bolted block buttons',
         lnf_desc='An eight-bit platformer staged like a children\'s play: velvet curtains, checkered floor, bolted blocks.',
         geo=dict(title_edge=(5, 13), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='curtaincall', sub='the show is about to begin', style='blocks', letter=2, weight='Font.Normal', size=64),
         icon_cols=[VELVET, FRINGE, BLK_C, BLK_G])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
