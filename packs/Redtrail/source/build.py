"""Redtrail — a late-80s cyberpunk anime-film mood: a rebuilt neon megacity decades after a war, biker gangs howling down
elevated highways at night, tail-lights smearing into long red streaks, riot police, secret labs, and a city that might
crack open at any moment. Dark 'Neocity' by default (night black, tail-light red, neon cyan and sodium amber), light
'Flare' (blinding white heat with red and black)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
TAIL, NEONC, SODIUM, NIGHTR, FLAREW = (236, 30, 36), (60, 220, 240), (250, 170, 50), (10, 10, 16), (250, 248, 240)

NEO = variant('Redtrail', 'neocity', 'Neocity (dark)', True,
    win=(14, 14, 20), view=(7, 7, 11), surf=(26, 26, 34), text=(240, 238, 242), muted=(140, 136, 150),
    accent=TAIL, selbg=(130, 16, 22), link=(140, 220, 240), visited=(220, 170, 220), pos=(150, 230, 160), neu=SODIUM, neg=TAIL,
    line=(0, 0, 0), solid='#0e0e14', title_on=(244, 242, 246), title_off=(98, 94, 108), shadow=(0, 0, 0), band=(16, 16, 22), streak=TAIL)
FLARE = variant('Redtrail', 'flare', 'Flare (light)', False,
    win=(246, 244, 238), view=(252, 251, 248), surf=(232, 228, 220), text=(14, 12, 16), muted=(110, 104, 110),
    accent=TAIL, selbg=(30, 26, 34), link=(20, 110, 140), visited=(120, 50, 90), pos=(40, 130, 60), neu=(200, 120, 20), neg=TAIL,
    line=(230, 226, 218), solid='#f4f2ec', title_on=(14, 12, 16), title_off=(160, 154, 150), shadow=(20, 10, 10), band=(250, 249, 244), streak=TAIL)
V = (NEO, FLARE)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """red tail-light streaks racing along the foot of the band, long fading tails with a hot white head, one every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 4
    out = []
    for b in bases:
        i = int(round((b - bx0) / 24)); y = yb - (i % 3) * 2.2; L = (12, 18, 9)[i % 3]
        out.append(rect(b + 20 - L, y - 0.7, L, 1.4, hexp(P['streak'], 0.45 * a)))
        out.append(rect(b + 20 - L * 0.45, y - 0.9, L * 0.45, 1.8, hexp(P['streak'], 0.9 * a)))
        out.append(circ(b + 20.5, y, 1.3, (255, 230, 220), a))
    return out

def btn(P, kind, st, bw, bh):
    """round tail-light lenses with a ribbed reflector; minimise and maximise glow dim, close burns full brake-light red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    lens = TAIL if kind == 'close' or hov else mix(TAIL, (40, 0, 0), 0.45)
    ribs = ''.join(circ(cx, cy, rr, None, op, stroke=mix(lens, WHITE, 0.25), sw=0.4, sop=op * 0.7) for rr in (2.6, 4.4))
    return (circ(cx, cy, 8.2, (30, 30, 36), op) + circ(cx, cy, 6.8, lens, op) + ribs + circ(cx - 2.4, cy - 2.6, 1.2, WHITE, op * 0.7)
            + glyph(kind, cx, cy, 1.6, WHITE, op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 22, y + 9.3, 10, 1.4, hexp(P['streak'], 0.5)), circ(x + w_ - 10, y + 10, 2, P['streak'], 0.95)] if n == 'topright' else []

S = dict(name='Redtrail', slug='redtrail', default='neocity', aliases='dark=neocity light=flare', variants=V,
         widget=('org.kde.redtrail.highway', 'Highway', '120,100,460,440'),
         font=('Fugaz One', 400, 15, 'fugazone', 'FugazOne-Regular.ttf'),
         wm_font='Fugaz One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A rebuilt neon megacity: biker gangs on elevated highways at night, tail-lights smeared into long red streaks.',
         deco_desc='A night-black title band with red tail-light streaks racing along its foot, white-hot heads; tail-light lens buttons',
         lnf_desc='A late-80s cyberpunk film mood: a neon megacity, elevated highways and long red tail-light streaks.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('streak', 2, 0.95), (NEONC, 1, 0.7)]),
         task=focus_task('streak', NEONC, r=0, alpha=0.12), pop_r=0, panel_r=0,
         splash=dict(title='REDTRAIL', sub='the whole city in your rear-view mirror', style='blocks', letter=4, weight='Font.Normal', size=64),
         icon_cols=[TAIL, NEONC, SODIUM, NIGHTR])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
