"""Pulsar — a 1979 post-punk debut in a plain black sleeve: a small stack of thin white lines on black, each one a radio
pulse from a dying star, no name and no title on the front; cold Manchester streets, sodium light, a bass line running
like a heartbeat. Dark 'Void' by default (white lines on black), light 'Inverse' (black lines on white, like a print on a
shirt)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INKP, PAPERW, SODIUM, GREYP = (8, 8, 8), (240, 240, 236), (240, 160, 60), (120, 120, 118)
RIDGE = ((0, 0), (6, 0), (8, -0.6), (9.4, -3.2), (10.4, -7), (11.4, -4.4), (12.4, -8), (13.6, -2.4), (15, -0.8), (17, 0), (24, 0))

VOID = variant('Pulsar', 'void', 'Void (dark)', True,
    win=(12, 12, 12), view=(4, 4, 4), surf=(22, 22, 22), text=(236, 236, 232), muted=(130, 130, 126),
    accent=(236, 236, 232), selbg=(70, 70, 70), link=(210, 210, 206), visited=(170, 170, 166), pos=(170, 200, 170), neu=SODIUM, neg=(230, 90, 80),
    line=(0, 0, 0), solid='#080808', title_on=(240, 240, 236), title_off=(90, 90, 88), shadow=(0, 0, 0), band=(8, 8, 8), wave=PAPERW,
    ansi=[((24, 24, 24), (90, 90, 90)), ((210, 90, 80), (240, 140, 130)), ((160, 200, 160), (200, 230, 200)), ((240, 160, 60), (250, 200, 130)),
          ((150, 170, 200), (200, 214, 236)), ((180, 160, 190), (214, 200, 224)), ((150, 196, 196), (196, 226, 226)), ((200, 200, 196), (250, 250, 246))])
INV = variant('Pulsar', 'inverse', 'Inverse (light)', False,
    win=(238, 238, 234), view=(250, 250, 248), surf=(224, 224, 220), text=(10, 10, 10), muted=(100, 100, 98),
    accent=(10, 10, 10), selbg=(40, 40, 40), link=(40, 40, 60), visited=(80, 70, 80), pos=(60, 100, 60), neu=(170, 110, 30), neg=(170, 50, 40),
    line=(216, 216, 212), solid='#ececea', title_on=(10, 10, 10), title_off=(150, 150, 146), shadow=(10, 10, 10), band=(244, 244, 240), wave=INKP)
V = (VOID, INV)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a single thin pulse line along the foot of the band, flat then spiking, the same profile every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.3
    yb = by0 + TT - 3
    out = []
    for b in bases:
        d = 'M' + ' L'.join(f'{b + x:.2f},{yb + y:.2f}' for x, y in RIDGE)
        out.append(pth(d + f' L{b + 24:.2f},{yb + 2:.2f} L{b:.2f},{yb + 2:.2f} Z', fill=P['band'], op=1))
        out.append(pth(d, stroke=P['wave'], sw=0.8, sop=0.95 * a))
    return out

def btn(P, kind, st, bw, bh):
    """hollow rings drawn in the same thin line; close is filled"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = P['wave'] if not hov else SODIUM
    if kind == 'close':
        return circ(cx, cy, 7, col, op) + glyph(kind, cx, cy, 2, P['band'], op, 1.3)
    return circ(cx, cy, 7, None, op, stroke=col, sw=1, sop=op) + glyph(kind, cx, cy, 2, col, op, 1)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    b, yb = x + w_ - 18, y + 12
    return [pth('M' + ' L'.join(f'{b + xx * 0.6:.2f},{yb + yy * 0.6:.2f}' for xx, yy in RIDGE[:-1]), stroke=P['wave'], sw=0.8, sop=0.9)]

S = dict(name='Pulsar', slug='pulsar', default='void', aliases='dark=void light=inverse', variants=V,
         widget=('org.kde.pulsar.ridgeline', 'Ridgeline', '120,100,460,440'),
         font=('IBM Plex Sans Condensed', 400, 13, 'plexcondensed', 'IBMPlexSansCondensed-Regular.ttf'),
         wm_font='IBM Plex Sans Condensed,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A plain black sleeve with a small stack of thin white pulse lines and nothing else; cold streets and sodium light.',
         deco_desc='A black title band with one thin pulse line along its foot, flat then spiking every 24 px; thin ring buttons',
         lnf_desc='A 1979 post-punk debut in a plain black sleeve: thin white pulse lines on black and nothing else.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('wave', 1, 0.9)]),
         task=focus_task('wave', 'wave', r=0, alpha=0.1, mh=2), pop_r=0, panel_r=0,
         splash=dict(title='pulsar', sub='', style='bar', letter=16, weight='Font.Normal', size=54),
         icon_cols=[INKP, PAPERW, GREYP, SODIUM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
