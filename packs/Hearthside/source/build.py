"""Hearthside — an 1868 novel of four sisters growing up in a small New England town while their father is away at war:
a shabby, loving parlour by the fire, an attic where one of them writes, plays put on in the barn, a piano, pickled limes,
skating on the river, a burnt dress and Christmas mornings with very little money. Light 'Parlour' by default (warm cream,
plum and rose), dark 'Snowyeve' (firelight on a snowy evening)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PLUM, ROSEH, WOOL, FIREH, INKH = (110, 50, 80), (210, 130, 130), (230, 214, 190), (240, 150, 60), (40, 36, 60)

PARL = variant('Hearthside', 'parlour', 'Parlour (light)', False,
    win=(244, 236, 224), view=(250, 246, 238), surf=(232, 220, 204), text=(46, 34, 40), muted=(124, 108, 108),
    accent=PLUM, selbg=(100, 56, 76), link=(60, 80, 120), visited=(120, 60, 90), pos=(80, 120, 70), neu=(190, 140, 50), neg=(170, 60, 60),
    line=(230, 218, 202), solid='#f0e6d8', title_on=(46, 34, 40), title_off=(170, 156, 150), shadow=(60, 40, 40), band=(240, 228, 214), knit=ROSEH)
SNOWE = variant('Hearthside', 'snowyeve', 'Snowyeve (dark)', True,
    win=(38, 26, 30), view=(24, 16, 19), surf=(52, 37, 42), text=(240, 228, 220), muted=(166, 140, 140),
    accent=FIREH, selbg=(110, 56, 60), link=(220, 196, 180), visited=(220, 170, 190), pos=(170, 200, 150), neu=FIREH, neg=(240, 110, 90),
    line=(0, 0, 0), solid='#22161a', title_on=(244, 232, 224), title_off=(120, 96, 100), shadow=(0, 0, 0), band=(46, 32, 37), knit=(170, 90, 110))
V = (PARL, SNOWE)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a band of knitted stitches along the foot of the band — little Vs in a row, every 6 px"""
    nn, x0, x1, bases = cells(n, bx0, bw, 6)
    a = 1 if active else 0.35
    yb = by0 + TT - 2
    out = []
    for b in bases:
        for row in (0, 4):
            out.append(pth(f'M{b + 0.6:.2f},{yb - 7 + row:.2f} L{b + 3:.2f},{yb - 4 + row:.2f} L{b + 5.4:.2f},{yb - 7 + row:.2f}', stroke=P['knit'], sw=1.2, sop=0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round sewing buttons with four holes, in plum, rose and wool; close is the plum one"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = PLUM if kind == 'close' else (ROSEH if kind == 'minimize' else (190, 170, 140))
    if hov: col = mix(col, WHITE, 0.25)
    holes = ''.join(circ(cx + dx, cy + dy, 0.9, mix(col, (0, 0, 0), 0.5), op) for dx, dy in ((-2, -2), (2, -2), (-2, 2), (2, 2)))
    return circ(cx, cy, 7.6, col, op) + circ(cx, cy, 5.6, None, op, stroke=mix(col, (0, 0, 0), 0.25), sw=0.6, sop=op) + holes + \
        (pth(f'M{cx - 2:.2f},{cy - 2:.2f} L{cx + 2:.2f},{cy + 2:.2f} M{cx + 2:.2f},{cy - 2:.2f} L{cx - 2:.2f},{cy + 2:.2f}', stroke=WOOL, sw=0.8, sop=op) if hov else '')

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 12, y + 10, 4, P['knit'], 0.85), pth(f'M{x + w_ - 16:.2f},{y + 10:.2f} Q{x + w_ - 12:.2f},{y + 6:.2f} {x + w_ - 8:.2f},{y + 11:.2f}', stroke=WOOL, sw=0.6, sop=0.8)] if n == 'topright' else []

S = dict(name='Hearthside', slug='hearthside', default='parlour', aliases='light=parlour dark=snowyeve', variants=V,
         widget=('org.kde.hearthside.workbasket', 'Workbasket', '120,100,460,440'),
         font=('Lora', 500, 14, 'lora', 'Lora[wght].ttf'),
         wm_font='Lora,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Four sisters by the parlour fire in a small New England town: an attic for writing, a piano and Christmas with little money.',
         deco_desc='A warm cream title band with a row of knitted stitches along its foot; four-hole sewing-button buttons',
         lnf_desc='An 1868 novel of four sisters: a loving, shabby parlour, plum and rose, and firelight on snowy evenings.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=8, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('knit', 2, 0.9), (PLUM, 1, 0.7)]),
         task=focus_task('knit', PLUM, r=8), pop_r=8, panel_r=8,
         splash=dict(title='Hearthside', sub='everyone home for the evening', style='dots', letter=2, weight='Font.Medium', size=64),
         icon_cols=[PLUM, ROSEH, WOOL, FIREH])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
