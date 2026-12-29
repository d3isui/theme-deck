"""Soilfunk — a 1971 psychedelic funk record built around one endless, mournful guitar solo: dark loam and buried roots,
something pushing up out of the earth into a purple-black sky, fuzz and feedback, cosmic sermon on the back cover. Dark
'Underground' by default (soil black, root brown and ultraviolet), light 'Topsoil' (sun-baked earth and dry grass)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
LOAM, ROOTC, UV, FUZZ, CLAYS = (46, 32, 24), (150, 100, 60), (150, 70, 210), (240, 120, 40), (190, 150, 100)

UNDER = variant('Soilfunk', 'underground', 'Underground (dark)', True,
    win=(26, 18, 26), view=(15, 10, 15), surf=(38, 27, 38), text=(236, 224, 236), muted=(150, 130, 150),
    accent=UV, selbg=(80, 40, 110), link=(210, 170, 240), visited=(230, 170, 200), pos=(160, 200, 120), neu=FUZZ, neg=(240, 90, 80),
    line=(0, 0, 0), solid='#180f18', title_on=(240, 230, 240), title_off=(100, 84, 100), shadow=(0, 0, 0), band=(30, 21, 30), soil=LOAM, root=ROOTC)
TOP = variant('Soilfunk', 'topsoil', 'Topsoil (light)', False,
    win=(234, 222, 200), view=(244, 236, 220), surf=(220, 204, 176), text=(50, 34, 24), muted=(124, 104, 84),
    accent=(120, 50, 170), selbg=(90, 50, 40), link=(90, 60, 140), visited=(130, 60, 90), pos=(80, 110, 50), neu=(190, 110, 30), neg=(170, 50, 40),
    line=(218, 204, 178), solid='#e6d6b8', title_on=(50, 34, 24), title_off=(164, 146, 122), shadow=(60, 40, 20), band=(230, 216, 190), soil=CLAYS, root=(110, 70, 40))
V = (UNDER, TOP)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of soil along the foot of the band with pebbles in it and a thin root wandering through"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 5, 5, hexp(P['soil'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb - 2:.2f} Q{b + 6:.2f},{yb - 5:.2f} {b + 12:.2f},{yb - 2.4:.2f} T{b + 24:.2f},{yb - 2:.2f}', stroke=P['root'], sw=0.8, sop=0.9 * a))
        out += [circ(b + 5, yb - 1.4, 0.9, mix(P['soil'], WHITE, 0.25), a), circ(b + 18, yb - 3.6, 0.7, mix(P['soil'], WHITE, 0.3), a)]
        out.append(pth(f'M{b + 15:.2f},{yb - 5:.2f} Q{b + 14:.2f},{yb - 8:.2f} {b + 16:.2f},{yb - 10:.2f}', stroke=(110, 150, 70), sw=0.9, sop=0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """smooth river stones; the close stone glows ultraviolet"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = UV if kind == 'close' else ((96, 84, 76) if kind == 'minimize' else (130, 116, 100))
    if hov: col = mix(col, WHITE, 0.25)
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="8" ry="6.6" style="fill:{hx(col)};fill-opacity:{op:.2f}"/>'
            + f'<ellipse cx="{cx - 2.4:.2f}" cy="{cy - 2.4:.2f}" rx="3" ry="1.6" style="fill:{hx(WHITE)};fill-opacity:{op * 0.3:.2f}"/>' + glyph(kind, cx, cy, 1.8, (240, 230, 220), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [pth(f'M{x + w_ - 10:.2f},{y + 3:.2f} Q{x + w_ - 14:.2f},{y + 8:.2f} {x + w_ - 9:.2f},{y + 14:.2f}', stroke=P['root'], sw=1.2, sop=0.85)] if n == 'topright' else []

S = dict(name='Soilfunk', slug='soilfunk', default='underground', aliases='dark=underground light=topsoil', variants=V,
         widget=('org.kde.soilfunk.strata', 'Strata', '120,100,460,440'),
         font=('Sigmar', 400, 14, 'sigmar', 'Sigmar-Regular.ttf'),
         wm_font='Sigmar,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Dark loam and buried roots, something pushing up out of the earth into an ultraviolet sky, fuzz and feedback.',
         deco_desc='A violet-black title band with a strip of soil, pebbles and a wandering root along its foot; river-stone buttons',
         lnf_desc='A 1971 psychedelic funk record of one endless guitar solo: soil, roots and an ultraviolet sky.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('soil', 3, 0.95), (UV, 1, 0.8)]),
         task=focus_task(UV, FUZZ, r=6), pop_r=6, panel_r=6,
         splash=dict(title='soilfunk', sub='the solo goes on for ten minutes', style='blocks', letter=2, weight='Font.Normal', size=60),
         icon_cols=[LOAM, ROOTC, UV, FUZZ])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
