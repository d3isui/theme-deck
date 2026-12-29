"""Mercy — a late-90s prison drama set in a 1930s Southern summer, told gently: a long corridor of faded green linoleum,
warm lamps, heat through the bars, a tiny clever mouse rolling a wooden spool, and small lights rising like fireflies when
something is healed. Light 'Linoleum' by default (mint green, cream and warm wood), dark 'Nightwatch' (lamp-lit green dark)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
LINO, WOODM, GLOWM, CREAMM, BARS = (132, 176, 140), (150, 104, 60), (255, 230, 140), (240, 232, 206), (70, 74, 70)

LIN = variant('Mercy', 'linoleum', 'Linoleum (light)', False,
    win=(230, 234, 220), view=(244, 245, 236), surf=(214, 222, 204), text=(34, 44, 34), muted=(104, 118, 102),
    accent=(70, 130, 84), selbg=(60, 100, 70), link=(60, 110, 110), visited=(120, 80, 60), pos=(70, 130, 80), neu=(180, 140, 40), neg=(170, 70, 50),
    line=(206, 214, 196), solid='#dfe6d6', title_on=(34, 44, 34), title_off=(150, 162, 146), shadow=(30, 50, 30), band=(222, 230, 212), floor=LINO)
NW = variant('Mercy', 'nightwatch', 'Nightwatch (dark)', True,
    win=(24, 32, 26), view=(14, 20, 16), surf=(34, 46, 36), text=(230, 232, 210), muted=(140, 156, 136),
    accent=GLOWM, selbg=(70, 80, 50), link=(200, 220, 170), visited=(220, 190, 150), pos=(150, 210, 150), neu=(240, 210, 110), neg=(230, 120, 90),
    line=(0, 0, 0), solid='#162018', title_on=(240, 236, 210), title_off=(96, 112, 98), shadow=(0, 0, 0), band=(30, 40, 32), floor=(60, 90, 66))
V = (LIN, NW)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of green linoleum along the foot of the band with small warm lights drifting up from it every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 4, 4, hexp(P['floor'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        for dx, dy, r in ((6, 8, 1.2), (14, 12, 0.9), (19, 7, 0.7)):
            out.append(circ(b + dx, yb - dy, r * 2.2, GLOWM, 0.18 * a)); out.append(circ(b + dx, yb - dy, r, GLOWM, 0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """little wooden thread spools seen end-on; close has a red thread wound on it"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    thread = (180, 60, 50) if kind == 'close' else ((210, 190, 140) if kind == 'minimize' else LINO)
    if hov: thread = mix(thread, WHITE, 0.3)
    return (circ(cx, cy, 8.4, WOODM, op) + circ(cx, cy, 6.6, thread, op) + circ(cx, cy, 6.6, None, op, stroke=mix(thread, (0, 0, 0), 0.25), sw=0.6, sop=op)
            + circ(cx, cy, 2.6, mix(WOODM, (0, 0, 0), 0.2), op) + glyph(kind, cx, cy, 1.4, CREAMM, op, 1.1))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 14, y + 10, 3.4, GLOWM, 0.25), circ(x + w_ - 14, y + 10, 1.4, GLOWM, 0.95)] if n == 'topright' else []

S = dict(name='Mercy', slug='mercy', default='linoleum', aliases='light=linoleum dark=nightwatch', variants=V,
         widget=('org.kde.mercy.corridor', 'Corridor', '120,100,460,440'),
         font=('Rosarivo', 400, 15, 'rosarivo', 'Rosarivo-Regular.ttf'),
         wm_font='Rosarivo,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A long corridor of faded green linoleum in a 1930s Southern summer, warm lamps, a wooden spool and small rising lights.',
         deco_desc='A pale-green title band over a strip of linoleum with small warm lights drifting up from it; thread-spool buttons',
         lnf_desc='A gentle 1930s Southern drama: green linoleum, warm lamps, a little mouse with a spool and lights like fireflies.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('floor', 3, 0.95), (WOODM, 1, 0.8)]),
         task=focus_task('floor', WOODM, r=4), pop_r=4, panel_r=4,
         splash=dict(title='Mercy', sub='small lights in a long hallway', style='dots', letter=4, weight='Font.Normal', size=68),
         icon_cols=[LINO, WOODM, GLOWM, CREAMM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
