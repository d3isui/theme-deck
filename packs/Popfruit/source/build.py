"""Popfruit — a 1967 art-rock debut made inside a silver-foiled pop-art studio, taken from the scene rather than the sleeve:
gallery-white walls, loud silkscreen prints repeated in a grid, off-register colour, drones and viola, leather and
sunglasses indoors. Light 'Gallery' by default (white with loud silkscreen inks), dark 'Silverfoil' (black and foil
silver, like the studio walls)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BANANA, SPECK, FLESH, FOIL, INKP2 = (250, 214, 50), (90, 60, 30), (240, 170, 170), (190, 192, 196), (14, 14, 14)

GAL = variant('Popfruit', 'gallery', 'Gallery (light)', False,
    win=(248, 248, 246), view=(255, 255, 255), surf=(236, 236, 232), text=(14, 14, 14), muted=(110, 110, 106),
    accent=(200, 150, 0), selbg=(60, 60, 60), link=(40, 80, 160), visited=(120, 60, 110), pos=(60, 130, 60), neu=(200, 150, 0), neg=(190, 50, 50),
    line=(228, 228, 224), solid='#f8f8f6', title_on=(14, 14, 14), title_off=(160, 160, 156), shadow=(20, 20, 20), band=(252, 252, 250), fruit=BANANA)
FOILV = variant('Popfruit', 'silverfoil', 'Silverfoil (dark)', True,
    win=(24, 24, 26), view=(12, 12, 14), surf=(38, 38, 42), text=(236, 236, 238), muted=(150, 150, 156),
    accent=BANANA, selbg=(80, 80, 90), link=(210, 210, 220), visited=(220, 190, 210), pos=(170, 210, 150), neu=BANANA, neg=(240, 100, 100),
    line=(0, 0, 0), solid='#18181a', title_on=(240, 240, 242), title_off=(100, 100, 106), shadow=(0, 0, 0), band=(34, 34, 38), fruit=BANANA)
V = (GAL, FOILV)

def banana(cx, cy, s, op, col=BANANA):
    return (pth(f'M{cx - 7 * s:.2f},{cy - 2 * s:.2f} Q{cx - 2 * s:.2f},{cy + 5 * s:.2f} {cx + 7 * s:.2f},{cy - 1 * s:.2f} Q{cx - 1 * s:.2f},{cy + 2 * s:.2f} {cx - 7 * s:.2f},{cy - 2 * s:.2f} Z', fill=col, op=op, stroke=INKP2, sw=0.5, sop=op * 0.8)
            + rect(cx + 6.4 * s, cy - 2.2 * s, 1.6 * s, 1.4 * s, hexp(SPECK, op)) + circ(cx - 1 * s, cy + 1 * s, 0.4 * s, SPECK, op) + circ(cx + 2 * s, cy + 0.8 * s, 0.35 * s, SPECK, op))

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a silkscreen row of halftone dots along the foot of the band, yellow, pink and cyan in turn, each printed off-register over a black one"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.35
    yb = by0 + TT - 6
    out = []
    for k, b in enumerate(bases):
        col = ((250, 214, 50), (230, 66, 140), (60, 200, 220))[int(round((b - bx0) / 12)) % 3]
        out.append(circ(b + 6.8, yb + 0.8, 3, INKP2, 0.8 * a) + circ(b + 6, yb, 3, col, 0.95 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round silkscreen dots: yellow with a brown speck; close is the peeled pink"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = FLESH if kind == 'close' else BANANA
    if hov: col = mix(col, WHITE, 0.3)
    return circ(cx + 0.8, cy + 0.8, 7.4, INKP2, op * 0.8) + circ(cx, cy, 7.4, col, op) + circ(cx + 4, cy - 3.6, 0.8, SPECK, op) + glyph(kind, cx, cy, 2, INKP2, op, 1.5)

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 9.4, y + 10.6, 3.2, INKP2, 0.8) + circ(x + w_ - 10, y + 10, 3.2, (230, 66, 140), 0.95)] if n == 'topright' else []

S = dict(name='Popfruit', slug='popfruit', default='gallery', aliases='light=gallery dark=silverfoil', variants=V,
         widget=('org.kde.popfruit.peel', 'Peel', '120,100,460,440'),
         font=('Urbanist', 600, 14, 'urbanist', 'Urbanist[wght].ttf'),
         wm_font='Urbanist,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Gallery-white walls, a grid of loud off-register silkscreen prints, a studio of silver foil, drones and sunglasses indoors.',
         deco_desc='A gallery-white title band with a row of off-register silkscreen dots in yellow, pink and cyan along its foot; silkscreen-dot buttons',
         lnf_desc='A 1967 art-rock debut from a silver-foiled pop-art studio: gallery white, loud silkscreen prints and drones.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('fruit', 2, 0.95), (SPECK, 1, 0.6)]),
         task=focus_task('fruit', SPECK, r=0), pop_r=0, panel_r=0,
         splash=dict(title='popfruit', sub='silkscreened one at a time', style='blocks', letter=4, weight='Font.DemiBold', size=60),
         icon_cols=[BANANA, (230, 66, 140), (60, 200, 220), FOIL])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
