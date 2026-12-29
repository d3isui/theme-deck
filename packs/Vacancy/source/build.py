"""Vacancy — a 1960 black-and-white suspense classic: a rainy night drive off the main highway, a twelve-room roadside
motel with a buzzing neon sign, a pegboard of room keys on diamond fobs, stuffed birds in the parlour, an old house up on
the hill with one lit window, and an opening title sequence of grey bars sliding past each other. Dark 'Motel' by default
(wet night and neon red), light 'Daylight' (flat grey film-stock daylight)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
NEONV, GREYV, FOB, KEYB, NIGHTV = (240, 60, 70), (150, 150, 150), (200, 40, 50), (200, 170, 90), (20, 20, 24)
BARS = ((0, 3, 14, 0.9), (6, 6, 10, 0.6), (2, 9, 18, 0.75))   # (x, y from top, length, strength) in one 24 px cell

MOTEL = variant('Vacancy', 'motel', 'Motel (dark)', True,
    win=(24, 24, 26), view=(14, 14, 16), surf=(36, 36, 38), text=(228, 228, 226), muted=(140, 140, 140),
    accent=NEONV, selbg=(90, 30, 36), link=(220, 200, 200), visited=(200, 170, 190), pos=(160, 200, 160), neu=(220, 190, 110), neg=NEONV,
    line=(0, 0, 0), solid='#18181a', title_on=(236, 236, 234), title_off=(96, 96, 96), shadow=(0, 0, 0), band=(28, 28, 30), bar=GREYV)
DAYV = variant('Vacancy', 'daylight', 'Daylight (light)', False,
    win=(226, 226, 224), view=(240, 240, 238), surf=(210, 210, 208), text=(28, 28, 28), muted=(108, 108, 106),
    accent=(170, 40, 50), selbg=(60, 60, 60), link=(60, 60, 90), visited=(100, 60, 80), pos=(70, 110, 70), neu=(160, 130, 50), neg=(170, 40, 50),
    line=(206, 206, 204), solid='#dcdcda', title_on=(28, 28, 28), title_off=(150, 150, 148), shadow=(20, 20, 20), band=(218, 218, 216), bar=(120, 120, 120))
V = (MOTEL, DAYV)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """grey horizontal bars sliding past each other along the foot of the band, like a famous title sequence"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.3
    yb = by0 + TT - 12
    out = []
    for b in bases:
        for dx, dy, ln, s in BARS:
            out.append(rect(b + dx, yb + dy, ln, 1.6, hexp(P['bar'], s * a)))
    return out

def btn(P, kind, st, bw, bh):
    """motel key fobs: long diamond-shaped plastic tags with a room number stamp; close is the red one"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = FOB if kind == 'close' else ((60, 110, 70) if kind == 'minimize' else (50, 80, 130))
    if hov: col = mix(col, WHITE, 0.3)
    return (circ(cx, cy - 8.6, 1.6, None, op, stroke=KEYB, sw=0.9, sop=op)
            + pth(f'M{cx:.2f},{cy - 7:.2f} L{cx + 6:.2f},{cy:.2f} L{cx:.2f},{cy + 7:.2f} L{cx - 6:.2f},{cy:.2f} Z', fill=col, op=op, stroke=mix(col, WHITE, 0.3), sw=0.6, sop=op)
            + glyph(kind, cx, cy, 1.6, WHITE, op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [rect(x + w_ - 34, y + 6 + k * 3, 20 - k * 6, 1.4, hexp(P['bar'], 0.7)) for k in range(3)]

S = dict(name='Vacancy', slug='vacancy', default='motel', aliases='dark=motel light=daylight', variants=V,
         widget=('org.kde.vacancy.office', 'Office', '120,100,460,440'),
         font=('Damion', 400, 16, 'damion', 'Damion-Regular.ttf'),
         wm_font='Damion,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A rainy roadside motel with a buzzing neon sign, room keys on diamond fobs and an old house on the hill.',
         deco_desc='A black title band with grey bars sliding past each other along its foot; diamond key-fob buttons',
         lnf_desc='A 1960 black-and-white suspense classic: a roadside motel, neon in the rain and a house on the hill.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('bar', 2, 0.7), (NEONV, 1, 0.8)]),
         task=focus_task('bar', NEONV, r=2), pop_r=2, panel_r=2,
         splash=dict(title='Vacancy', sub='twelve rooms, twelve vacancies', style='bar', letter=2, weight='Font.Normal', size=78),
         icon_cols=[NEONV, GREYV, KEYB, NIGHTV])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
