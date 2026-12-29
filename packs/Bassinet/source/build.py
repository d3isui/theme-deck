"""Bassinet — a 1994 Brooklyn rap debut with a stark white sleeve and a title in heavy black: the gap between a cradle and a
crown, brownstone stoops, subway grates, a gold chain, a beeper going off, and a voice telling the whole story from the
crib to the corner. Light 'Nursery' by default (stark white and heavy black, a little gold), dark 'Brownstone' (brick and
streetlight at night)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BLACKB, WHITEB, GOLDB2, BRICK2, CREAMB = (16, 16, 16), (250, 250, 248), (214, 170, 60), (130, 70, 50), (238, 228, 210)

NURS = variant('Bassinet', 'nursery', 'Nursery (light)', False,
    win=(246, 246, 244), view=(252, 252, 252), surf=(234, 234, 230), text=(14, 14, 14), muted=(110, 110, 106),
    accent=(14, 14, 14), selbg=(40, 40, 40), link=(40, 60, 120), visited=(100, 60, 90), pos=(60, 120, 70), neu=(190, 140, 30), neg=(190, 40, 40),
    line=(226, 226, 222), solid='#f6f6f4', title_on=(14, 14, 14), title_off=(160, 160, 156), shadow=(20, 20, 20), band=(250, 250, 248), slat=(210, 206, 196))
BROWN = variant('Bassinet', 'brownstone', 'Brownstone (dark)', True,
    win=(34, 24, 20), view=(22, 15, 12), surf=(48, 34, 28), text=(240, 230, 216), muted=(170, 140, 120),
    accent=GOLDB2, selbg=(110, 70, 40), link=(230, 200, 150), visited=(210, 170, 170), pos=(170, 200, 140), neu=GOLDB2, neg=(240, 90, 70),
    line=(0, 0, 0), solid='#22180f', title_on=(246, 236, 222), title_off=(120, 96, 80), shadow=(0, 0, 0), band=(40, 28, 23), slat=(110, 80, 64))
V = (NURS, BROWN)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the rail and slats of a crib along the foot of the band, a slat every 6 px"""
    nn, x0, x1, bases = cells(n, bx0, bw, 6)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 9, 1.4, hexp(P['slat'], a)), band_rect(n, bx0, by0, bw, yb - 1.4, 1.4, hexp(P['slat'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases: out.append(rect(b + 2, yb - 8, 1.4, 7, hexp(P['slat'], a)))
    return out

def btn(P, kind, st, bw, bh):
    """heavy gold chain links; close is solid black (or gold on the dark side)"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    gold = mix(GOLDB2, WHITE, 0.3) if hov else GOLDB2
    if kind == 'close':
        col = BLACKB if not P['dark'] else GOLDB2
        return circ(cx, cy, 7.6, col, op) + glyph(kind, cx, cy, 2, WHITEB if not P['dark'] else BLACKB, op, 1.6)
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="7.6" ry="5.6" style="fill:none;stroke:{hx(gold)};stroke-width:2.6;stroke-opacity:{op:.2f}"/>'
            + f'<ellipse cx="{cx - 2:.2f}" cy="{cy - 2:.2f}" rx="3" ry="1.4" style="fill:{hx(WHITE)};fill-opacity:{op * 0.4:.2f}"/>' + glyph(kind, cx, cy, 1.6, P['text'], op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [f'<ellipse cx="{x + w_ - 11:.2f}" cy="{y + 10:.2f}" rx="3.6" ry="2.6" style="fill:none;stroke:{hx(GOLDB2)};stroke-width:1.4"/>'] if n == 'topright' else []

S = dict(name='Bassinet', slug='bassinet', default='nursery', aliases='light=nursery dark=brownstone', variants=V,
         widget=('org.kde.bassinet.mobile', 'Mobile', '120,100,460,440'),
         font=('Anybody', 800, 14, 'anybody', 'Anybody[wdth,wght].ttf'),
         wm_font='Anybody,11,-1,5,800,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A stark white sleeve and a heavy black title: the gap between a cradle and a crown, brownstone stoops and a gold chain.',
         deco_desc='A stark white title band with the rail and slats of a crib along its foot; gold chain-link buttons, the close solid black',
         lnf_desc='A 1994 Brooklyn rap debut: stark white, heavy black type, a crib, a gold chain and brownstone stoops.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('text', 2, 0.95), (GOLDB2, 1, 0.9)]),
         task=focus_task('text', GOLDB2, r=0, alpha=0.08), pop_r=0, panel_r=0,
         splash=dict(title='BASSINET', sub='from the crib to the corner', style='bar', letter=4, weight='Font.ExtraBold', size=66),
         icon_cols=[BLACKB, WHITEB, GOLDB2, BRICK2])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
