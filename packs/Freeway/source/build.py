"""Freeway — three crooks in a sun-baked West Coast city, as a grid of comic panels in thick black borders with white
gutters, sunset orange and smog pink, cash green, palm silhouettes, and a radar in the corner with a green health line
and a blue armour line. Light 'Daylight' by default, dark 'Afterdark'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INK, SUN, SMOG, CASH, ARMOUR, HEALTH = (14, 14, 16), (244, 140, 40), (236, 110, 120), (60, 150, 70), (80, 150, 230), (90, 190, 80)

DAYLIGHT = variant('Freeway', 'daylight', 'Daylight (light)', False,
    win=(246, 242, 234), view=(255, 252, 246), surf=(232, 226, 214), text=INK, muted=(100, 96, 90),
    accent=(214, 100, 20), selbg=CASH, link=(40, 110, 170), visited=(170, 60, 90), pos=CASH, neu=(190, 130, 0), neg=(200, 40, 30),
    line=INK, solid='#e8885a', title_on=INK, title_off=(150, 146, 140), shadow=(60, 20, 0), band=(255, 255, 255), stripe=SUN)
AFTERDARK = variant('Freeway', 'afterdark', 'Afterdark (dark)', True,
    win=(24, 22, 28), view=(14, 13, 18), surf=(38, 34, 44), text=(244, 238, 230), muted=(160, 150, 150),
    accent=SUN, selbg=(46, 120, 56), link=(120, 180, 250), visited=(240, 140, 160), pos=(110, 200, 110), neu=(240, 190, 60), neg=(240, 80, 70),
    line=(0, 0, 0), solid='#26203a', title_on=(250, 244, 236), title_off=(120, 112, 120), shadow=(0, 0, 0), band=(30, 28, 36), stripe=SMOG)
V = (DAYLIGHT, AFTERDARK)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a comic panel's edge: a thick black rule along the foot with a sunset stripe above it"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    return [band_rect(n, bx0, by0, bw, by0 + TT - 7, 3, hexp(P['stripe'], a)), band_rect(n, bx0, by0, bw, by0 + TT - 4, 4, hexp(INK, a))]

def btn(P, kind, st, bw, bh):
    """chunky comic tags in thick black outline: cash green, armour blue, and red to close"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'close': (220, 50, 40), 'maximize': CASH, 'restore': CASH, 'minimize': ARMOUR}.get(kind, SUN)
    if hov: col = mix(col, WHITE, 0.25)
    dy = 1 if prs else 0
    return ''.join([rr(cx - 8 + 2, cy - 8 + 2, 16, 16, 2, INK, op), rr(cx - 8, cy - 8 + dy, 16, 16, 2, col, op, stroke=INK, sw=2, sop=op),
                    glyph(kind, cx, cy + dy, 2.8, WHITE, op, 2.0)])

def pop_ex(P, n, x, y, w_, h_):
    """popups are comic panels: a thick black frame just inside a white gutter"""
    out = []
    t = 3
    if n.startswith('top'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        out.append(rect(x + i0, y + 6, w_ - i0 - i1, t, hexp(INK)))
    if n.startswith('bottom'):
        i0 = 6 if n == 'bottomleft' else 0; i1 = 6 if n == 'bottomright' else 0
        out.append(rect(x + i0, y + h_ - 6 - t, w_ - i0 - i1, t, hexp(INK)))
    if n.endswith('left') or n == 'left':
        j0 = 6 if n == 'topleft' else 0; j1 = 6 if n == 'bottomleft' else 0
        out.append(rect(x + 6, y + j0, t, h_ - j0 - j1, hexp(INK)))
    if n.endswith('right') or n == 'right':
        j0 = 6 if n == 'topright' else 0; j1 = 6 if n == 'bottomright' else 0
        out.append(rect(x + w_ - 6 - t, y + j0, t, h_ - j0 - j1, hexp(INK)))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 2.5, hexp(P['stripe'], 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(CASH, 0.18), extra=pill_extra(side, hexp(CASH), 4, 4))
    return None

S = dict(name='Freeway', slug='freeway', default='daylight', aliases='light=daylight dark=afterdark', variants=V,
         widget=('org.kde.freeway.panels', 'Panels', '120,100,460,420'),
         font=('Ultra', 400, 13, 'ultra', 'Ultra-Regular.ttf'),
         wm_font='Ultra,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Comic panels in thick black borders, sunset orange, smog pink and cash green.',
         deco_desc='A white (night) title band over a sunset stripe and a thick black panel edge; chunky outlined comic-tag buttons',
         lnf_desc='Three crooks in a sun-baked West Coast city: comic panels, sunset and cash.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=0, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0, lw=1.6,
         splash=dict(title='freeway', sub='three jobs, one city', style='bar', letter=2, weight='Font.Normal', size=72),
         icon_cols=[CASH, SUN, ARMOUR, (220, 50, 40)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
