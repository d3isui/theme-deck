"""Duskgate — a 2000s supernatural sword-action anime mood: a high-schooler who can see ghosts, black robes and white
coats, a huge pale moon over city rooftops, paper lanterns on wires, an afterlife city of white walls and tiled roofs,
and fights that end in one clean stroke. Dark 'Moonlit' by default (ink black, bone white and a crimson edge), light
'Whiteout' (white walls, black ink and crimson)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INKD, BONE, CRIMD, MOONP, LANTD = (12, 12, 14), (236, 232, 224), (200, 24, 40), (246, 240, 220), (240, 160, 70)

MOONL = variant('Duskgate', 'moonlit', 'Moonlit (dark)', True,
    win=(16, 16, 18), view=(8, 8, 9), surf=(28, 28, 31), text=(238, 236, 230), muted=(140, 138, 134),
    accent=CRIMD, selbg=(110, 16, 28), link=(230, 226, 214), visited=(200, 170, 180), pos=(160, 210, 160), neu=LANTD, neg=(240, 70, 80),
    line=(0, 0, 0), solid='#101012', title_on=(242, 240, 234), title_off=(98, 96, 94), shadow=(0, 0, 0), band=(14, 14, 16), slash=BONE)
WHITEO = variant('Duskgate', 'whiteout', 'Whiteout (light)', False,
    win=(242, 240, 236), view=(250, 249, 246), surf=(228, 226, 220), text=(14, 14, 16), muted=(110, 108, 104),
    accent=CRIMD, selbg=(30, 30, 34), link=(40, 40, 60), visited=(110, 50, 70), pos=(40, 120, 60), neu=(190, 120, 30), neg=CRIMD,
    line=(226, 224, 218), solid='#f0eee8', title_on=(14, 14, 16), title_off=(156, 154, 150), shadow=(10, 10, 12), band=(246, 245, 241), slash=INKD)
V = (MOONL, WHITEO)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """single clean diagonal brush slashes along the foot of the band, one every 24 px, every fourth tipped in crimson"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 2
    out = []
    for b in bases:
        i = int(round((b - bx0) / 24))
        col = CRIMD if i % 4 == 2 else P['slash']
        out.append(pth(f'M{b + 6:.2f},{yb:.2f} Q{b + 12:.2f},{yb - 5:.2f} {b + 19:.2f},{yb - 9:.2f} L{b + 18:.2f},{yb - 7.6:.2f} Q{b + 12:.2f},{yb - 3.4:.2f} {b + 6:.2f},{yb:.2f} Z', fill=col, op=0.95 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round sword guards: a dark iron ring with four small openings round a centre slot; close is rimmed crimson"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    iron = (60, 60, 66) if P['dark'] else (40, 40, 44)
    rim = CRIMD if kind == 'close' else ((170, 168, 162) if P['dark'] else (120, 118, 112))
    if hov: rim = mix(rim, WHITE, 0.35)
    holes = ''.join(circ(cx + 4.8 * math.cos(k * math.pi / 2 + math.pi / 4), cy + 4.8 * math.sin(k * math.pi / 2 + math.pi / 4), 1, P['band'], op) for k in range(4))
    return circ(cx, cy, 8, rim, op) + circ(cx, cy, 6.8, iron, op) + holes + glyph(kind, cx, cy, 1.6, rim, op, 1.3)

def pop_ex(P, n, x, y, w_, h_):
    return [pth(f'M{x + w_ - 16:.2f},{y + 14:.2f} Q{x + w_ - 11:.2f},{y + 10:.2f} {x + w_ - 6:.2f},{y + 4:.2f}', stroke=CRIMD, sw=1.4, sop=0.95)] if n == 'topright' else []

S = dict(name='Duskgate', slug='duskgate', default='moonlit', aliases='dark=moonlit light=whiteout', variants=V,
         widget=('org.kde.duskgate.rooftops', 'Rooftops', '120,100,460,440'),
         font=('Six Caps', 400, 20, 'sixcaps', 'SixCaps.ttf'),
         wm_font='Six Caps,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Black robes under a huge pale moon: city rooftops, lanterns on wires, white walls of an afterlife city and one clean stroke.',
         deco_desc='An ink-black title band with single clean brush slashes along its foot, every fourth tipped in crimson; sword-guard buttons',
         lnf_desc='A 2000s supernatural sword-action mood: black and white, a huge moon over rooftops and a crimson edge.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=20),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('slash', 1, 0.8), (CRIMD, 2, 0.95)]),
         task=focus_task('slash', CRIMD, r=0, alpha=0.1), pop_r=0, panel_r=0,
         splash=dict(title='DUSKGATE', sub='one clean stroke under the moon', style='bar', letter=10, weight='Font.Normal', size=96),
         icon_cols=[INKD, BONE, CRIMD, MOONP])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
