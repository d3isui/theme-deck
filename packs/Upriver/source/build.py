"""Upriver — a late-70s war epic that turns into a fever dream: a patrol boat pushing up a jungle river into the dark,
palm lines black against an orange-red sky, helicopters in silhouette, coloured smoke drifting and a temple deep in the
trees. Dark 'Dusk' by default (burnt orange and black), light 'Delta' (hazy khaki-green river daylight)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
EMBER, SUNU, JUNGLE, MUDU, SMOKE = (220, 90, 30), (250, 170, 60), (30, 40, 26), (120, 100, 66), (190, 120, 160)

DUSKU = variant('Upriver', 'dusk', 'Dusk (dark)', True,
    win=(30, 18, 12), view=(18, 10, 6), surf=(44, 28, 18), text=(250, 222, 190), muted=(180, 130, 96),
    accent=SUNU, selbg=(140, 60, 20), link=(250, 190, 120), visited=(220, 160, 190), pos=(150, 190, 110), neu=(250, 200, 90), neg=(250, 90, 60),
    line=(0, 0, 0), solid='#1e120c', title_on=(255, 230, 196), title_off=(130, 86, 60), shadow=(0, 0, 0), band=(150, 56, 20), sil=(16, 10, 6))
DELTA = variant('Upriver', 'delta', 'Delta (light)', False,
    win=(222, 216, 188), view=(236, 232, 210), surf=(206, 198, 166), text=(36, 38, 24), muted=(110, 106, 80),
    accent=(170, 90, 30), selbg=(80, 84, 50), link=(70, 90, 50), visited=(120, 70, 80), pos=(70, 110, 50), neu=(170, 120, 30), neg=(170, 60, 30),
    line=(200, 192, 160), solid='#dad4b8', title_on=(36, 38, 24), title_off=(150, 146, 118), shadow=(40, 36, 20), band=(214, 206, 170), sil=(70, 80, 50))
V = (DUSKU, DELTA)

PALM = 'M{x},{y} Q{x1},{y1} {x2},{y2}'
def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a black jungle line along the foot of the band: scrub, with a palm leaning out of it every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.4
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 3, 3, hexp(P['sil'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb - 3:.2f} Q{b + 3:.2f},{yb - 6:.2f} {b + 6:.2f},{yb - 3:.2f} Q{b + 9:.2f},{yb - 7:.2f} {b + 13:.2f},{yb - 3:.2f} Q{b + 18:.2f},{yb - 5:.2f} {b + 24:.2f},{yb - 3:.2f} Z', fill=P['sil'], op=a))
        tx, ty = b + 16, yb - 14
        out.append(pth(f'M{b + 13:.2f},{yb - 3:.2f} Q{b + 14:.2f},{yb - 9:.2f} {tx:.2f},{ty:.2f}', stroke=P['sil'], sw=1.2, sop=a))
        for dx, dy in ((-5, 2), (-4, -2), (4, -2), (5, 2)):
            out.append(pth(f'M{tx:.2f},{ty:.2f} Q{tx + dx * 0.6:.2f},{ty + dy - 2:.2f} {tx + dx:.2f},{ty + dy:.2f}', stroke=P['sil'], sw=1, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """low round suns with a helicopter-blade bar across; the close sun burns red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    sun = (240, 60, 30) if kind == 'close' else SUNU
    if hov: sun = mix(sun, WHITE, 0.3)
    return (circ(cx, cy, 9, sun, op * 0.25) + circ(cx, cy, 7.4, sun, op) + rect(cx - 9, cy + 3.6, 18, 1, hexp(P['sil'], op * 0.8))
            + glyph(kind, cx, cy - 0.6, 2, (40, 14, 6), op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 16, y + 12, 6, SMOKE, 0.25), circ(x + w_ - 20, y + 9, 4, SMOKE, 0.2)] if n == 'topright' else []

S = dict(name='Upriver', slug='upriver', default='dusk', aliases='dark=dusk light=delta', variants=V,
         widget=('org.kde.upriver.river', 'River', '120,100,460,440'),
         font=('League Gothic', 400, 16, 'leaguegothic', 'LeagueGothic-Regular.ttf'),
         wm_font='League Gothic,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A patrol boat pushing up a jungle river into the dark, black palms against an orange-red sky and drifting smoke.',
         deco_desc='A burnt-orange title band with a black jungle line along its foot and a palm leaning out every 24 px; low-sun buttons',
         lnf_desc='A late-70s war epic turned fever dream: a jungle river, black palms, an orange sky and coloured smoke.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(EMBER, 2, 0.95), ('sil', 1, 0.9)]),
         task=focus_task(EMBER, SUNU, r=2), pop_r=2, panel_r=2,
         splash=dict(title='UPRIVER', sub='further in, past the last outpost', style='bar', letter=10, weight='Font.Normal', size=78),
         icon_cols=[EMBER, SUNU, JUNGLE, SMOKE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
