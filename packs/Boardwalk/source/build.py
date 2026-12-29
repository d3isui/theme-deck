"""Boardwalk — a 1983 new-wave pop debut shot on a seaside boardwalk in Brooklyn: a thrift-store red dress over a petticoat,
bangles and a big swirl of skirt, bright pink lettering, a ferris wheel and painted rides behind, salt air and pure fun.
Light 'Seaside' by default (sky blue, candy pink and boardwalk tan), dark 'Nightrides' (the rides lit up after dark)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CANDY, DRESS, BOARDS, SKYBW, MINT, LEMON = (244, 110, 170), (220, 40, 50), (196, 160, 110), (140, 200, 236), (90, 210, 180), (250, 220, 70)
PENNANTS = (CANDY, MINT, LEMON, (90, 150, 240))

SEA = variant('Boardwalk', 'seaside', 'Seaside (light)', False,
    win=(250, 244, 240), view=(255, 251, 248), surf=(240, 230, 224), text=(50, 26, 40), muted=(130, 100, 116),
    accent=(220, 60, 130), selbg=(160, 50, 100), link=(40, 120, 190), visited=(140, 60, 130), pos=(40, 150, 110), neu=(210, 150, 20), neg=DRESS,
    line=(236, 224, 218), solid='#f8eee8', title_on=(50, 26, 40), title_off=(176, 156, 162), shadow=(80, 30, 50), band=(250, 236, 240), cord=BOARDS)
NIGHTB = variant('Boardwalk', 'nightrides', 'Nightrides (dark)', True,
    win=(30, 20, 40), view=(18, 12, 26), surf=(44, 30, 58), text=(250, 236, 246), muted=(170, 140, 180),
    accent=CANDY, selbg=(120, 40, 100), link=(140, 220, 240), visited=(240, 170, 220), pos=MINT, neu=LEMON, neg=(250, 80, 90),
    line=(0, 0, 0), solid='#1c1228', title_on=(255, 240, 250), title_off=(120, 96, 130), shadow=(0, 0, 0), band=(36, 24, 48), cord=(150, 130, 160))
V = (SEA, NIGHTB)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a string of little pennant flags in candy colours along the foot of the band, four to every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 9
    out = [band_rect(n, bx0, by0, bw, yb, 0.7, hexp(P['cord'], 0.9 * a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        for k, col in enumerate(PENNANTS):
            x = b + 1 + k * 6
            out.append(pth(f'M{x:.2f},{yb + 0.4:.2f} L{x + 5:.2f},{yb + 0.4:.2f} L{x + 2.5:.2f},{yb + 6:.2f} Z', fill=col, op=0.95 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round carnival bulbs in candy colours; close is the red one"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = DRESS if kind == 'close' else (MINT if kind == 'minimize' else LEMON)
    if hov: col = mix(col, WHITE, 0.35)
    return (circ(cx, cy, 9.4, col, op * 0.25) + circ(cx, cy, 7, col, op) + circ(cx - 2.2, cy - 2.6, 2.2, WHITE, op * 0.6)
            + glyph(kind, cx, cy, 2, (60, 20, 40) if kind != 'close' else WHITE, op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    return [pth(f'M{x + w_ - 20 + k * 6:.2f},{y + 5:.2f} L{x + w_ - 15 + k * 6:.2f},{y + 5:.2f} L{x + w_ - 17.5 + k * 6:.2f},{y + 10:.2f} Z', fill=PENNANTS[k], op=0.9) for k in range(2)] if n == 'topright' else []

S = dict(name='Boardwalk', slug='boardwalk', default='seaside', aliases='light=seaside dark=nightrides', variants=V,
         widget=('org.kde.boardwalk.wheel', 'Wheel', '120,100,460,440'),
         font=('Lobster', 400, 16, 'lobster', 'Lobster-Regular.ttf'),
         wm_font='Lobster,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A seaside boardwalk: a thrift-store red dress, bright pink lettering, a ferris wheel and painted rides, pure fun.',
         deco_desc='A candy-pale title band with a string of little pennant flags along its foot; carnival-bulb buttons',
         lnf_desc='A 1983 new-wave pop debut on a seaside boardwalk: candy pink, a red dress and a ferris wheel.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=24, spacing=3, rtop=12, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(CANDY, 2, 0.95), (MINT, 1, 0.9)]),
         task=focus_task(CANDY, DRESS, r=12), pop_r=12, panel_r=12,
         splash=dict(title='Boardwalk', sub='one more ride before the sun goes down', style='dots', letter=1, weight='Font.Normal', size=76),
         icon_cols=[CANDY, DRESS, BOARDS, SKYBW])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
