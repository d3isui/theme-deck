"""Downpour — a patient man, a prison of grey stone and twenty years of rain, and a quiet plan behind a pin-up poster on
the cell wall that ends on a sunlit Pacific beach: slate stone and wet iron, storm blue, chalk, and the warm blue and sand
of the shore. Dark 'Storm' by default, light 'Pacific'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
STONEP, MORTAR, STORM, CHALK, SEA, SANDP, RUSTP = (92, 96, 100), (60, 62, 66), (60, 80, 104), (226, 226, 218), (60, 150, 200), (230, 212, 170), (150, 80, 50)

STORMV = variant('Downpour', 'storm', 'Storm (dark)', True,
    win=(24, 28, 34), view=(15, 18, 22), surf=(36, 42, 50), text=(220, 226, 230), muted=(132, 142, 152),
    accent=(130, 170, 210), selbg=(50, 70, 96), link=(140, 190, 230), visited=(200, 160, 130), pos=(140, 190, 140), neu=(210, 180, 110), neg=(220, 90, 70),
    line=(0, 0, 0), solid='#1c2228', title_on=(228, 232, 236), title_off=(104, 112, 122), shadow=(0, 0, 4), band=(32, 37, 44), stone=STONEP, mortar=MORTAR)
PAC = variant('Downpour', 'pacific', 'Pacific (light)', False,
    win=(236, 232, 220), view=(246, 244, 236), surf=(222, 216, 200), text=(26, 40, 52), muted=(104, 112, 118),
    accent=(30, 120, 180), selbg=(40, 110, 160), link=(30, 100, 170), visited=(140, 80, 50), pos=(50, 120, 70), neu=(170, 120, 30), neg=(180, 60, 40),
    line=(190, 184, 166), solid='#7ab8d8', title_on=(26, 40, 52), title_off=(156, 156, 148), shadow=(20, 50, 70), band=(228, 222, 206), stone=SANDP, mortar=(196, 176, 132))
V = (STORMV, PAC)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """two courses of stone blocks along the foot, 12 px blocks offset by half a block on the upper course"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 8
    out = [band_rect(n, bx0, by0, bw, y, 8, hexp(P['stone'], 0.9 * a)), band_rect(n, bx0, by0, bw, y + 3.6, 0.8, hexp(P['mortar'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        for jx, yy in ((base, y + 4.4), (base + 6, y)):
            if x0 <= jx <= x1 - 0.8: out.append(rect(jx, yy, 0.8, 3.6, hexp(P['mortar'], a)))
    return out

def btn(P, kind, st, bw, bh):
    """iron cell-door bolts: a domed grey head with a ring; close is a rusted bolt"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    head = RUSTP if kind == 'close' else ((120, 126, 132) if P['dark'] else (110, 116, 120))
    if hov: head = mix(head, WHITE, 0.25)
    out = [circ(cx, cy + 0.8, 8.4, (0, 0, 0), op * 0.3), circ(cx, cy, 8, mix(head, (0, 0, 0), 0.35), op), circ(cx, cy, 6.6, head, op),
           circ(cx - 2, cy - 2.2, 2.2, WHITE, op * 0.3)]
    out.append(glyph(kind, cx, cy, 2.0, (240, 240, 236), op, 1.5))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a few slanting streaks of rain down the top-right of popups"""
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 8 - k * 6:.2f},{y + 3 + k * 3:.2f} L{x + w_ - 11 - k * 6:.2f},{y + 13 + k * 3:.2f}', stroke=P['accent'], sw=0.9, sop=0.5) for k in range(3)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(P['stone'], 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(SEA, 0.7))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(SEA, 0.14), extra=pill_extra(side, hexp(SEA), 3, 1))
    return None

S = dict(name='Downpour', slug='downpour', default='storm', aliases='dark=storm light=pacific', variants=V,
         widget=('org.kde.downpour.cell', 'Cell', '120,100,460,440'),
         font=('Crimson Pro', 500, 15, 'crimsonpro', 'CrimsonPro[wght].ttf'),
         wm_font='Crimson Pro,12,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Grey prison stone and wet iron, storm blue and chalk, and the warm blue and sand of a far-off shore.',
         deco_desc='A storm-dark title band over two courses of stone blocks; domed iron bolt buttons, the close one rusted',
         lnf_desc='A prison of grey stone and twenty years of rain, and a quiet plan that ends on a sunlit beach.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='downpour', sub='one wall at a time', style='bar', letter=8, weight='Font.Medium', size=66),
         icon_cols=[STORM, SEA, SANDP, STONEP])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
