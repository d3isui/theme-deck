"""Courtship — an early-19th-century novel of manners: country assemblies and ballrooms, muslin gowns, long walks across
muddy fields, letters sealed with wax and read twice, a great house seen across a lake. Light 'Assembly' by default
(ivory, blush and sage), dark 'Candlelit' (a ballroom by candlelight, deep green and gold)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BLUSH, SAGEC, WAX, GILTC, MUSLIN = (222, 176, 170), (140, 160, 130), (150, 40, 50), (200, 170, 100), (248, 244, 234)

ASSEM = variant('Courtship', 'assembly', 'Assembly (light)', False,
    win=(246, 240, 230), view=(252, 249, 242), surf=(236, 226, 212), text=(50, 40, 40), muted=(130, 112, 108),
    accent=(170, 80, 90), selbg=(110, 70, 76), link=(80, 100, 130), visited=(120, 70, 100), pos=(90, 120, 80), neu=(180, 140, 50), neg=WAX,
    line=(230, 218, 204), solid='#f2e8da', title_on=(50, 40, 40), title_off=(176, 160, 152), shadow=(70, 40, 40), band=(244, 234, 222), swag=SAGEC)
CANDLE = variant('Courtship', 'candlelit', 'Candlelit (dark)', True,
    win=(26, 34, 30), view=(16, 22, 19), surf=(36, 46, 40), text=(240, 230, 212), muted=(160, 150, 128),
    accent=GILTC, selbg=(80, 70, 40), link=(220, 200, 160), visited=(220, 170, 180), pos=(160, 200, 150), neu=GILTC, neg=(230, 110, 110),
    line=(0, 0, 0), solid='#18201c', title_on=(246, 236, 218), title_off=(100, 108, 96), shadow=(0, 0, 0), band=(30, 40, 34), swag=GILTC)
V = (ASSEM, CANDLE)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a delicate looped ribbon swagged along the foot of the band, a small rosette where the loops meet"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 6
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 12:.2f},{yb + 6:.2f} {b + 24:.2f},{yb:.2f}', stroke=P['swag'], sw=0.9, sop=0.9 * a))
        out.append(circ(b, yb, 1.6, BLUSH, a)); out.append(circ(b, yb, 0.6, P['swag'], a))
        out.append(circ(b + 12, yb + 3.4, 0.7, P['swag'], 0.8 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round wax seals with a pressed rim; close is the deep red one"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = WAX if kind == 'close' else ((200, 140, 140) if kind == 'minimize' else SAGEC)
    if hov: col = mix(col, WHITE, 0.25)
    blob = ' '.join(f'{"M" if k == 0 else "L"}{cx + (7.6 + (0.9 if k % 2 else 0)) * math.cos(k * math.pi / 8):.2f},{cy + (7.6 + (0.9 if k % 2 else 0)) * math.sin(k * math.pi / 8):.2f}' for k in range(16)) + ' Z'
    return pth(blob, fill=col, op=op) + circ(cx, cy, 5.2, None, op, stroke=mix(col, (0, 0, 0), 0.25), sw=0.8, sop=op) + glyph(kind, cx, cy, 1.8, MUSLIN, op, 1.3)

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 9, 3, WAX, 0.85)] if n == 'topright' else []

S = dict(name='Courtship', slug='courtship', default='assembly', aliases='light=assembly dark=candlelit', variants=V,
         widget=('org.kde.courtship.dancecard', 'Dancecard', '120,100,460,440'),
         font=('Sorts Mill Goudy', 400, 15, 'sortsmillgoudy', 'SortsMillGoudy-Regular.ttf'),
         wm_font='Sorts Mill Goudy,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Country assemblies and ballrooms, muslin gowns, long muddy walks and letters sealed with wax.',
         deco_desc='An ivory title band with a looped ribbon swagged along its foot and a rosette where the loops meet; wax-seal buttons',
         lnf_desc='An early-19th-century novel of manners: ivory, blush and sage, ballrooms and letters sealed with wax.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('swag', 1, 0.9), (BLUSH, 1, 0.8)]),
         task=focus_task('swag', WAX, r=6), pop_r=6, panel_r=6,
         splash=dict(title='Courtship', sub='the next dance is promised', style='dots', letter=3, weight='Font.Normal', size=72),
         icon_cols=[BLUSH, SAGEC, WAX, GILTC])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
