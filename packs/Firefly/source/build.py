"""Firefly — a late-80s hand-drawn film about a brother and sister in the countryside in the last summer of a long war,
kept to its quiet, tender moments: fireflies over a pond at night, reeds and rice paddies, a hillside shelter, a small
round tin of fruit drops and the summer sea. Dark 'Summerdusk' by default (deep blue-green night with yellow-green
glows), light 'Paddy' (summer green and sky)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GLOWF, REEDF, TINF, DROPR, DROPO, DROPG = (210, 240, 110), (70, 100, 70), (190, 60, 50), (220, 60, 60), (240, 150, 50), (110, 190, 90)

DUSKF = variant('Firefly', 'summerdusk', 'Summerdusk (dark)', True,
    win=(14, 26, 30), view=(8, 16, 20), surf=(22, 38, 44), text=(226, 236, 216), muted=(130, 156, 146),
    accent=GLOWF, selbg=(50, 80, 60), link=(190, 230, 170), visited=(210, 180, 200), pos=(160, 220, 140), neu=(240, 210, 110), neg=(240, 110, 100),
    line=(0, 0, 0), solid='#0c1a1e', title_on=(232, 242, 222), title_off=(84, 110, 104), shadow=(0, 0, 0), band=(16, 30, 36), reed=(40, 66, 56))
PADDY = variant('Firefly', 'paddy', 'Paddy (light)', False,
    win=(232, 240, 224), view=(244, 248, 238), surf=(216, 228, 204), text=(32, 44, 30), muted=(104, 122, 100),
    accent=(90, 140, 60), selbg=(60, 100, 60), link=(50, 110, 130), visited=(120, 70, 90), pos=(70, 130, 60), neu=(190, 140, 40), neg=(180, 60, 50),
    line=(210, 222, 198), solid='#dfe9d4', title_on=(32, 44, 30), title_off=(150, 166, 144), shadow=(30, 50, 30), band=(222, 234, 212), reed=REEDF)
V = (DUSKF, PADDY)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """reeds along the foot of the band and fireflies glowing among them"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        for dx, h, lean in ((2, 9, -1), (5, 12, 1), (15, 8, 1.4), (19, 11, -0.8)):
            out.append(pth(f'M{b + dx:.2f},{yb:.2f} Q{b + dx + lean * 0.4:.2f},{yb - h * 0.6:.2f} {b + dx + lean:.2f},{yb - h:.2f}', stroke=P['reed'], sw=1, sop=a))
        for dx, dy in ((10, 9), (22, 13)):
            out.append(circ(b + dx, yb - dy, 2.6, GLOWF, 0.22 * a)); out.append(circ(b + dx, yb - dy, 1, GLOWF, a))
    return out

def btn(P, kind, st, bw, bh):
    """round boiled fruit drops dusted with sugar: orange, green, and red for close"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = DROPR if kind == 'close' else (DROPO if kind == 'minimize' else DROPG)
    if hov: col = mix(col, WHITE, 0.25)
    return (circ(cx, cy, 7.8, mix(col, (0, 0, 0), 0.25), op) + circ(cx, cy - 0.4, 7, col, op) + circ(cx - 2.4, cy - 2.8, 2, WHITE, op * 0.5)
            + ''.join(circ(cx + dx, cy + dy, 0.5, WHITE, op * 0.6) for dx, dy in ((3, 2), (-3, 3), (4, -2), (0, 4)))
            + glyph(kind, cx, cy, 1.8, (60, 20, 10), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 16, y + 11, 4, GLOWF, 0.25), circ(x + w_ - 16, y + 11, 1.5, GLOWF, 1)] if n == 'topright' else []

S = dict(name='Firefly', slug='firefly', default='summerdusk', aliases='dark=summerdusk light=paddy', variants=V,
         widget=('org.kde.firefly.pond', 'Pond', '120,100,460,440'),
         font=('Coming Soon', 400, 14, 'comingsoon', 'ComingSoon-Regular.ttf'),
         wm_font='Coming Soon,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Fireflies over a pond on a summer night, reeds and rice paddies and a small round tin of fruit drops.',
         deco_desc='A deep blue-green title band with reeds along its foot and fireflies glowing among them; fruit-drop buttons',
         lnf_desc='A quiet hand-drawn summer: fireflies over a pond, reeds, rice paddies and a tin of fruit drops.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=8, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('reed', 2, 0.95), (GLOWF, 1, 0.6)]),
         task=focus_task(GLOWF, TINF, r=8, alpha=0.12), pop_r=8, panel_r=8,
         splash=dict(title='firefly', sub='a summer night by the pond', style='dots', letter=2, weight='Font.Normal', size=62),
         icon_cols=[GLOWF, REEDF, TINF, DROPO])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
