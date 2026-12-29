"""Tatami — an elderly couple travel to the big city to visit their grown children, who are too busy for them, and go home
to their quiet harbour town: the camera low at the height of someone kneeling on tatami, paper screens, laundry lines,
factory chimneys, a slow ship across the bay, and one small red kettle. Light 'Summer' by default, dark 'Evening'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
STRAW, EDGE, SHOJI, WOODT, KETTLE, INDIGO = (214, 200, 150), (60, 64, 52), (244, 240, 226), (130, 96, 62), (196, 40, 34), (40, 48, 80)

SUMMER = variant('Tatami', 'summer', 'Summer (light)', False,
    win=(240, 236, 222), view=(248, 246, 236), surf=(228, 222, 202), text=(40, 36, 30), muted=(118, 110, 96),
    accent=KETTLE, selbg=(90, 80, 64), link=(60, 80, 110), visited=(120, 70, 60), pos=(80, 110, 60), neu=(170, 130, 50), neg=KETTLE,
    line=(196, 188, 166), solid='#d6caa0', title_on=(40, 36, 30), title_off=(160, 152, 136), shadow=(40, 30, 20), band=(234, 228, 210), lattice=WOODT)
EVEN = variant('Tatami', 'evening', 'Evening (dark)', True,
    win=(26, 28, 38), view=(16, 18, 26), surf=(38, 40, 54), text=(228, 226, 220), muted=(140, 140, 150),
    accent=(220, 90, 70), selbg=(60, 60, 90), link=(170, 190, 220), visited=(220, 160, 140), pos=(150, 180, 140), neu=(220, 190, 120), neg=(220, 80, 70),
    line=(0, 0, 0), solid='#1c1e2a', title_on=(236, 232, 224), title_off=(104, 106, 118), shadow=(0, 0, 0), band=(32, 34, 46), lattice=(110, 90, 66))
V = (SUMMER, EVEN)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the lattice of a paper screen along the foot: two thin rails with an upright every 12 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 8
    out = [band_rect(n, bx0, by0, bw, y, 1, hexp(P['lattice'], a)), band_rect(n, bx0, by0, bw, y + 7, 1, hexp(P['lattice'], a)),
           band_rect(n, bx0, by0, bw, y + 1, 6, hexp(SHOJI if not P['dark'] else (60, 60, 74), 0.6 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        if base < x0 or base + 0.8 > x1: continue
        out.append(rect(base, y, 0.8, 8, hexp(P['lattice'], a)))
    return out

def btn(P, kind, st, bw, bh):
    """round paper fans on short bamboo handles; the close fan is red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    paper = KETTLE if kind == 'close' else (SHOJI if not P['dark'] else (210, 206, 196))
    if hov: paper = mix(paper, (255, 240, 200), 0.3)
    out = [rect(cx - 0.6, cy + 5, 1.2, 5, hexp(WOODT, op)), circ(cx, cy, 7, paper, op),
           f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="7" style="fill:none;stroke:{hx(WOODT)};stroke-width:0.8;stroke-opacity:{op:.2f}"/>']
    for k in range(-2, 3):
        out.append(pth(f'M{cx:.2f},{cy + 6:.2f} L{cx + k * 2.6:.2f},{cy - 6.4:.2f}', stroke=WOODT, sw=0.4, sop=op * 0.5))
    out.append(glyph(kind, cx, cy, 1.7, (60, 40, 30) if kind != 'close' else (250, 240, 230), op, 1.3))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(EDGE, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=1, fill=hexp(STRAW, 0.24), extra=pill_extra(side, hexp(KETTLE), 2, 0))
    return None

S = dict(name='Tatami', slug='tatami', default='summer', aliases='light=summer dark=evening', variants=V,
         widget=('org.kde.tatami.room', 'Room', '120,100,460,420'),
         font=('Questrial', 400, 14, 'questrial', 'Questrial-Regular.ttf'),
         wm_font='Questrial,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Tatami straw, paper screens, laundry lines and chimneys, a slow ship and one small red kettle.',
         deco_desc='A paper-pale title band over the lattice of a sliding screen; round paper fan buttons, the close fan red',
         lnf_desc='An elderly couple\'s visit to their busy children, seen from the height of someone kneeling on tatami.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=5, rtop=0, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0,
         splash=dict(title='tatami', sub='a quiet afternoon', style='dots', letter=14, weight='Font.Normal', size=56),
         icon_cols=[STRAW, KETTLE, WOODT, INDIGO])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
