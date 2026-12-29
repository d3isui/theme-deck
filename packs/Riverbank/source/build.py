"""Riverbank — a 1908 children's book of friends who live along an English river: drifting in a little rowing boat,
a picnic hamper stuffed with good things, willows trailing in the current, a cosy burrow, a boastful neighbour's shiny new
motor car and a dark snowbound wood to get lost in. Light 'Springtide' by default (willow green, river blue and cream),
dark 'Wildwood' (the snowy wood at night)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
WILLOW, RIVERB, HAMPER, FLOATR, CREAMR = (130, 160, 90), (90, 140, 170), (190, 150, 90), (220, 60, 50), (246, 240, 222)

SPRING = variant('Riverbank', 'springtide', 'Springtide (light)', False,
    win=(240, 242, 228), view=(248, 249, 240), surf=(226, 230, 212), text=(32, 40, 30), muted=(106, 116, 96),
    accent=(60, 110, 140), selbg=(50, 80, 70), link=(50, 100, 140), visited=(110, 70, 90), pos=(80, 130, 60), neu=(190, 140, 40), neg=(180, 60, 40),
    line=(222, 226, 208), solid='#e8ecda', title_on=(32, 40, 30), title_off=(152, 160, 142), shadow=(30, 40, 20), band=(234, 240, 222), water=RIVERB, leaf=WILLOW)
WILD = variant('Riverbank', 'wildwood', 'Wildwood (dark)', True,
    win=(22, 26, 30), view=(13, 16, 19), surf=(32, 38, 43), text=(230, 234, 230), muted=(130, 140, 140),
    accent=(150, 200, 220), selbg=(50, 70, 80), link=(170, 210, 220), visited=(200, 170, 190), pos=(150, 200, 140), neu=(220, 190, 110), neg=(230, 110, 90),
    line=(0, 0, 0), solid='#14181c', title_on=(236, 240, 236), title_off=(86, 96, 100), shadow=(0, 0, 0), band=(26, 31, 36), water=(80, 110, 130), leaf=(110, 140, 100))
V = (SPRING, WILD)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a gently rippling river along the foot of the band with little willow leaves floating on it"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 4
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 4:.2f},{yb - 1.6:.2f} {b + 8:.2f},{yb:.2f} T{b + 16:.2f},{yb:.2f} T{b + 24:.2f},{yb:.2f}', stroke=P['water'], sw=1, sop=0.85 * a))
        for dx, dy, rot in ((6, -2.6, -20), (17, -2, 25)):
            out.append(f'<ellipse cx="{b + dx:.2f}" cy="{yb + dy:.2f}" rx="2.8" ry="1" transform="rotate({rot} {b + dx:.2f} {yb + dy:.2f})" style="fill:{hx(P["leaf"])};fill-opacity:{0.9 * a:.2f}"/>')
    return out

def btn(P, kind, st, bw, bh):
    """round lily pads with a notch cut in; the close pad carries a red fishing float"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    pad = mix(WILLOW, WHITE, 0.25) if hov else WILLOW
    out = (circ(cx, cy, 7.6, pad, op, stroke=mix(pad, (0, 0, 0), 0.3), sw=0.6, sop=op)
           + pth(f'M{cx:.2f},{cy:.2f} L{cx + 8.4:.2f},{cy - 3.2:.2f} L{cx + 8.4:.2f},{cy + 0.4:.2f} Z', fill=P['band'], op=op))
    if kind == 'close': out += circ(cx, cy, 3.4, FLOATR, op) + rect(cx - 3.4, cy - 0.5, 6.8, 1, hexp(WHITE, op))
    return out + glyph(kind, cx, cy, 1.6 if kind == 'close' else 2, (30, 44, 24) if kind != 'close' else WHITE, op, 1.2)

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 10, 2.6, FLOATR, 0.9), rect(x + w_ - 12.6, y + 9.5, 5.2, 1, hexp(WHITE, 0.9))] if n == 'topright' else []

S = dict(name='Riverbank', slug='riverbank', default='springtide', aliases='light=springtide dark=wildwood', variants=V,
         widget=('org.kde.riverbank.floats', 'Floats', '120,100,460,440'),
         font=('Alice', 400, 15, 'alice', 'Alice-Regular.ttf'),
         wm_font='Alice,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Drifting in a little rowing boat on an English river: willows, a picnic hamper and a dark snowy wood.',
         deco_desc='A willow-pale title band with a gently rippling river along its foot and willow leaves floating on it; lily-pad buttons',
         lnf_desc='A 1908 children\'s book of the riverbank: willows, a rowing boat, a picnic hamper and a snowy wild wood.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=8, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('leaf', 2, 0.9), ('water', 1, 0.8)]),
         task=focus_task('water', FLOATR, r=8), pop_r=8, panel_r=8,
         splash=dict(title='Riverbank', sub='a whole afternoon in a little boat', style='dots', letter=2, weight='Font.Normal', size=66),
         icon_cols=[WILLOW, RIVERB, HAMPER, FLOATR])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
