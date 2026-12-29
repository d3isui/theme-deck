"""Routine — a mid-70s European slow film about one woman's household days, shot in long, still, perfectly symmetrical
frames: a beige-and-teal kitchen, potatoes peeled at the table, coffee ground and made, a bed turned down, shoes polished,
and a blue sign blinking outside the window at night. Light 'Kitchen' by default (beige, teal tile, mustard), dark 'Evening'
(lamp-lit brown with the blue blink)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
TEALR, MUSTARD, BEIGE, BROWNR, BLINK = (70, 130, 126), (206, 164, 60), (226, 212, 186), (92, 62, 40), (60, 130, 220)

KITCH = variant('Routine', 'kitchen', 'Kitchen (light)', False,
    win=(232, 222, 202), view=(244, 238, 224), surf=(220, 206, 180), text=(46, 36, 26), muted=(120, 104, 84),
    accent=TEALR, selbg=(60, 100, 98), link=(50, 110, 120), visited=(120, 80, 60), pos=(80, 120, 70), neu=MUSTARD, neg=(170, 70, 50),
    line=(214, 200, 176), solid='#e2d4ba', title_on=(46, 36, 26), title_off=(168, 154, 132), shadow=(60, 40, 20), band=(226, 214, 192), dot=TEALR)
EVEN = variant('Routine', 'evening', 'Evening (dark)', True,
    win=(36, 28, 22), view=(24, 18, 14), surf=(50, 40, 32), text=(236, 222, 200), muted=(160, 140, 116),
    accent=(110, 170, 230), selbg=(50, 80, 120), link=(140, 190, 240), visited=(210, 170, 140), pos=(150, 190, 130), neu=(230, 190, 90), neg=(220, 110, 80),
    line=(0, 0, 0), solid='#241c16', title_on=(240, 226, 204), title_off=(120, 104, 86), shadow=(0, 0, 0), band=(42, 32, 26), dot=(110, 170, 230))
V = (KITCH, EVEN)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """an exact, even row: a fine rule, a small square every 24 px and a dot halfway between — nothing out of place"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 5
    out = [band_rect(n, bx0, by0, bw, yb, 0.8, hexp(P['dot'], 0.55 * a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out.append(rect(b + 4, yb - 1.6, 4, 4, hexp(P['dot'], a)))
        out.append(circ(b + 18, yb + 0.4, 1, P['dot'], a))
    return out

def btn(P, kind, st, bw, bh):
    """cream enamel stove knobs with a pointer line; close is mustard"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    face = MUSTARD if kind == 'close' else (240, 232, 214)
    if hov: face = mix(face, WHITE, 0.3)
    rot = {'minimize': -60, 'maximize': 0, 'restore': 0, 'close': 60}.get(kind, 0)
    return (circ(cx, cy, 8.6, (60, 50, 40), op * 0.25) + circ(cx, cy, 7.8, face, op, stroke=(120, 100, 80), sw=0.8, sop=op)
            + f'<g transform="rotate({rot} {cx:.2f} {cy:.2f})">' + rr(cx - 0.8, cy - 7.6, 1.6, 2.4, 0.8, BROWNR, op) + '</g>'
            + glyph(kind, cx, cy + 0.6, 2, BROWNR, op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 18, y + 8, 4, 4, hexp(P['dot'], 0.9))] if n == 'topright' else []

S = dict(name='Routine', slug='routine', default='kitchen', aliases='light=kitchen dark=evening', variants=V,
         widget=('org.kde.routine.kitchen', 'Kitchen', '120,100,460,440'),
         font=('Karla', 500, 13, 'karla', 'Karla[wght].ttf'),
         wm_font='Karla,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A 1970s kitchen shot straight on: beige and teal tile, potatoes at the table, coffee, and a blue sign blinking at night.',
         deco_desc='A beige title band with one exact, even row along its foot, a small square every 24 px; stove-knob buttons',
         lnf_desc='A mid-70s slow film of household days: long still frames, beige and teal, and a blue blink at night.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('dot', 2, 0.9)]),
         task=focus_task('dot', MUSTARD, r=2), pop_r=2, panel_r=2,
         splash=dict(title='routine', sub='everything in its place', style='bar', letter=10, weight='Font.Medium', size=56),
         icon_cols=[TEALR, MUSTARD, BEIGE, BROWNR])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
