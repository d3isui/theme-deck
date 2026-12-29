"""Courtyard — the first great 3D platformer and the castle full of painted worlds: a bright blue sky, cream walls under
red roofs, a red-and-cream checkerboard, gold coins and a power meter cut like a pie. Light 'Sky' by default, dark
'Basement' (a purple-black cellar lit by star yellow)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
RED, BLUE, YELLOW, GREEN, COIN, COIN_D, CREAM = (226, 40, 40), (40, 96, 216), (250, 210, 40), (60, 180, 70), (252, 200, 40), (190, 120, 10), (250, 246, 236)

SKY = variant('Courtyard', 'sky', 'Sky (light)', False,
    win=CREAM, view=(255, 252, 246), surf=(236, 230, 214), text=(36, 40, 70), muted=(110, 110, 130),
    accent=RED, selbg=BLUE, link=(30, 80, 200), visited=(180, 60, 150), pos=(40, 160, 60), neu=(230, 160, 0), neg=RED,
    line=(180, 170, 150), solid='#4aa0f0', title_on=(36, 40, 70), title_off=(150, 150, 160), shadow=(20, 50, 110),
    band=(246, 238, 220), checker=(RED, CREAM))
BASEMENT = variant('Courtyard', 'basement', 'Basement (dark)', True,
    win=(30, 26, 40), view=(20, 17, 28), surf=(44, 38, 58), text=(240, 236, 220), muted=(160, 150, 180),
    accent=YELLOW, selbg=(60, 90, 210), link=(140, 170, 250), visited=(240, 150, 200), pos=(110, 210, 110), neu=YELLOW, neg=(240, 80, 70),
    line=(0, 0, 0), solid='#1a1430', title_on=(250, 236, 180), title_off=(130, 120, 150), shadow=(0, 0, 10),
    band=(48, 38, 72), checker=((90, 70, 140), (24, 20, 36)))
V = (SKY, BASEMENT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def checks(n, bx0, by0, bw, x0, x1, y, s, cols, a, origin=0):
    """a two-row checkerboard strip on an s px grid (s divides 24)"""
    out = []
    k0 = int((x0 - origin) // s) * s + origin
    for x in range(int(k0), int(x1) + s, s):
        lo, hi = max(x0, x), min(x1, x + s)
        if hi <= lo: continue
        k = int(round((x - origin) / s))
        out.append(rect(lo, y, hi - lo, s, hexp(cols[k % 2], a)))
        out.append(rect(lo, y + s, hi - lo, s, hexp(cols[(k + 1) % 2], a)))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a red-and-cream (or violet) checkerboard runs along the foot of the band"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    origin = bx0 + bw if nn == 'topleft' else bx0
    return checks(n, bx0, by0, bw, x0, x1, by0 + TT - 8, 4, P['checker'], a, origin)

def btn(P, kind, st, bw, bh):
    """gold coins with a milled edge; the close coin is red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    face, edge = (RED, (130, 14, 14)) if kind == 'close' else (COIN, COIN_D)
    if hov: face = mix(face, WHITE, 0.25)
    out = [circ(cx, cy, 8.0, edge, op)]
    import math
    for k in range(16):   # the milled edge
        a = 2 * math.pi * k / 16
        out.append(circ(cx + 7.4 * math.cos(a), cy + 7.4 * math.sin(a), 0.9, mix(edge, WHITE, 0.3), op))
    out += [circ(cx, cy, 6.2, face, op), rr(cx - 1.4, cy - 4.4, 2.8, 4, 1.2, WHITE, op * 0.5) if kind != 'close' else '',
            glyph(kind, cx, cy + 0.4, 2.4, (90, 50, 0) if kind != 'close' else WHITE, op, 1.7)]
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """the checkerboard along the foot of popups"""
    if n not in ('bottom', 'bottomleft', 'bottomright'): return []
    i0 = 12 if n == 'bottomleft' else 0; i1 = 12 if n == 'bottomright' else 0
    origin = x + w_ if n == 'bottomleft' else x
    return checks(n, x, y, w_, x + i0, x + w_ - i1, y + h_ - 14, 4, P['checker'], 1, origin)

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 2, hexp(RED if not P['dark'] else YELLOW, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        c = BLUE if not P['dark'] else YELLOW
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(c, 0.14), extra=pill_extra(side, hexp(c), 3, 4))
    return None

S = dict(name='Courtyard', slug='courtyard', default='sky', aliases='light=sky dark=basement', variants=V,
         widget=('org.kde.courtyard.power', 'Power', '120,100,440,400'),
         font=('Coiny', 400, 14, 'coiny', 'Coiny-Regular.ttf'),
         wm_font='Coiny,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A bright blue sky, cream walls under red roofs, a checkerboard and gold coins.',
         deco_desc='A cream (violet) title band over a red-and-cream checkerboard; milled gold coin buttons and a red one to close',
         lnf_desc='The castle full of painted worlds: blue sky, cream and red, a checkerboard and gold coins.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=12, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=12, panel_r=14,
         splash=dict(title='courtyard', sub='jump in', style='dots', letter=1, weight='Font.Normal', size=80),
         icon_cols=[RED, BLUE, YELLOW, GREEN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
