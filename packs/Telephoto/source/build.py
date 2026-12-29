"""Telephoto — a mid-50s suspense picture shot entirely from one apartment: a photographer laid up in a cast through a city
heatwave, watching the courtyard windows across the way through a long lens — a dancer, a composer at his piano, a couple
on the fire escape, a salesman's blinds that never quite close — with a cool, elegant visitor in a gown at dusk. Light
'Heatwave' by default (warm brick and summer haze), dark 'Courtyard' (night, lit windows across the way)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BRICK, HAZE, LITW, SAGEW, GOWN = (166, 90, 64), (236, 214, 180), (255, 214, 130), (120, 140, 110), (50, 70, 110)

HEAT = variant('Telephoto', 'heatwave', 'Heatwave (light)', False,
    win=(244, 234, 216), view=(250, 245, 234), surf=(232, 218, 194), text=(50, 32, 24), muted=(136, 108, 88),
    accent=BRICK, selbg=(120, 64, 46), link=(50, 80, 130), visited=(120, 70, 90), pos=(80, 120, 70), neu=(200, 140, 40), neg=(180, 50, 40),
    line=(228, 214, 190), solid='#f0e2c8', title_on=(50, 32, 24), title_off=(176, 156, 136), shadow=(80, 40, 20), band=(238, 222, 196), wall=BRICK, pane=(230, 236, 236))
CYARD = variant('Telephoto', 'courtyard', 'Courtyard (dark)', True,
    win=(26, 24, 28), view=(16, 15, 18), surf=(38, 36, 40), text=(240, 232, 220), muted=(150, 140, 136),
    accent=LITW, selbg=(70, 60, 80), link=(200, 210, 240), visited=(210, 170, 190), pos=(160, 200, 150), neu=LITW, neg=(230, 100, 90),
    line=(0, 0, 0), solid='#18161a', title_on=(244, 236, 224), title_off=(100, 94, 96), shadow=(0, 0, 0), band=(30, 28, 32), wall=(70, 44, 38), pane=LITW)
V = (HEAT, CYARD)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of brick facade along the foot of the band with a row of small windows, one in every 12 px"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 7, 7, hexp(P['wall'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out.append(rect(b + 3, yb - 5.6, 6, 4, hexp(P['pane'], 0.95 * a)))
        out.append(rect(b + 3, yb - 5.6, 6, 1.4, hexp((60, 50, 44), 0.5 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """round telephoto viewfinders with a fine crosshair; close has a red focus ring"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    ring = (200, 50, 46) if kind == 'close' else ((60, 58, 62) if not hov else BRICK)
    return (circ(cx, cy, 8.4, ring, op) + circ(cx, cy, 6.6, HAZE if not P['dark'] else (60, 64, 80), op)
            + rect(cx - 6.6, cy - 0.25, 13.2, 0.5, hexp((40, 36, 34), op * 0.4)) + rect(cx - 0.25, cy - 6.6, 0.5, 13.2, hexp((40, 36, 34), op * 0.4))
            + glyph(kind, cx, cy, 2, (40, 30, 26) if not P['dark'] else (240, 232, 220), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 16, y + 12
    return [circ(cx, cy, 5.4, None, 0.8, stroke=P['muted'], sw=1, sop=0.8), rect(cx - 7, cy - 0.3, 14, 0.6, hexp(P['muted'], 0.7)), rect(cx - 0.3, cy - 7, 0.6, 14, hexp(P['muted'], 0.7))]

S = dict(name='Telephoto', slug='telephoto', default='heatwave', aliases='light=heatwave dark=courtyard', variants=V,
         widget=('org.kde.telephoto.facade', 'Facade', '120,100,460,440'),
         font=('Rufina', 700, 15, 'rufina', 'Rufina-Bold.ttf'),
         wm_font='Rufina,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A city heatwave seen from one apartment: courtyard windows across the way, watched through a long lens.',
         deco_desc='A warm title band over a strip of brick facade with a small window every 12 px; viewfinder-crosshair buttons',
         lnf_desc='A mid-50s suspense picture: a courtyard of open windows in a heatwave, watched through a long lens.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=3, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('wall', 3, 0.95), (GOWN, 1, 0.7)]),
         task=focus_task('wall', GOWN, r=3), pop_r=3, panel_r=3,
         splash=dict(title='Telephoto', sub='every window tells a story', style='dots', letter=3, weight='Font.Bold', size=66),
         icon_cols=[BRICK, HAZE, LITW, GOWN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
