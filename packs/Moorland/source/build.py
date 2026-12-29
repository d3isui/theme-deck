"""Moorland — an 1847 novel of wild, ruinous love on the Yorkshire moors: an old farmhouse battered by wind, thorn trees bent
all one way, heather and bog cotton, a lattice window with a branch tapping at it in a storm, and a gentler house in the
valley below. Light 'Heather' by default (heather mauve and grey-green), dark 'Tempest' (storm slate and lightning)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
HEATH, MOSS, SLATE, PEAT, COTTON = (150, 100, 140), (110, 124, 90), (90, 96, 104), (70, 54, 40), (236, 234, 226)

HEATHER = variant('Moorland', 'heather', 'Heather (light)', False,
    win=(230, 228, 226), view=(242, 240, 238), surf=(214, 210, 208), text=(36, 34, 40), muted=(110, 106, 112),
    accent=(120, 70, 110), selbg=(80, 60, 80), link=(70, 90, 110), visited=(120, 70, 100), pos=(80, 110, 70), neu=(170, 130, 50), neg=(160, 50, 60),
    line=(212, 208, 206), solid='#dedad8', title_on=(36, 34, 40), title_off=(150, 146, 150), shadow=(30, 30, 40), band=(222, 218, 218), tuft=HEATH, grass=MOSS)
TEMP = variant('Moorland', 'tempest', 'Tempest (dark)', True,
    win=(28, 30, 34), view=(18, 19, 22), surf=(40, 42, 48), text=(226, 226, 230), muted=(136, 138, 146),
    accent=(190, 150, 200), selbg=(70, 60, 80), link=(180, 190, 210), visited=(200, 170, 200), pos=(150, 180, 140), neu=(210, 190, 110), neg=(220, 100, 100),
    line=(0, 0, 0), solid='#1c1e22', title_on=(232, 232, 236), title_off=(96, 98, 106), shadow=(0, 0, 0), band=(34, 36, 42), tuft=(150, 110, 150), grass=(90, 100, 80))
V = (HEATHER, TEMP)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """moor grass and heather along the foot of the band, every blade bent hard the same way by the wind"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        for dx, h, c in ((1, 8, 'grass'), (4, 10, 'grass'), (7, 7, 'tuft'), (9, 9, 'grass')):
            x = b + dx
            out.append(pth(f'M{x:.2f},{yb:.2f} Q{x + 1:.2f},{yb - h * 0.6:.2f} {x + h * 0.55:.2f},{yb - h:.2f}', stroke=P[c], sw=1, sop=0.9 * a))
        out.append(circ(b + 7 + 7 * 0.55, yb - 7, 1, P['tuft'], a))
    return out

def btn(P, kind, st, bw, bh):
    """small casement windows with diamond leading; close has a storm-red pane"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    pane = (160, 60, 70) if kind == 'close' else ((200, 206, 210) if not P['dark'] else (110, 120, 136))
    if hov: pane = mix(pane, WHITE, 0.3)
    lead = (50, 50, 54)
    lat = ''.join(pth(f'M{cx - 7 + k * 4.6:.2f},{cy - 7:.2f} L{cx + 7:.2f},{cy + 7 - k * 4.6:.2f}', stroke=lead, sw=0.5, sop=op * 0.8) + pth(f'M{cx + 7 - k * 4.6:.2f},{cy - 7:.2f} L{cx - 7:.2f},{cy + 7 - k * 4.6:.2f}', stroke=lead, sw=0.5, sop=op * 0.8) for k in range(3))
    return rr(cx - 8, cy - 8, 16, 16, 1, PEAT, op) + rect(cx - 7, cy - 7, 14, 14, hexp(pane, op)) + lat + glyph(kind, cx, cy, 2, (30, 26, 30), op, 1.4)

def pop_ex(P, n, x, y, w_, h_):
    return [pth(f'M{x + w_ - 18:.2f},{y + 14:.2f} Q{x + w_ - 14:.2f},{y + 8:.2f} {x + w_ - 6:.2f},{y + 6:.2f}', stroke=P['grass'], sw=1.4, sop=0.8)] if n == 'topright' else []

S = dict(name='Moorland', slug='moorland', default='heather', aliases='light=heather dark=tempest', variants=V,
         widget=('org.kde.moorland.heath', 'Heath', '120,100,460,440'),
         font=('Cormorant Unicase', 500, 15, 'cormorantunicase', 'CormorantUnicase-Medium.ttf'),
         wm_font='Cormorant Unicase,12,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Wild Yorkshire moors: an old farmhouse in the wind, thorn trees bent one way, heather and a branch at the window.',
         deco_desc='A grey-mauve title band with moor grass and heather bent hard by the wind along its foot; diamond-paned casement buttons',
         lnf_desc='An 1847 novel of wild love on the moors: heather mauve, storm slate and thorn trees bent by the wind.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('tuft', 2, 0.85), ('grass', 1, 0.8)]),
         task=focus_task('tuft', 'grass', r=2), pop_r=2, panel_r=2,
         splash=dict(title='Moorland', sub='the wind never drops up here', style='bar', letter=4, weight='Font.Medium', size=68),
         icon_cols=[HEATH, MOSS, SLATE, COTTON])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
