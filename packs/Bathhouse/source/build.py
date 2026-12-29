"""Bathhouse — an early-2000s hand-drawn fantasy: a girl lost in a spirit town of red lanterns and painted gates, a towering
bathhouse glowing at night across a red bridge, steam, wooden bath tokens, a boiler room, and a little train gliding over a
flooded sea with its rails just under the water. Dark 'Lantern' by default (deep teal night and lantern red), light
'Seaside' (sunlit shallow water and pastel sky)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
LANT, GOLDB, TEALB, CEDAR, SEAB = (210, 50, 40), (240, 190, 90), (30, 90, 100), (130, 70, 40), (120, 200, 220)

LAN = variant('Bathhouse', 'lantern', 'Lantern (dark)', True,
    win=(16, 30, 36), view=(8, 18, 22), surf=(24, 44, 52), text=(240, 230, 214), muted=(140, 160, 160),
    accent=LANT, selbg=(110, 40, 34), link=(250, 200, 140), visited=(220, 170, 190), pos=(140, 210, 170), neu=GOLDB, neg=(250, 100, 80),
    line=(0, 0, 0), solid='#0e1c22', title_on=(250, 238, 220), title_off=(90, 112, 116), shadow=(0, 0, 0), band=(20, 38, 46), cord=(60, 40, 30))
SEA = variant('Bathhouse', 'seaside', 'Seaside (light)', False,
    win=(230, 240, 238), view=(242, 248, 246), surf=(212, 228, 226), text=(30, 44, 50), muted=(100, 122, 128),
    accent=(190, 60, 50), selbg=(40, 100, 110), link=(30, 110, 140), visited=(130, 70, 100), pos=(50, 130, 100), neu=(200, 140, 40), neg=(190, 50, 40),
    line=(204, 222, 220), solid='#dceae8', title_on=(30, 44, 50), title_off=(140, 160, 164), shadow=(20, 50, 60), band=(206, 232, 236), cord=(130, 90, 60))
V = (LAN, SEA)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a cord strung along the band with a little red paper lantern hanging from it every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 11, 0.7, hexp(P['cord'], 0.8 * a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        cx = b + 12
        if P['dark']: out.append(circ(cx, yb - 6, 5, GOLDB, 0.16 * a))
        out.append(rr(cx - 3, yb - 9.6, 6, 7.4, 3, LANT, a))
        out.append(rect(cx - 2, yb - 10.4, 4, 1, hexp((40, 30, 24), a))); out.append(rect(cx - 2, yb - 2.6, 4, 1, hexp((40, 30, 24), a)))
        out.append(rect(cx - 3, yb - 6.2, 6, 0.5, hexp(GOLDB, 0.7 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """round paper lanterns with dark caps; the close lantern burns brighter red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    body = (240, 70, 50) if kind == 'close' else (GOLDB if kind == 'minimize' else (236, 226, 206))
    if hov: body = mix(body, WHITE, 0.3)
    out = [rr(cx - 7.6, cy - 8, 15.2, 16, 7, body, op), rect(cx - 5, cy - 9, 10, 2, hexp((40, 30, 24), op)), rect(cx - 5, cy + 7, 10, 2, hexp((40, 30, 24), op)),
           rect(cx - 7.4, cy - 3.4, 14.8, 0.6, hexp((0, 0, 0), op * 0.2)), rect(cx - 7.4, cy + 3, 14.8, 0.6, hexp((0, 0, 0), op * 0.2)), glyph(kind, cx, cy, 1.8, (60, 20, 14), op, 1.3)]
    if hov or prs: out.insert(0, circ(cx, cy, 11, GOLDB, op * 0.25))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    return [rr(x + w_ - 18, y + 5, 7, 9, 3.5, LANT, 0.9)] if n == 'topright' else []

S = dict(name='Bathhouse', slug='bathhouse', default='lantern', aliases='dark=lantern light=seaside', variants=V,
         widget=('org.kde.bathhouse.railway', 'Railway', '120,100,460,440'),
         font=('Itim', 400, 14, 'itim', 'Itim-Regular.ttf'),
         wm_font='Itim,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A spirit town of red lanterns, a towering bathhouse glowing at night and a little train gliding over a flooded sea.',
         deco_desc='A deep-teal title band with a cord strung along it and a red paper lantern every 24 px; paper-lantern buttons',
         lnf_desc='A hand-drawn fantasy: red lanterns, a bathhouse at night, steam and a train over a flooded sea.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=8, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(LANT, 2, 0.95), (GOLDB, 1, 0.8)]),
         task=focus_task(LANT, GOLDB, r=8), pop_r=8, panel_r=8,
         splash=dict(title='bathhouse', sub='the last train runs over the water', style='dots', letter=3, weight='Font.Normal', size=64),
         icon_cols=[LANT, GOLDB, TEALB, SEAB])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
