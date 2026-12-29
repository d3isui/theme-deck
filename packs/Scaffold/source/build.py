"""Scaffold — a famous film director with nothing left to say, hiding at a spa from his producers, his women and his own
half-built spaceship set, until everyone from his life joins hands in a circus parade: crisp black-and-white, white linen
in hard sunlight, the steel lattice of a launch tower, a bowler hat and a ringmaster's drum. Light 'Piazza' by default,
dark 'Circo' (night circus under a single spotlight)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INKS, LINEN, STEELS, SPOT, DRUMR, GREYS = (16, 16, 16), (244, 242, 236), (90, 90, 92), (250, 246, 230), (180, 30, 30), (150, 150, 148)

PIAZ = variant('Scaffold', 'piazza', 'Piazza (light)', False,
    win=(238, 238, 234), view=(248, 248, 246), surf=(222, 222, 218), text=INKS, muted=(104, 104, 102),
    accent=(30, 30, 30), selbg=(40, 40, 40), link=(50, 50, 60), visited=(100, 100, 100), pos=(70, 100, 70), neu=(140, 120, 70), neg=DRUMR,
    line=(184, 184, 180), solid='#d8d8d4', title_on=INKS, title_off=(156, 156, 152), shadow=(0, 0, 0), band=(230, 230, 226), truss=STEELS)
CIRCO = variant('Scaffold', 'circo', 'Circo (dark)', True,
    win=(20, 20, 20), view=(10, 10, 10), surf=(34, 34, 34), text=(236, 236, 232), muted=(140, 140, 136),
    accent=SPOT, selbg=(70, 70, 70), link=(210, 210, 206), visited=(170, 170, 166), pos=(170, 190, 170), neu=(210, 190, 140), neg=(220, 80, 80),
    line=(0, 0, 0), solid='#121212', title_on=(244, 244, 240), title_off=(104, 104, 100), shadow=(0, 0, 0), band=(28, 28, 28), truss=(170, 170, 166))
V = (PIAZ, CIRCO)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the steel lattice of a launch tower along the foot: two chords with a zigzag web, one diagonal every 6 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 7
    out = [band_rect(n, bx0, by0, bw, y, 0.9, hexp(P['truss'], a)), band_rect(n, bx0, by0, bw, y + 6, 0.9, hexp(P['truss'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 6 > x1: continue
        up = int(round((t - origin) / 6)) % 2 == 0
        out.append(pth(f'M{t:.2f},{y + (6 if up else 0.5):.2f} L{t + 6:.2f},{y + (0.5 if up else 6):.2f}', stroke=P['truss'], sw=0.8, sop=0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """circus drums seen from the side, with a zigzag cord; close is the red drum"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    shell = DRUMR if kind == 'close' else ((40, 40, 40) if not P['dark'] else (200, 200, 196))
    if hov: shell = mix(shell, (128, 128, 128), 0.3)
    head = LINEN
    out = [rect(cx - 8, cy - 5, 16, 11, hexp(shell, op)), f'<ellipse cx="{cx:.2f}" cy="{cy - 5:.2f}" rx="8" ry="2.6" style="fill:{hx(head)};fill-opacity:{op:.2f}"/>',
           pth(' '.join(f'M{cx - 8 + k * 4:.2f},{cy - 3:.2f} L{cx - 6 + k * 4:.2f},{cy + 5:.2f} L{cx - 4 + k * 4:.2f},{cy - 3:.2f}' for k in range(4)), stroke=head, sw=0.7, sop=op * 0.8)]
    out.append(glyph(kind, cx, cy - 5, 1.4, INKS, op, 1.2))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['truss'], 0.9)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(P['truss'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=0, fill=hexp(GREYS, 0.2), extra=pill_extra(side, hexp(DRUMR), 2, 0))
    return None

S = dict(name='Scaffold', slug='scaffold', default='piazza', aliases='light=piazza dark=circo', variants=V,
         widget=('org.kde.scaffold.ring', 'Ring', '120,100,460,440'),
         font=('DM Serif Display', 400, 15, 'dmserifdisplay', 'DMSerifDisplay-Regular.ttf'),
         wm_font='DM Serif Display,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Crisp black and white, white linen in hard sunlight, a launch-tower lattice and a circus drum.',
         deco_desc='A white title band over the steel lattice of a launch tower; circus-drum buttons, the close drum red',
         lnf_desc='A director with nothing left to say, a half-built spaceship set and a circus parade in black and white.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=0, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0,
         splash=dict(title='scaffold', sub='everyone, join hands', style='dots', letter=8, weight='Font.Normal', size=64),
         icon_cols=[INKS, LINEN, DRUMR, STEELS])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
