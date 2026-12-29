"""Plateau — a wide open kingdom a hundred years after its fall, seen through an ancient handheld tablet: watercolour
meadows in sage and cream with soft painted edges, and deep teal stone carved with glowing blue-cyan circuitry and a warm
ancient orange. Dark 'Slate' by default, light 'Meadow'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CYAN, CYAN_D, ORANGE, SAGE, CREAM = (86, 212, 242), (30, 120, 150), (242, 150, 60), (120, 160, 128), (238, 234, 214)

SLATE = variant('Plateau', 'slate', 'Slate (dark)', True,
    win=(20, 30, 34), view=(12, 20, 23), surf=(30, 44, 50), text=(226, 240, 238), muted=(130, 170, 172),
    accent=CYAN, selbg=(28, 116, 146), link=(112, 222, 250), visited=ORANGE, pos=(150, 220, 120), neu=(240, 200, 90), neg=(240, 110, 80),
    line=(0, 0, 0), solid='#0f2a30', title_on=(214, 244, 250), title_off=(90, 130, 136), shadow=(0, 20, 30), band=(24, 38, 44))
MEADOW = variant('Plateau', 'meadow', 'Meadow (light)', False,
    win=CREAM, view=(246, 243, 228), surf=(222, 218, 196), text=(40, 52, 44), muted=(112, 122, 104),
    accent=(70, 132, 100), selbg=(70, 132, 100), link=(46, 108, 128), visited=(190, 110, 50), pos=(70, 140, 70), neu=(180, 140, 40),
    neg=(180, 70, 50), line=(170, 166, 144), solid='#7fa88a', title_on=(40, 54, 44), title_off=(150, 152, 136), shadow=(40, 60, 40), band=(232, 230, 210))
V = (SLATE, MEADOW)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def circuit(x0, x1, y, col, a, origin=0):
    """an ancient circuit trace on a 24 px repeat: a run, a step down, a node"""
    out = []
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        segs = [(base, y, base + 9, y), (base + 9, y, base + 12, y + 3), (base + 12, y + 3, base + 21, y + 3), (base + 21, y + 3, base + 24, y)]
        for (ax, ay, bx, by) in segs:
            lo, hi = max(x0, ax), min(x1, bx)
            if hi - lo < 0.2: continue
            t0 = (lo - ax) / (bx - ax); t1 = (hi - ax) / (bx - ax)
            out.append(pth(f'M{lo:.2f},{ay + (by - ay) * t0:.2f} L{hi:.2f},{ay + (by - ay) * t1:.2f}', stroke=col, sw=1.2, sop=a, cap='butt'))
        if x0 <= base + 16.5 - 1.6 and base + 16.5 + 1.6 <= x1: out.append(circ(base + 16.5, y + 3, 1.5, col, a))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    origin = bx0 + bw if nn == 'topleft' else bx0
    if P['dark']:   # a glowing circuit trace along the foot over a cyan hairline
        return circuit(x0, x1, by0 + TT - 7, CYAN, 0.75 * a, origin) + [band_rect(n, bx0, by0, bw, by0 + TT - 1.5, 1.5, hexp(CYAN, 0.9 * a))]
    return [band_rect(n, bx0, by0, bw, by0 + TT - 7 + k * 1.75, 7 - k * 1.75, hexp(SAGE, 0.22 * a)) for k in range(4)]

def btn(P, kind, st, bw, bh):
    """glowing rings: cyan for minimise and maximise, ancient orange to close"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = ORANGE if kind == 'close' else (CYAN if P['dark'] else (46, 108, 128))
    out = []
    if hov or prs: out.append(circ(cx, cy, 9.4, col, op * 0.25))
    out += [circ(cx, cy, 7.4, P['band'], op, stroke=col, sw=1.6, sop=op), glyph(kind, cx, cy, 2.6, col, op, 1.6)]
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """corner brackets in the tablet's glow"""
    col = CYAN if P['dark'] else (70, 132, 100)
    if n == 'topleft': return [pth(f'M{x + 6:.2f},{y + 18:.2f} L{x + 6:.2f},{y + 6:.2f} L{x + 18:.2f},{y + 6:.2f}', stroke=col, sw=1.6, cap='butt')]
    if n == 'topright': return [pth(f'M{x + w_ - 6:.2f},{y + 18:.2f} L{x + w_ - 6:.2f},{y + 6:.2f} L{x + w_ - 18:.2f},{y + 6:.2f}', stroke=col, sw=1.6, cap='butt')]
    if n == 'bottomleft': return [pth(f'M{x + 6:.2f},{y + h_ - 18:.2f} L{x + 6:.2f},{y + h_ - 6:.2f} L{x + 18:.2f},{y + h_ - 6:.2f}', stroke=col, sw=1.6, cap='butt')]
    if n == 'bottomright': return [pth(f'M{x + w_ - 6:.2f},{y + h_ - 18:.2f} L{x + w_ - 6:.2f},{y + h_ - 6:.2f} L{x + w_ - 18:.2f},{y + h_ - 6:.2f}', stroke=col, sw=1.6, cap='butt')]
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.2, hexp(CYAN if P['dark'] else SAGE, 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        c = CYAN if P['dark'] else (70, 132, 100)
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(c, 0.14), extra=pill_extra(side, hexp(c), 2, 4))
    return None

S = dict(name='Plateau', slug='plateau', default='slate', aliases='dark=slate light=meadow', variants=V,
         widget=('org.kde.plateau.tablet', 'Tablet', '120,100,460,420'),
         font=('Philosopher', 700, 15, 'philosopher', 'Philosopher-Bold.ttf'),
         wm_font='Philosopher,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Watercolour meadows, or deep teal stone carved with glowing cyan circuitry and an ancient orange.',
         deco_desc='A teal-stone title band with a glowing circuit trace (a soft watercolour edge in Meadow); glowing ring buttons',
         lnf_desc='A wide open kingdom seen through an ancient tablet: watercolour meadows and glowing teal stone.',
         geo=dict(title_edge=(5, 10), edges=(16, 24), bw=22, spacing=5, rtop=10, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=10, panel_r=10,
         splash=dict(title='plateau', sub='a hundred years later', style='dots', letter=4, weight='Font.Bold', size=70),
         icon_cols=[CYAN, ORANGE, SAGE, (240, 200, 90)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
