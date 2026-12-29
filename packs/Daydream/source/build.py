"""Daydream — the last white console of the century: soft off-white plastic, pale greys, a little memory unit with a
pale LCD, and a warm orange that spirals through everything. Light 'Shell' on an orange desktop; dark 'Tide', the deep
blue of the European box."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
ORANGE, EUBLUE, LCD, PIX = (242, 101, 34), (31, 95, 191), (194, 207, 178), (29, 42, 42)
A_RED, B_BLUE, X_YEL, Y_GRN = (226, 64, 58), (58, 111, 216), (242, 194, 48), (58, 168, 86)

SHELLV = variant('Daydream', 'shell', 'Shell (light)', False,
    win=(240, 238, 232), view=(250, 249, 246), surf=(226, 224, 217), text=(40, 40, 44), muted=(118, 116, 112),
    accent=ORANGE, selbg=(226, 86, 20), link=(214, 78, 16), visited=EUBLUE, pos=(46, 150, 72), neu=(190, 140, 10), neg=(210, 54, 46),
    line=(178, 176, 170), solid='#e95f24', title_on=(44, 44, 48), title_off=(150, 148, 144), shadow=(90, 40, 10), band=(236, 234, 228),
    swirl=ORANGE, blue=(40, 90, 180), cyan=(20, 120, 130))
TIDE = variant('Daydream', 'tide', 'Tide (dark)', True,
    win=(22, 26, 36), view=(14, 17, 25), surf=(34, 40, 54), text=(232, 236, 244), muted=(150, 160, 180),
    accent=(70, 130, 240), selbg=EUBLUE, link=(110, 160, 250), visited=(250, 150, 90), pos=(110, 210, 130), neu=(242, 200, 70), neg=(240, 100, 90),
    line=(6, 8, 12), solid='#163c7e', title_on=(236, 240, 248), title_off=(120, 130, 150), shadow=(0, 4, 20), band=(30, 36, 50),
    swirl=(70, 130, 240))
V = (SHELLV, TIDE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def arcs(cx, cy, col, a=1.0, s=1.0):
    """three nested quarter-turn arcs: the spiral, without drawing anybody's spiral"""
    out = []
    for k, r in enumerate((9, 6, 3)):
        r *= s
        out.append(pth(f'M{cx - r:.2f},{cy:.2f} A{r:.2f},{r:.2f} 0 0,1 {cx:.2f},{cy - r:.2f}', stroke=col, sw=1.8 * s, sop=a * (1 - k * 0.15)))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a thin swirl-coloured rule along the foot of the band"""
    nn, mx, x0, x1 = span(n, bx0, bw, 12)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    return [band_rect(n, bx0, by0, bw, by0 + TT - 2.5, 2.5, hexp(P['swirl'], a))]

def btn(P, kind, st, bw, bh):
    """white domes with a coloured ring: red to close, green to maximise, yellow to minimise"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    ring = {'close': A_RED, 'maximize': Y_GRN, 'restore': Y_GRN, 'minimize': X_YEL}.get(kind, B_BLUE)
    face = (250, 249, 246) if not P['dark'] else (40, 46, 62)
    if hov: face = mix(face, ring, 0.25)
    return ''.join([circ(cx, cy + 0.8, 7.8, (0, 0, 0), op * 0.18), circ(cx, cy, 7.4, face, op, stroke=ring, sw=2.0, sop=op),
                    glyph(kind, cx, cy, 2.6, ring, op, 1.8)])

def pop_ex(P, n, x, y, w_, h_):
    """the arcs, small, in the top-right corner of popups"""
    if n == 'topright': return arcs(x + w_ - 14, y + 16, P['swirl'], 0.9, 0.9)
    return []

def panel_ex(P, n, x, y, w_, h_):
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=12, fill=hexp(P['swirl'], 0.16),
                    extra=pill_extra(side, hexp(P['swirl']), 3, 5))
    if name == 'hover':
        return dict(borders=task_borders(side, 10, 10), r=12, fill=hexp(P['swirl'], 0.09))
    return None

S = dict(name='Daydream', slug='daydream', default='shell', aliases='light=shell dark=tide', variants=V,
         widget=('org.kde.daydream.unit', 'Unit', '120,100,400,440'),
         font=('Varela Round', 400, 15, 'varelaround', 'VarelaRound-Regular.ttf'),
         wm_font='Varela Round,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Soft off-white plastic, a pale LCD and a warm orange that spirals through everything.',
         deco_desc='A soft white title band with an orange foot; white domes ringed in red, green and yellow',
         lnf_desc='The last white console of the century: soft white plastic, a little memory unit and a warm orange spiral.',
         geo=dict(title_edge=(5, 9), edges=(16, 24), bw=22, spacing=5, rtop=16, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=16, panel_r=16,
         splash=dict(title='daydream', sub='drifting off', style='dots', letter=1, weight='Font.Normal', size=78),
         icon_cols=[ORANGE, EUBLUE, A_RED, Y_GRN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
