"""Overseen — a 1949 dystopian novel: a grey city of crumbling flats and giant ministry pyramids, posters of a watching
face on every landing, a screen in every room that cannot be switched off, ration coupons, rewritten records slid down a
tube to the furnace, and one secret diary. Dark 'Ministry' by default (concrete grey and alarm red), light 'Ration'
(newsprint grey and cheap ink)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
ALARM, CONC, INKO, NEWS, SICK = (200, 30, 30), (110, 112, 112), (30, 30, 32), (210, 208, 198), (170, 176, 140)

MIN = variant('Overseen', 'ministry', 'Ministry (dark)', True,
    win=(30, 31, 32), view=(18, 19, 20), surf=(42, 44, 45), text=(220, 220, 214), muted=(130, 132, 130),
    accent=ALARM, selbg=(100, 26, 26), link=(200, 200, 190), visited=(180, 160, 160), pos=(150, 170, 140), neu=(200, 180, 100), neg=(230, 60, 50),
    line=(0, 0, 0), solid='#1e1f20', title_on=(226, 226, 220), title_off=(92, 94, 94), shadow=(0, 0, 0), band=(36, 37, 38), eye=(150, 150, 146))
RAT = variant('Overseen', 'ration', 'Ration (light)', False,
    win=(216, 214, 204), view=(230, 228, 220), surf=(200, 198, 188), text=(30, 30, 30), muted=(100, 100, 96),
    accent=ALARM, selbg=(60, 60, 60), link=(60, 60, 80), visited=(100, 70, 70), pos=(80, 100, 70), neu=(150, 120, 50), neg=ALARM,
    line=(196, 194, 184), solid='#d4d2c8', title_on=(30, 30, 30), title_off=(140, 140, 132), shadow=(20, 20, 20), band=(206, 204, 194), eye=(60, 60, 60))
V = (MIN, RAT)

def eye(cx, cy, col, op, s=1.0):
    return (pth(f'M{cx - 5 * s:.2f},{cy:.2f} Q{cx:.2f},{cy - 4 * s:.2f} {cx + 5 * s:.2f},{cy:.2f} Q{cx:.2f},{cy + 4 * s:.2f} {cx - 5 * s:.2f},{cy:.2f} Z', stroke=col, sw=0.9, sop=op)
            + circ(cx, cy, 1.5 * s, col, op))

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a hard red rule along the foot of the band with a small open eye watching from every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 2
    out = [band_rect(n, bx0, by0, bw, yb, 2, hexp(ALARM, 0.9 * a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases: out.append(eye(b + 12, yb - 6, P['eye'], 0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """square grey speaker grilles bolted to the wall; close is alarm red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    col = ALARM if kind == 'close' else CONC
    if hov: col = mix(col, WHITE, 0.25)
    slats = ''.join(rect(cx - 5.4, cy - 4.6 + k * 2.4, 10.8, 1, hexp(mix(col, (0, 0, 0), 0.45), op)) for k in range(5))
    return rr(cx - 8, cy - 8, 16, 16, 1, col, op) + slats + rr(cx - 3.6, cy - 3.6, 7.2, 7.2, 0.6, col, op) + glyph(kind, cx, cy, 2, (240, 240, 236), op, 1.3)

def pop_ex(P, n, x, y, w_, h_):
    return [eye(x + w_ - 10, y + 9, P['eye'], 0.8, 0.8)] if n == 'topright' else []

S = dict(name='Overseen', slug='overseen', default='ministry', aliases='dark=ministry light=ration', variants=V,
         widget=('org.kde.overseen.wallscreen', 'Wallscreen', '120,100,460,440'),
         font=('Pathway Gothic One', 400, 16, 'pathwaygothic', 'PathwayGothicOne-Regular.ttf'),
         wm_font='Pathway Gothic One,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A grey city of crumbling flats and ministry pyramids, a watching face on every landing and a screen that never turns off.',
         deco_desc='A concrete-grey title band with a hard red rule along its foot and a small open eye every 24 px; speaker-grille buttons',
         lnf_desc='A 1949 dystopia: concrete grey, alarm red, posters that watch you and a screen that never turns off.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(ALARM, 2, 0.95)]),
         task=focus_task(CONC, ALARM, r=0), pop_r=1, panel_r=1,
         splash=dict(title='OVERSEEN', sub='the screen is always on', style='bar', letter=14, weight='Font.Normal', size=80),
         icon_cols=[ALARM, CONC, INKO, NEWS])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
