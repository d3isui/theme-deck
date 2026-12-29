"""Mothwing — an early-90s psychological thriller: a pale face on a cold grey-blue poster, a moth resting where it should
not, specimen drawers in a museum basement, a stone cell of glass and a long drive to a quiet town. Light 'Pallor' by default
(pale grey-blue and moth amber), dark 'Basement' (the green murk of night-vision goggles)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
AMBERM, DUSKM, PALE, NV, RUSTM = (196, 150, 90), (90, 80, 70), (214, 222, 228), (120, 200, 110), (150, 60, 50)

PALLOR = variant('Mothwing', 'pallor', 'Pallor (light)', False,
    win=(226, 232, 236), view=(242, 245, 247), surf=(210, 218, 224), text=(30, 36, 44), muted=(106, 116, 128),
    accent=(150, 100, 50), selbg=(80, 90, 104), link=(60, 90, 130), visited=(120, 70, 80), pos=(70, 110, 80), neu=(170, 120, 40), neg=RUSTM,
    line=(196, 206, 214), solid='#d8e0e6', title_on=(30, 36, 44), title_off=(150, 160, 170), shadow=(20, 30, 40), band=(220, 228, 234), moth=AMBERM)
BASE = variant('Mothwing', 'basement', 'Basement (dark)', True,
    win=(14, 22, 14), view=(8, 14, 8), surf=(22, 34, 22), text=(176, 226, 168), muted=(96, 140, 90),
    accent=NV, selbg=(40, 80, 40), link=(160, 220, 150), visited=(200, 200, 130), pos=(140, 220, 130), neu=(210, 220, 110), neg=(230, 110, 90),
    line=(0, 0, 0), solid='#0c160c', title_on=(190, 240, 180), title_off=(70, 104, 66), shadow=(0, 0, 0), band=(12, 20, 12), moth=(150, 210, 130))
V = (PALLOR, BASE)

def moth(cx, cy, s, col, op):
    """a resting moth seen from above: two forewings, two hindwings and a slim body"""
    return (pth(f'M{cx:.2f},{cy - 1.5 * s:.2f} Q{cx - 5 * s:.2f},{cy - 3 * s:.2f} {cx - 5.6 * s:.2f},{cy + 0.4 * s:.2f} Q{cx - 3 * s:.2f},{cy + 0.6 * s:.2f} {cx:.2f},{cy:.2f} Z', fill=col, op=op)
            + pth(f'M{cx:.2f},{cy - 1.5 * s:.2f} Q{cx + 5 * s:.2f},{cy - 3 * s:.2f} {cx + 5.6 * s:.2f},{cy + 0.4 * s:.2f} Q{cx + 3 * s:.2f},{cy + 0.6 * s:.2f} {cx:.2f},{cy:.2f} Z', fill=col, op=op)
            + pth(f'M{cx:.2f},{cy:.2f} Q{cx - 3.4 * s:.2f},{cy + 0.6 * s:.2f} {cx - 2.4 * s:.2f},{cy + 2.6 * s:.2f} Q{cx - 0.6 * s:.2f},{cy + 2 * s:.2f} {cx:.2f},{cy + 0.4 * s:.2f} Z', fill=mix(col, (0, 0, 0), 0.2), op=op)
            + pth(f'M{cx:.2f},{cy:.2f} Q{cx + 3.4 * s:.2f},{cy + 0.6 * s:.2f} {cx + 2.4 * s:.2f},{cy + 2.6 * s:.2f} Q{cx + 0.6 * s:.2f},{cy + 2 * s:.2f} {cx:.2f},{cy + 0.4 * s:.2f} Z', fill=mix(col, (0, 0, 0), 0.2), op=op)
            + rr(cx - 0.5 * s, cy - 2 * s, s, 4.6 * s, 0.5 * s, mix(col, (0, 0, 0), 0.5), op))

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a hairline along the foot of the band with a small resting moth settled on it every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    if not bases and nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT - 5
    out = [band_rect(n, bx0, by0, bw, yb + 1.6, 0.6, hexp(P['muted'], 0.5 * a))]
    for b in bases: out.append(moth(b + 12, yb, 1, P['moth'], 0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round wing scales with an eye-spot ring; the close spot is rust"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    ring = RUSTM if kind == 'close' else P['moth']
    if hov: ring = mix(ring, WHITE, 0.3)
    return (circ(cx, cy, 8.2, mix(P['band'], (0, 0, 0), 0.12), op) + circ(cx, cy, 6.6, ring, op) + circ(cx, cy, 4.2, P['band'], op)
            + glyph(kind, cx, cy, 1.8, P['text'], op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [moth(x + w_ - 9, y + 9, 0.8, P['moth'], 0.85)] if n == 'topright' else []

S = dict(name='Mothwing', slug='mothwing', default='pallor', aliases='light=pallor dark=basement', variants=V,
         widget=('org.kde.mothwing.specimen', 'Specimen', '120,100,460,440'),
         font=('Bellefair', 400, 15, 'bellefair', 'Bellefair-Regular.ttf'),
         wm_font='Bellefair,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A pale face on a cold grey-blue poster, a moth resting where it should not, and specimen drawers in a basement.',
         deco_desc='A cold pale title band with a hairline along its foot and a small resting moth every 24 px; eye-spot buttons',
         lnf_desc='An early-90s psychological thriller: cold grey-blue, a resting moth and a museum of specimen drawers.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('moth', 2, 0.9), ('muted', 1, 0.4)]),
         task=focus_task('moth', 'moth', r=3), pop_r=4, panel_r=4,
         splash=dict(title='mothwing', sub='quiet as the specimen drawers', style='dots', letter=8, weight='Font.Normal', size=66),
         icon_cols=[AMBERM, PALE, DUSKM, RUSTM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
