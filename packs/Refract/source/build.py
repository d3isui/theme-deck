"""Refract — a 1973 concept album about time, money and madness, taken from its sound rather than its sleeve: a heartbeat
at the start and end, clocks all chiming at once, cash registers ringing in seven-four, a total eclipse, and a cool
spectrum of colour against black. Dark 'Eclipse' by default (black and spectrum), light 'Lens' (pale glass grey with the
spectrum)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SPEC = [(230, 50, 50), (250, 150, 40), (250, 230, 60), (60, 190, 80), (60, 140, 230), (140, 80, 200)]
BEAM = (240, 240, 240)

ECL = variant('Refract', 'eclipse', 'Eclipse (dark)', True,
    win=(14, 14, 16), view=(6, 6, 8), surf=(24, 24, 28), text=(232, 232, 236), muted=(130, 130, 140),
    accent=(60, 140, 230), selbg=(50, 60, 100), link=(150, 190, 250), visited=(190, 150, 230), pos=(90, 200, 110), neu=(250, 210, 70), neg=(240, 80, 70),
    line=(0, 0, 0), solid='#0a0a0c', title_on=(240, 240, 244), title_off=(90, 90, 98), shadow=(0, 0, 0), band=(10, 10, 12), glass=(200, 200, 210))
LENS = variant('Refract', 'lens', 'Lens (light)', False,
    win=(234, 236, 240), view=(246, 247, 250), surf=(220, 224, 230), text=(20, 22, 30), muted=(100, 104, 116),
    accent=(50, 110, 200), selbg=(50, 60, 90), link=(40, 90, 180), visited=(110, 60, 160), pos=(40, 140, 70), neu=(200, 150, 20), neg=(200, 50, 50),
    line=(214, 218, 224), solid='#e4e6ec', title_on=(20, 22, 30), title_off=(150, 154, 166), shadow=(20, 20, 40), band=(228, 230, 236), glass=(60, 62, 70))
V = (ECL, LENS)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a thin spectrum along the foot of the band: six hairlines, red to violet, stacked"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.3
    yb = by0 + TT - 8
    if nn not in ('topleft', 'top', 'topright'): return []
    return [band_rect(n, bx0, by0, bw, yb + k * 1.1, 1.1, hexp(c, 0.9 * a)) for k, c in enumerate(SPEC)]

def btn(P, kind, st, bw, bh):
    """small eclipses: a dark disc ringed by a thin glowing corona; close has a red corona"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = P['glass'] if not hov else mix(P['glass'], WHITE, 0.4)
    ring = SPEC[0] if kind == 'close' else col
    return (circ(cx, cy, 8, None, op, stroke=ring, sw=1.6, sop=0.45 * op) + circ(cx, cy, 6.4, None, op, stroke=ring, sw=1.2, sop=op)
            + circ(cx, cy, 5.6, P['win'], op) + glyph(kind, cx, cy, 1.6, ring, op, 1.1))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [circ(x + w_ - 10, y + 10, 3.6, None, 0.9, stroke=P['glass'], sw=0.9, sop=0.9)]

S = dict(name='Refract', slug='refract', default='eclipse', aliases='dark=eclipse light=lens', variants=V,
         widget=('org.kde.refract.prism', 'Prism', '120,100,460,440'),
         font=('Lexend', 400, 13, 'lexend', 'Lexend[wght].ttf'),
         wm_font='Lexend,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Black, a total eclipse with a pulsing corona, a cool six-colour spectrum, chiming clocks and a heartbeat at either end.',
         deco_desc='A black title band with a thin six-colour spectrum along its foot; little eclipse buttons, the close one ringed red',
         lnf_desc='A 1973 concept album about time and madness: black, a total eclipse, a heartbeat and a cool spectrum.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(c, 0.6, 0.9) for c in SPEC]),
         task=focus_task('glass', SPEC[4], r=0, alpha=0.1), pop_r=0, panel_r=0,
         splash=dict(title='refract', sub='', style='bar', letter=12, weight='Font.Light', size=56),
         icon_cols=[SPEC[0], SPEC[2], SPEC[4], BEAM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
