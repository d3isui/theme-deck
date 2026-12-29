"""Sourzest — a 2016 visual album of betrayal, fury, grief and forgiveness in chapters: Southern gothic oaks hung with
moss, a flood of water bursting from a courthouse door, a swinging bat in a bright yellow ruffled dress, women gathered
on a plantation porch in white, and a pitcher of lemonade made from what life handed over. Light 'Zest' by default (lemon
yellow and white), dark 'Southern' (black and white with gold)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
LEMON2, PITH, RIND, MOSS, GOLDZ = (250, 220, 60), (252, 246, 214), (230, 180, 30), (120, 130, 100), (210, 170, 70)

ZEST = variant('Sourzest', 'zest', 'Zest (light)', False,
    win=(252, 248, 230), view=(255, 253, 242), surf=(244, 236, 206), text=(40, 34, 20), muted=(124, 114, 84),
    accent=(200, 150, 0), selbg=(110, 90, 30), link=(60, 100, 120), visited=(120, 70, 90), pos=(80, 130, 50), neu=(200, 150, 0), neg=(190, 60, 40),
    line=(238, 230, 200), solid='#faf2d4', title_on=(40, 34, 20), title_off=(176, 166, 136), shadow=(80, 60, 10), band=(254, 240, 160), peel=RIND)
SOUTH = variant('Sourzest', 'southern', 'Southern (dark)', True,
    win=(24, 24, 22), view=(13, 13, 12), surf=(36, 36, 33), text=(240, 236, 224), muted=(150, 146, 134),
    accent=LEMON2, selbg=(90, 76, 30), link=(220, 210, 170), visited=(210, 180, 180), pos=(170, 200, 140), neu=LEMON2, neg=(240, 100, 80),
    line=(0, 0, 0), solid='#181816', title_on=(244, 240, 228), title_off=(100, 98, 90), shadow=(0, 0, 0), band=(30, 30, 28), peel=GOLDZ)
V = (ZEST, SOUTH)

def slice_(cx, cy, r, op, peel):
    segs = ''.join(pth(f'M{cx:.2f},{cy:.2f} L{cx + r * 0.82 * math.cos(k * math.pi / 4):.2f},{cy + r * 0.82 * math.sin(k * math.pi / 4):.2f}', stroke=PITH, sw=0.6, sop=op) for k in range(8))
    return circ(cx, cy, r, peel, op) + circ(cx, cy, r * 0.84, LEMON2, op) + segs + circ(cx, cy, r * 0.18, PITH, op)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """lemon slices cut in cross-section lying along the foot of the band, one every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 6
    return [slice_(b + 12, yb, 4.4, 0.95 * a, P['peel']) for b in bases]

def btn(P, kind, st, bw, bh):
    """lemon slices; close is a blood-orange slice"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        return circ(cx, cy, 8, (200, 80, 30), op) + circ(cx, cy, 6.6, (220, 70, 60), op) + glyph(kind, cx, cy, 2, PITH, op, 1.4)
    out = slice_(cx, cy, 8, op, P['peel'] if not hov else mix(P['peel'], WHITE, 0.3))
    return out + circ(cx, cy, 3.6, PITH, op) + glyph(kind, cx, cy, 1.6, (90, 70, 10), op, 1.3)

def pop_ex(P, n, x, y, w_, h_):
    return [slice_(x + w_ - 10, y + 10, 4, 0.9, P['peel'])] if n == 'topright' else []

S = dict(name='Sourzest', slug='sourzest', default='zest', aliases='light=zest dark=southern', variants=V,
         widget=('org.kde.sourzest.slices', 'Slices', '120,100,460,440'),
         font=('Young Serif', 400, 15, 'youngserif', 'YoungSerif-Regular.ttf'),
         wm_font='Young Serif,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Southern gothic oaks hung with moss, water bursting from a door, a bright yellow ruffled dress and lemonade.',
         deco_desc='A lemon-yellow title band with lemon slices in cross-section along its foot; lemon-slice buttons, the close blood orange',
         lnf_desc='A 2016 visual album in chapters: Southern gothic oaks, a yellow dress, water, and lemonade made from it all.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(LEMON2, 2, 0.95), ('peel', 1, 0.9)]),
         task=focus_task(LEMON2, 'peel', r=4, alpha=0.2), pop_r=4, panel_r=4,
         splash=dict(title='Sourzest', sub='a pitcher made from what was handed over', style='dots', letter=2, weight='Font.Normal', size=66),
         icon_cols=[LEMON2, PITH, RIND, MOSS])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
