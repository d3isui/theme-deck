"""Scrollrun — a 2000s ninja-adventure anime mood: a hidden village in an endless forest, rooftop running at dawn, training
scrolls and brush-ink seals, a noodle stand after practice, loud underdog determination and friendships forged in a
long string of exams and rivalries. Light 'Daybreak' by default (warm orange, parchment and forest green), dark
'Nightwatch' (black, ember orange and deep night blue)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
EMBER, PARCH, FOREST, INKS2, NIGHTB = (240, 120, 30), (240, 226, 190), (50, 110, 60), (30, 24, 20), (30, 40, 70)

DAWN = variant('Scrollrun', 'daybreak', 'Daybreak (light)', False,
    win=(246, 236, 214), view=(252, 246, 232), surf=(234, 220, 192), text=(40, 28, 20), muted=(124, 104, 84),
    accent=EMBER, selbg=(170, 80, 20), link=(40, 100, 60), visited=(120, 70, 90), pos=(60, 130, 50), neu=(220, 150, 30), neg=(190, 50, 40),
    line=(232, 220, 196), solid='#f2e6cc', title_on=(40, 28, 20), title_off=(170, 152, 130), shadow=(60, 40, 20), band=(244, 232, 206), tag=PARCH, mark=(180, 40, 30))
NWATCH = variant('Scrollrun', 'nightwatch', 'Nightwatch (dark)', True,
    win=(20, 22, 32), view=(11, 12, 20), surf=(31, 34, 48), text=(244, 236, 222), muted=(150, 146, 150),
    accent=EMBER, selbg=(130, 60, 20), link=(240, 200, 150), visited=(210, 170, 190), pos=(150, 210, 140), neu=EMBER, neg=(240, 90, 80),
    line=(0, 0, 0), solid='#141620', title_on=(248, 240, 228), title_off=(104, 102, 112), shadow=(0, 0, 0), band=(26, 28, 40), tag=(220, 200, 160), mark=EMBER)
V = (DAWN, NWATCH)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """little paper talismans hanging along the foot of the band from a thin cord, one every 24 px, each with a brush stroke"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 11
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out.append(band_rect(n, bx0, by0, bw, yb, 0.7, hexp(P['mark'], 0.6 * a)))
    for b in bases:
        x = b + 12
        out.append(rect(x - 2.4, yb + 0.6, 4.8, 8.6, hexp(P['tag'], a)))
        out.append(pth(f'M{x:.2f},{yb + 2:.2f} Q{x + 1:.2f},{yb + 5:.2f} {x - 0.6:.2f},{yb + 8:.2f}', stroke=P['mark'], sw=1, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """bamboo cut end-on: a green ring round a pale core with growth rings; close is ember orange"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    rim = EMBER if kind == 'close' else (90, 150, 70)
    if hov: rim = mix(rim, WHITE, 0.3)
    return (circ(cx, cy, 8, rim, op) + circ(cx, cy, 6.2, (236, 220, 170), op) + circ(cx, cy, 4.2, None, op, stroke=(200, 180, 130), sw=0.6, sop=op)
            + glyph(kind, cx, cy, 1.6, (60, 40, 20), op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 12, y + 4, 4.4, 9, hexp(P['tag'], 0.95)), pth(f'M{x + w_ - 10:.2f},{y + 6:.2f} L{x + w_ - 10:.2f},{y + 11:.2f}', stroke=P['mark'], sw=1, sop=0.95)] if n == 'topright' else []

S = dict(name='Scrollrun', slug='scrollrun', default='daybreak', aliases='light=daybreak dark=nightwatch', variants=V,
         widget=('org.kde.scrollrun.scroll', 'Scroll', '120,100,460,440'),
         font=('Mogra', 400, 15, 'mogra', 'Mogra-Regular.ttf'),
         wm_font='Mogra,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A hidden village in an endless forest: rooftop running at dawn, training scrolls, brush-ink seals and a noodle stand.',
         deco_desc='A warm parchment title band with little paper talismans hanging along its foot, one every 24 px; bamboo-end buttons',
         lnf_desc='A 2000s ninja-adventure mood: a forest village, training scrolls, brush ink and a bowl of noodles after practice.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(EMBER, 2, 0.95), (FOREST, 1, 0.8)]),
         task=focus_task(EMBER, FOREST, r=6), pop_r=6, panel_r=6,
         splash=dict(title='Scrollrun', sub='never back down from the next exam', style='blocks', letter=2, weight='Font.Normal', size=68),
         icon_cols=[EMBER, PARCH, FOREST, NIGHTB])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
