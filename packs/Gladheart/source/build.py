"""Gladheart — a late-90s Italian tragicomedy, kept to its sunny first half and its tender heart: a waiter cycling down
Tuscan lanes, cypress rows on golden hills, terracotta roofs, a hat that keeps being swapped, an evening at the opera, and
a father who turns every hard day into a game for his son. Light 'Tuscany' by default (sun-gold, terracotta, cypress
green), dark 'Opera' (red velvet and gilt)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GOLDG, TERRAG, CYPRESS, VELVET, SKYG = (232, 190, 100), (196, 100, 60), (50, 80, 50), (130, 26, 36), (160, 200, 220)

TUSC = variant('Gladheart', 'tuscany', 'Tuscany (light)', False,
    win=(248, 238, 214), view=(252, 247, 232), surf=(238, 222, 190), text=(56, 38, 22), muted=(140, 112, 80),
    accent=TERRAG, selbg=(150, 76, 44), link=(60, 100, 140), visited=(130, 60, 80), pos=(70, 120, 60), neu=(200, 140, 30), neg=(180, 60, 40),
    line=(232, 216, 186), solid='#f4e6c4', title_on=(56, 38, 22), title_off=(176, 156, 126), shadow=(80, 50, 20), band=(246, 228, 186), hill=(220, 186, 110))
OPERA = variant('Gladheart', 'opera', 'Opera (dark)', True,
    win=(44, 14, 18), view=(30, 8, 12), surf=(60, 20, 26), text=(250, 230, 206), muted=(190, 140, 120),
    accent=GOLDG, selbg=(120, 30, 40), link=(240, 200, 140), visited=(230, 160, 170), pos=(170, 200, 130), neu=(240, 200, 100), neg=(250, 110, 90),
    line=(0, 0, 0), solid='#2c0c10', title_on=(255, 236, 210), title_off=(140, 90, 86), shadow=(0, 0, 0), band=(56, 16, 22), hill=(110, 30, 38))
V = (TUSC, OPERA)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """golden hills rolling along the foot of the band with a slim cypress standing on every crest"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    cyp = CYPRESS if not P['dark'] else GOLDG
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 12:.2f},{yb - 12:.2f} {b + 24:.2f},{yb:.2f} Z', fill=P['hill'], op=a))
        out.append(pth(f'M{b + 12:.2f},{yb - 15.5:.2f} Q{b + 14.2:.2f},{yb - 10:.2f} {b + 13.2:.2f},{yb - 5.4:.2f} L{b + 10.8:.2f},{yb - 5.4:.2f} Q{b + 9.8:.2f},{yb - 10:.2f} {b + 12:.2f},{yb - 15.5:.2f} Z', fill=cyp, op=a))
    return out

def btn(P, kind, st, bw, bh):
    """little daisies: white petals round a golden heart; close has rose-red petals"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    pet = (220, 80, 90) if kind == 'close' else (252, 250, 244)
    if hov: pet = mix(pet, GOLDG, 0.3)
    petals = ''.join(circ(cx + 5 * math.cos(k * math.pi / 4), cy + 5 * math.sin(k * math.pi / 4), 3, pet, op, stroke=mix(pet, (0, 0, 0), 0.2), sw=0.5, sop=op) for k in range(8))
    return petals + circ(cx, cy, 4, GOLDG, op) + glyph(kind, cx, cy, 1.4, (90, 50, 20), op, 1.1)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx = x + w_ - 16; cy = y + 12
    return [pth(f'M{cx - 8:.2f},{cy + 2:.2f} Q{cx:.2f},{cy - 2:.2f} {cx + 8:.2f},{cy + 2:.2f} Z', fill=P['muted'], op=0.6), rr(cx - 4, cy - 6, 8, 7, 2, P['muted'], 0.6)]

S = dict(name='Gladheart', slug='gladheart', default='tuscany', aliases='light=tuscany dark=opera', variants=V,
         widget=('org.kde.gladheart.piazza', 'Piazza', '120,100,460,440'),
         font=('Playball', 400, 16, 'playball', 'Playball-Regular.ttf'),
         wm_font='Playball,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Cycling down Tuscan lanes past cypress rows and terracotta roofs, a swapped hat and an evening at the opera.',
         deco_desc='A sun-gold title band with golden hills rolling along its foot and a slim cypress on every crest; daisy buttons',
         lnf_desc='A sunny Italian tragicomedy\'s tender heart: Tuscan hills, cypresses, terracotta and a night at the opera.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=10, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(TERRAG, 2, 0.9), (CYPRESS, 1, 0.8)]),
         task=focus_task(GOLDG, TERRAG, r=10), pop_r=10, panel_r=10,
         splash=dict(title='Gladheart', sub='downhill on a borrowed bicycle', style='dots', letter=1, weight='Font.Normal', size=78),
         icon_cols=[GOLDG, TERRAG, CYPRESS, SKYG])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
