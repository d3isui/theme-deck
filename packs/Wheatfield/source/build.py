"""Wheatfield — a 2000 sword-and-sandal epic: a general's hand brushing through a golden wheat field at dusk, a frozen
northern forest battle, a long road to a provincial arena of sand, then marble, purple and gold in the great amphitheatre
of the capital, rose petals and a dream of going home. Light 'Harvest' by default (wheat gold and stone), dark 'Arena'
(night, torchlight and imperial red)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
WHEAT, BRONZE, IMPRED, MARBLE, PURPLEW = (222, 184, 100), (170, 120, 60), (150, 30, 30), (232, 226, 214), (90, 40, 90)

HARVW = variant('Wheatfield', 'harvest', 'Harvest (light)', False,
    win=(240, 232, 212), view=(248, 244, 232), surf=(228, 216, 190), text=(52, 40, 26), muted=(132, 114, 88),
    accent=BRONZE, selbg=(120, 86, 46), link=(110, 80, 40), visited=(110, 50, 80), pos=(90, 120, 60), neu=(200, 150, 40), neg=IMPRED,
    line=(226, 214, 188), solid='#eee2c8', title_on=(52, 40, 26), title_off=(176, 160, 132), shadow=(80, 60, 30), band=(242, 230, 202), stalk=(196, 156, 76))
ARENA = variant('Wheatfield', 'arena', 'Arena (dark)', True,
    win=(32, 20, 16), view=(20, 12, 10), surf=(46, 30, 24), text=(244, 228, 204), muted=(176, 140, 110),
    accent=(230, 170, 80), selbg=(120, 30, 30), link=(240, 200, 140), visited=(210, 160, 200), pos=(170, 200, 130), neu=(240, 200, 90), neg=(250, 90, 70),
    line=(0, 0, 0), solid='#20140f', title_on=(250, 234, 210), title_off=(126, 96, 80), shadow=(0, 0, 0), band=(40, 24, 18), stalk=(200, 150, 70))
V = (HARVW, ARENA)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """ears of wheat standing along the foot of the band, leaning a little, four in every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        for dx, h, lean in ((3, 11, 1), (9, 13, 1.6), (15, 10, 0.8), (21, 12, 1.4)):
            x = b + dx
            out.append(pth(f'M{x:.2f},{yb:.2f} Q{x + lean * 0.3:.2f},{yb - h * 0.5:.2f} {x + lean:.2f},{yb - h:.2f}', stroke=P['stalk'], sw=0.8, sop=0.9 * a))
            for k in range(3):
                yy = yb - h + 1 + k * 1.8
                out.append(pth(f'M{x + lean - 1.6:.2f},{yy + 1.4:.2f} Q{x + lean - 1.4:.2f},{yy:.2f} {x + lean:.2f},{yy - 0.4:.2f} Q{x + lean + 1.4:.2f},{yy:.2f} {x + lean + 1.6:.2f},{yy + 1.4:.2f}', stroke=P['stalk'], sw=0.8, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """bronze coins with a raised rim and laurel dots; the close coin is struck in imperial red enamel"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    face = IMPRED if kind == 'close' else BRONZE
    if hov: face = mix(face, (255, 220, 140), 0.35)
    out = [circ(cx, cy, 8.4, mix(face, (0, 0, 0), 0.3), op), circ(cx, cy, 7.4, face, op), circ(cx, cy, 5.6, None, op, stroke=mix(face, WHITE, 0.3), sw=0.6, sop=op * 0.8)]
    out += [circ(cx + 6.4 * math.cos(k * math.pi / 6), cy + 6.4 * math.sin(k * math.pi / 6), 0.5, mix(face, WHITE, 0.4), op) for k in range(12)]
    out.append(glyph(kind, cx, cy, 2, (250, 236, 210), op, 1.3))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 16, y + 12
    return [pth(f'M{cx - 7:.2f},{cy + 4:.2f} Q{cx - 8:.2f},{cy - 4:.2f} {cx - 1:.2f},{cy - 6:.2f} M{cx + 7:.2f},{cy + 4:.2f} Q{cx + 8:.2f},{cy - 4:.2f} {cx + 1:.2f},{cy - 6:.2f}', stroke=P['stalk'], sw=1.4, sop=0.85)]

S = dict(name='Wheatfield', slug='wheatfield', default='harvest', aliases='light=harvest dark=arena', variants=V,
         widget=('org.kde.wheatfield.field', 'Field', '120,100,460,440'),
         font=('Cardo', 700, 15, 'cardo', 'Cardo-Bold.ttf'),
         wm_font='Cardo,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A hand brushing through golden wheat at dusk, an arena of sand, then marble, purple and gold in a great amphitheatre.',
         deco_desc='A wheat-gold title band with ears of wheat standing along its foot; bronze-coin buttons, the close in imperial red',
         lnf_desc='A sword-and-sandal epic: golden wheat at dusk, arena sand, marble, purple and gold.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=3, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(BRONZE, 2, 0.95), (IMPRED, 1, 0.8)]),
         task=focus_task('stalk', IMPRED, r=3), pop_r=3, panel_r=3,
         splash=dict(title='WHEATFIELD', sub='the long way back to the fields', style='bar', letter=8, weight='Font.Bold', size=60),
         icon_cols=[WHEAT, BRONZE, IMPRED, MARBLE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
