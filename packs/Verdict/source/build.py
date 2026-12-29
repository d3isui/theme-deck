"""Verdict — twelve men locked in a hot jury room on the hottest day of the year, one vote against eleven, slowly turning:
scuffed institutional green walls, a long wooden table, a broken wall fan, sweat, a thunderstorm at the window, and pencil
tallies of the votes. Light 'Deliberation' by default (sweltering daylight), dark 'Thunderstorm'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
WALLG, TABLE, PENCIL, GUILTY, NOTG, BRASSV = (170, 182, 160), (110, 74, 44), (60, 58, 56), (170, 40, 34), (230, 226, 210), (180, 150, 80)

DELIB = variant('Verdict', 'deliberation', 'Deliberation (light)', False,
    win=(226, 228, 214), view=(240, 240, 230), surf=(208, 214, 196), text=(30, 32, 28), muted=(104, 108, 98),
    accent=GUILTY, selbg=(80, 96, 70), link=(50, 80, 110), visited=(120, 70, 50), pos=(60, 110, 60), neu=(170, 120, 30), neg=GUILTY,
    line=(176, 182, 166), solid='#a8b69c', title_on=(30, 32, 28), title_off=(150, 154, 142), shadow=(30, 34, 24), band=(214, 220, 200), mark=PENCIL)
STORM = variant('Verdict', 'thunderstorm', 'Thunderstorm (dark)', True,
    win=(26, 30, 28), view=(16, 19, 18), surf=(38, 44, 40), text=(222, 226, 216), muted=(136, 144, 132),
    accent=(220, 200, 140), selbg=(70, 60, 40), link=(170, 200, 210), visited=(210, 160, 130), pos=(150, 190, 140), neu=(220, 190, 110), neg=(220, 80, 70),
    line=(0, 0, 0), solid='#1c2220', title_on=(232, 234, 226), title_off=(104, 110, 102), shadow=(0, 0, 0), band=(34, 40, 36), mark=(200, 204, 192))
V = (DELIB, STORM)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """pencil tallies along the foot: four upright strokes and a slash through them, one bundle every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 8
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    out = []
    for base in range(int(k0), int(x1) + 24, 24):
        l = base + 4
        if l < x0 or l + 14 > x1: continue
        for j in range(4):
            out.append(pth(f'M{l + j * 3:.2f},{y:.2f} L{l + j * 3 + 0.4:.2f},{y + 6:.2f}', stroke=P['mark'], sw=0.9, sop=0.8 * a))
        out.append(pth(f'M{l - 1.5:.2f},{y + 5:.2f} L{l + 11:.2f},{y + 1:.2f}', stroke=P['mark'], sw=0.9, sop=0.8 * a))
    return out

def btn(P, kind, st, bw, bh):
    """folded ballot slips on a wooden table; close is a slip marked in red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    paper = (250, 248, 238) if not hov else (255, 252, 220)
    out = [rect(cx - 8, cy - 6.4, 16, 12.8, hexp((0, 0, 0), op * 0.25)), rect(cx - 7.6, cy - 7, 15.2, 12.8, hexp(paper, op)),
           rect(cx - 7.6, cy - 1, 15.2, 0.6, hexp((200, 196, 180), op))]
    out.append(glyph(kind, cx, cy - 0.6, 2.0, GUILTY if kind == 'close' else PENCIL, op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a pencil tally bundle in the top-right corner of popups"""
    if n != 'topright': return []
    l = x + w_ - 24
    return [pth(f'M{l + j * 3:.2f},{y + 6:.2f} L{l + j * 3 + 0.4:.2f},{y + 14:.2f}', stroke=P['mark'], sw=1, sop=0.6) for j in range(4)] + \
           [pth(f'M{l - 2:.2f},{y + 13:.2f} L{l + 12:.2f},{y + 7:.2f}', stroke=GUILTY, sw=1, sop=0.7)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(TABLE, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=2, fill=hexp(WALLG, 0.25), extra=pill_extra(side, hexp(GUILTY), 2, 1))
    return None

S = dict(name='Verdict', slug='verdict', default='deliberation', aliases='light=deliberation dark=thunderstorm', variants=V,
         widget=('org.kde.verdict.jury', 'Jury', '120,100,460,440'),
         font=('Fjalla One', 400, 14, 'fjallaone', 'FjallaOne-Regular.ttf'),
         wm_font='Fjalla One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Scuffed institutional green, a long wooden table, a wall fan, a storm at the window and pencil tallies.',
         deco_desc='A pale-green title band with pencil vote tallies along its foot; folded ballot-slip buttons, the close marked red',
         lnf_desc='Twelve men locked in a sweltering jury room, one vote against eleven, slowly turning.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=1, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='verdict', sub='the room is hot', style='bar', letter=8, weight='Font.Normal', size=68),
         icon_cols=[WALLG, TABLE, GUILTY, NOTG])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
