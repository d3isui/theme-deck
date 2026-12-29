"""Bluefire — the fourth year at a school of witchcraft: a rough stone goblet burning with blue-white flame that spits out
names on scraps of parchment, a tournament of three tasks — a dragon's nest, the cold black lake, a hedge maze that shifts
in the dark — a Yule ball and a graveyard at the end. Dark 'Goblet' by default (night stone and blue fire), light 'Hedgemaze'
(summer-green hedges and old parchment)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
FLAMEB, FLAMEW, STONEB, PARCH, HEDGE = (70, 150, 255), (200, 230, 255), (110, 110, 118), (236, 222, 186), (50, 100, 56)

GOB = variant('Bluefire', 'goblet', 'Goblet (dark)', True,
    win=(18, 20, 28), view=(10, 12, 18), surf=(28, 30, 40), text=(226, 232, 244), muted=(130, 140, 160),
    accent=FLAMEB, selbg=(40, 60, 110), link=(150, 190, 255), visited=(190, 160, 230), pos=(140, 210, 160), neu=(230, 200, 100), neg=(240, 100, 100),
    line=(0, 0, 0), solid='#12141c', title_on=(232, 238, 250), title_off=(86, 92, 110), shadow=(0, 0, 0), band=(22, 24, 34), fire=FLAMEB)
MAZE = variant('Bluefire', 'hedgemaze', 'Hedgemaze (light)', False,
    win=(238, 232, 214), view=(246, 242, 230), surf=(224, 214, 190), text=(34, 40, 30), muted=(110, 110, 90),
    accent=(40, 100, 200), selbg=(40, 70, 50), link=(40, 90, 170), visited=(110, 60, 110), pos=HEDGE, neu=(180, 130, 30), neg=(170, 50, 40),
    line=(220, 210, 186), solid='#e8e0c8', title_on=(34, 40, 30), title_off=(160, 156, 136), shadow=(30, 40, 20), band=(214, 226, 196), fire=(60, 120, 220))
V = (GOB, MAZE)

def flame(cx, yb, h, col, op):
    return (pth(f'M{cx - 2.6:.2f},{yb:.2f} Q{cx - 3:.2f},{yb - h * 0.5:.2f} {cx:.2f},{yb - h:.2f} Q{cx + 3:.2f},{yb - h * 0.5:.2f} {cx + 2.6:.2f},{yb:.2f} Z', fill=col, op=op)
            + pth(f'M{cx - 1.2:.2f},{yb:.2f} Q{cx - 1.2:.2f},{yb - h * 0.35:.2f} {cx:.2f},{yb - h * 0.6:.2f} Q{cx + 1.2:.2f},{yb - h * 0.35:.2f} {cx + 1.2:.2f},{yb:.2f} Z', fill=FLAMEW, op=op))

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """small tongues of blue-white flame licking up from the foot of the band, three to every 24 px, over a stone ledge"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.3
    yb = by0 + TT - 2
    out = [band_rect(n, bx0, by0, bw, yb, 2, hexp(STONEB, a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out += [flame(b + 5, yb, 8, P['fire'], 0.9 * a), flame(b + 12, yb, 11, P['fire'], 0.9 * a), flame(b + 19, yb, 7, P['fire'], 0.9 * a)]
    return out

def btn(P, kind, st, bw, bh):
    """rough stone roundels with a blue flame burning in each; close burns hotter white"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    out = circ(cx, cy, 8.4, mix(STONEB, (0, 0, 0), 0.3), op) + circ(cx, cy - 0.4, 7.6, STONEB, op) + circ(cx, cy, 5.4, (30, 32, 40), op)
    if hov or kind == 'close': out += circ(cx, cy, 5, FLAMEB, op * 0.35)
    return out + glyph(kind, cx, cy, 2, FLAMEW if kind != 'close' else (255, 255, 255), op, 1.4)

def pop_ex(P, n, x, y, w_, h_):
    return [flame(x + w_ - 12, y + 16, 9, P['fire'], 0.85)] if n == 'topright' else []

S = dict(name='Bluefire', slug='bluefire', default='goblet', aliases='dark=goblet light=hedgemaze', variants=V,
         widget=('org.kde.bluefire.goblet', 'Goblet', '120,100,460,440'),
         font=('Kalnia', 600, 14, 'kalnia', 'Kalnia[wdth,wght].ttf'),
         wm_font='Kalnia,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A stone goblet burning with blue-white flame, a dragon\'s nest, a cold black lake and a hedge maze in the dark.',
         deco_desc='A night-stone title band with tongues of blue-white flame licking up from a stone ledge; stone-roundel buttons',
         lnf_desc='A school year of three dangerous tasks: blue fire in a stone goblet, a dark lake and a shifting hedge maze.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(STONEB, 2, 0.95), ('fire', 1, 0.9)]),
         task=focus_task('fire', 'fire', r=4), pop_r=4, panel_r=4,
         splash=dict(title='Bluefire', sub='three names drawn from the flame', style='dots', letter=3, weight='Font.DemiBold', size=64),
         icon_cols=[FLAMEB, FLAMEW, STONEB, PARCH])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
