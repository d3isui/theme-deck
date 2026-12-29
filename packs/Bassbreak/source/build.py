"""Bassbreak — a 1979 double album from a London punk band gone wide: a grainy black-and-white concert photo of a bass
guitar mid-swing about to hit the stage, and big blocky lettering in hot pink and green borrowed from a 50s rock-and-roll
sleeve; reggae, rockabilly, ska and jazz all crammed in, and a river rising. Dark 'Stage' by default (black, pink and
green), light 'Pressing' (newsprint grey with pink and green)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
HOTPINK, PUNKG, GRAIN, AMPK, CHROMEB = (240, 80, 150), (60, 200, 90), (120, 120, 118), (22, 22, 22), (200, 200, 200)

STAGE = variant('Bassbreak', 'stage', 'Stage (dark)', True,
    win=(20, 20, 20), view=(10, 10, 10), surf=(32, 32, 32), text=(236, 236, 232), muted=(140, 140, 136),
    accent=HOTPINK, selbg=(110, 40, 80), link=(130, 230, 150), visited=(240, 150, 200), pos=PUNKG, neu=(240, 200, 80), neg=(250, 80, 80),
    line=(0, 0, 0), solid='#141414', title_on=(240, 240, 236), title_off=(96, 96, 94), shadow=(0, 0, 0), band=(16, 16, 16))
PRESS = variant('Bassbreak', 'pressing', 'Pressing (light)', False,
    win=(222, 222, 218), view=(236, 236, 232), surf=(206, 206, 202), text=(18, 18, 18), muted=(100, 100, 96),
    accent=(200, 40, 110), selbg=(40, 40, 40), link=(30, 130, 60), visited=(140, 50, 110), pos=(30, 140, 60), neu=(180, 130, 30), neg=(200, 40, 40),
    line=(204, 204, 200), solid='#dcdcd8', title_on=(18, 18, 18), title_off=(144, 144, 140), shadow=(10, 10, 10), band=(214, 214, 210))
V = (STAGE, PRESS)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a jagged crack running along the foot of the band, pink on one side and green on the other"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.35
    yb = by0 + TT - 4
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} L{b + 3:.2f},{yb - 3:.2f} L{b + 6:.2f},{yb + 1:.2f} L{b + 9:.2f},{yb - 2:.2f} L{b + 12:.2f},{yb:.2f}', stroke=HOTPINK, sw=1.4, sop=0.95 * a))
        out.append(pth(f'M{b:.2f},{yb + 2.4:.2f} L{b + 3:.2f},{yb - 0.6:.2f} L{b + 6:.2f},{yb + 3.4:.2f} L{b + 9:.2f},{yb + 0.4:.2f} L{b + 12:.2f},{yb + 2.4:.2f}', stroke=PUNKG, sw=1.4, sop=0.95 * a))
    return out

def btn(P, kind, st, bw, bh):
    """chunky amp knobs with a pointer: pink, green and — for close — white"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'minimize': PUNKG, 'close': (240, 240, 236)}.get(kind, HOTPINK)
    if hov: col = mix(col, WHITE, 0.3)
    return (circ(cx, cy, 8.4, AMPK, op) + circ(cx, cy, 6.6, col, op) + rect(cx - 0.7, cy - 6.6, 1.4, 3.6, hexp(AMPK, op))
            + glyph(kind, cx, cy + 0.8, 1.8, AMPK, op, 1.5))

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 20, y + 6, 8, 3, hexp(HOTPINK, 0.9)), rect(x + w_ - 12, y + 9, 6, 3, hexp(PUNKG, 0.9))] if n == 'topright' else []

S = dict(name='Bassbreak', slug='bassbreak', default='stage', aliases='dark=stage light=pressing', variants=V,
         widget=('org.kde.bassbreak.ampstack', 'Ampstack', '120,100,460,440'),
         font=('Bowlby One SC', 400, 13, 'bowlbyonesc', 'BowlbyOneSC-Regular.ttf'),
         wm_font='Bowlby One SC,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A grainy black-and-white concert shot of a bass mid-swing and big blocky lettering in hot pink and green.',
         deco_desc='A black title band with a jagged crack along its foot, pink over green; chunky amp-knob buttons',
         lnf_desc='A 1979 punk double album gone wide: grainy black and white, a bass mid-swing, hot pink and green.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(HOTPINK, 2, 0.95), (PUNKG, 2, 0.95)]),
         task=focus_task(HOTPINK, PUNKG, r=0), pop_r=0, panel_r=0,
         splash=dict(title='BASSBREAK', sub='one more song and then the stage', style='blocks', letter=2, weight='Font.Normal', size=58),
         icon_cols=[HOTPINK, PUNKG, GRAIN, AMPK])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
