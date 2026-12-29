"""Aurablast — a 90s martial-arts power-up anime mood: rocky wastelands and craters, fighters screaming as golden auras
flare around them, energy blasts lighting up the sky, mountains split in half, endless training, rivals turned friends
and numbers that just keep climbing. Dark 'Battlefield' by default (scorched rock, aura gold and blast orange), light
'Afterimage' (pale desert sky, sand and gold)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
AURA, BLAST, ROCK, SKYA, HUDA = (255, 214, 60), (250, 120, 30), (110, 80, 60), (120, 180, 230), (255, 176, 40)

BATTLE = variant('Aurablast', 'battlefield', 'Battlefield (dark)', True,
    win=(30, 24, 22), view=(18, 14, 13), surf=(44, 36, 32), text=(248, 240, 226), muted=(166, 148, 128),
    accent=AURA, selbg=(140, 70, 20), link=(250, 220, 150), visited=(230, 180, 180), pos=(170, 220, 130), neu=AURA, neg=(250, 90, 60),
    line=(0, 0, 0), solid='#1e1816', title_on=(252, 246, 234), title_off=(120, 104, 92), shadow=(0, 0, 0), band=(36, 29, 26), rock=(80, 60, 46), spark=AURA)
AFTER = variant('Aurablast', 'afterimage', 'Afterimage (light)', False,
    win=(242, 236, 222), view=(250, 246, 236), surf=(228, 218, 196), text=(46, 32, 20), muted=(128, 108, 88),
    accent=BLAST, selbg=(160, 80, 20), link=(40, 100, 160), visited=(120, 70, 100), pos=(70, 130, 50), neu=(210, 150, 20), neg=(200, 50, 30),
    line=(228, 218, 198), solid='#eee6d4', title_on=(46, 32, 20), title_off=(170, 154, 134), shadow=(80, 50, 20), band=(238, 230, 212), rock=(170, 130, 96), spark=BLAST)
V = (BATTLE, AFTER)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a jagged rocky ridge along the foot of the band with a spark of energy rising off it every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} L{b + 3:.2f},{yb - 3:.2f} L{b + 7:.2f},{yb - 2:.2f} L{b + 11:.2f},{yb - 5.6:.2f} L{b + 15:.2f},{yb - 2.4:.2f} L{b + 19:.2f},{yb - 3.6:.2f} L{b + 24:.2f},{yb:.2f} Z', fill=P['rock'], op=a))
        sx = b + 11
        out.append(pth(f'M{sx:.2f},{yb - 7:.2f} L{sx + 1.2:.2f},{yb - 10:.2f} L{sx:.2f},{yb - 9.6:.2f} L{sx + 0.6:.2f},{yb - 13:.2f}', stroke=P['spark'], sw=1.1, sop=0.95 * a))
    return out

def btn(P, kind, st, bw, bh):
    """charged energy orbs: a white-hot core in a golden halo; close is charged blast orange"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = BLAST if kind == 'close' else AURA
    if hov: col = mix(col, WHITE, 0.3)
    return (circ(cx, cy, 8.6, col, op * 0.25) + circ(cx, cy, 6.8, col, op) + circ(cx, cy, 3.8, mix(col, WHITE, 0.75), op)
            + glyph(kind, cx, cy, 1.6, (90, 40, 0), op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 10, 3.6, P['spark'], 0.3), circ(x + w_ - 10, y + 10, 2, mix(P['spark'], WHITE, 0.5), 0.95)] if n == 'topright' else []

S = dict(name='Aurablast', slug='aurablast', default='battlefield', aliases='dark=battlefield light=afterimage', variants=V,
         widget=('org.kde.aurablast.powerread', 'Powerread', '120,100,460,440'),
         font=('Iceland', 400, 17, 'iceland', 'Iceland-Regular.ttf'),
         wm_font='Iceland,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Rocky wastelands and craters, golden auras flaring, energy blasts across the sky and numbers that keep climbing.',
         deco_desc='A scorched title band with a jagged rocky ridge along its foot and a spark rising off it every 24 px; energy-orb buttons',
         lnf_desc='A 90s martial-arts power-up mood: craters, golden auras, energy blasts and a power reading that keeps climbing.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(AURA, 2, 0.95), (BLAST, 1, 0.85)]),
         task=focus_task(AURA, BLAST, r=2), pop_r=2, panel_r=2,
         splash=dict(title='AURABLAST', sub='power reading still climbing', style='bar', letter=6, weight='Font.Normal', size=78),
         icon_cols=[AURA, BLAST, ROCK, SKYA])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
