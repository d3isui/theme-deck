"""Twinsun — the first chapter of a 70s space saga: a farm boy on a desert world of white domes and tall moisture
towers watching two suns set, sandcrawling scavengers, a cantina, a rusty freighter and the jump into a sky of streaking
stars. Light 'Dunes' by default (sand, pale sky and two suns), dark 'Lightspeed' (deep space and white star streaks)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SANDT, SUN1, SUN2, DOME, SKYT = (220, 186, 130), (255, 214, 120), (250, 150, 80), (236, 230, 216), (160, 190, 210)

DUNES = variant('Twinsun', 'dunes', 'Dunes (light)', False,
    win=(240, 228, 204), view=(248, 241, 226), surf=(228, 212, 180), text=(56, 40, 24), muted=(136, 112, 82),
    accent=(200, 110, 50), selbg=(140, 90, 50), link=(60, 110, 150), visited=(130, 70, 90), pos=(90, 130, 70), neu=(200, 140, 30), neg=(190, 60, 40),
    line=(226, 210, 180), solid='#eedcb8', title_on=(56, 40, 24), title_off=(176, 156, 126), shadow=(90, 60, 20), band=(244, 230, 200), dune=SANDT)
LIGHT = variant('Twinsun', 'lightspeed', 'Lightspeed (dark)', True,
    win=(12, 14, 22), view=(6, 7, 12), surf=(22, 24, 36), text=(232, 234, 242), muted=(130, 136, 160),
    accent=(250, 200, 100), selbg=(50, 60, 100), link=(150, 190, 250), visited=(210, 170, 220), pos=(140, 210, 150), neu=(250, 210, 100), neg=(250, 90, 80),
    line=(0, 0, 0), solid='#0a0c14', title_on=(240, 242, 250), title_off=(90, 96, 120), shadow=(0, 0, 0), band=(10, 12, 20), dune=(70, 76, 100))
V = (DUNES, LIGHT)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """low dunes along the foot of the band with two small suns, one large and pale, one smaller and orange, over each"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 8:.2f},{yb - 6:.2f} {b + 14:.2f},{yb - 3:.2f} Q{b + 19:.2f},{yb - 1:.2f} {b + 24:.2f},{yb:.2f} Z', fill=P['dune'], op=a))
        out.append(circ(b + 6, yb - 10, 2.2, SUN1, a)); out.append(circ(b + 11, yb - 8, 1.4, SUN2, a))
    return out

def btn(P, kind, st, bw, bh):
    """white desert domes with a dark round doorway; the close dome's door glows orange"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 + 1
    dome = mix(DOME, WHITE, 0.4) if hov else DOME
    door = SUN2 if kind == 'close' else (60, 50, 40)
    return (pth(f'M{cx - 9:.2f},{cy + 4:.2f} A9,9 0 0,1 {cx + 9:.2f},{cy + 4:.2f} Z', fill=dome, op=op, stroke=(150, 130, 100), sw=0.8, sop=op)
            + rect(cx - 10, cy + 4, 20, 1.6, hexp((150, 130, 100), op)) + circ(cx, cy - 0.6, 4.2, door, op)
            + glyph(kind, cx, cy - 0.6, 1.5, WHITE if kind != 'close' else (60, 30, 10), op, 1.1))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 20, y + 12, 4, SUN1, 0.85), circ(x + w_ - 11, y + 14, 2.6, SUN2, 0.85)] if n == 'topright' else []

S = dict(name='Twinsun', slug='twinsun', default='dunes', aliases='light=dunes dark=lightspeed', variants=V,
         widget=('org.kde.twinsun.binary', 'Binary', '120,100,460,440'),
         font=('Khand', 600, 15, 'khand', 'Khand-SemiBold.ttf'),
         wm_font='Khand,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A desert world of white domes and tall moisture towers under two setting suns, and a sky of streaking stars.',
         deco_desc='A sand-pale title band with low dunes along its foot and two small suns over each; white-dome buttons',
         lnf_desc='The first chapter of a 70s space saga: desert domes, two suns setting and the jump to streaking stars.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('dune', 2, 0.95), (SUN2, 1, 0.8)]),
         task=focus_task(SUN1, SUN2, r=6), pop_r=6, panel_r=6,
         splash=dict(title='twinsun', sub='two suns going down over the dunes', style='bar', letter=12, weight='Font.DemiBold', size=62),
         icon_cols=[SANDT, SUN1, SUN2, DOME])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
