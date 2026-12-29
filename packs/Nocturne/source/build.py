"""Nocturne — an early-2000s drama of a concert pianist who survives a long war hidden in a ruined city, told through its
music and its quiet: a radio studio before it all began, ivory and ebony keys, grey winter light through broken windows,
snow, a single candle and a piano found in an empty house. Light 'Ivory' by default (warm ivory and ebony), dark 'Moonlit'
(cold blue night and candle gold)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
IVORY, EBONY, CANDLE, FELT, MOONN = (244, 238, 222), (24, 22, 22), (240, 196, 110), (120, 30, 36), (170, 186, 210)

IVO = variant('Nocturne', 'ivory', 'Ivory (light)', False,
    win=(238, 234, 224), view=(248, 246, 238), surf=(224, 218, 204), text=(30, 28, 28), muted=(110, 104, 98),
    accent=FELT, selbg=(60, 56, 56), link=(60, 70, 110), visited=(110, 60, 70), pos=(80, 110, 80), neu=(170, 130, 50), neg=(160, 50, 50),
    line=(214, 208, 194), solid='#e8e2d4', title_on=(30, 28, 28), title_off=(156, 150, 140), shadow=(30, 26, 20), band=(234, 228, 214), white=IVORY, black=EBONY)
MOON = variant('Nocturne', 'moonlit', 'Moonlit (dark)', True,
    win=(20, 24, 32), view=(12, 14, 20), surf=(30, 34, 46), text=(226, 230, 238), muted=(130, 140, 160),
    accent=CANDLE, selbg=(60, 66, 90), link=(180, 200, 230), visited=(200, 170, 190), pos=(150, 200, 170), neu=CANDLE, neg=(230, 110, 100),
    line=(0, 0, 0), solid='#12161e', title_on=(232, 236, 244), title_off=(90, 98, 116), shadow=(0, 0, 0), band=(24, 28, 38), white=(200, 206, 216), black=(8, 8, 12))
V = (IVO, MOON)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of keyboard along the foot of the band: ivory keys 6 px wide, two ebony keys in each group of four"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 7, 7, hexp(P['white'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        for k in range(4): out.append(rect(b + k * 6, yb - 7, 0.6, 7, hexp(mix(P['white'], P['black'], 0.5), a)))
        out.append(rect(b + 4, yb - 7, 3.4, 4.4, hexp(P['black'], a))); out.append(rect(b + 10.6, yb - 7, 3.4, 4.4, hexp(P['black'], a)))
    if nn in ('topleft', 'top', 'topright'): out.append(band_rect(n, bx0, by0, bw, yb - 8, 1, hexp(FELT, 0.9 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """small upright keys: ivory with an ebony slip; the close key has a red felt strip"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    face = mix(P['white'], WHITE, 0.5) if hov else P['white']
    dy = 1 if prs else 0
    return (rr(cx - 7, cy - 8 + dy, 14, 16, 1.6, face, op, stroke=(120, 114, 104), sw=0.6, sop=op) + rect(cx - 7, cy - 8 + dy, 14, 3, hexp(FELT if kind == 'close' else P['black'], op))
            + glyph(kind, cx, cy + 2 + dy, 2, (40, 36, 34), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 16, y + 12
    return [rect(cx - 6, cy - 4, 1, 8, hexp(P['muted'], 0.7)), circ(cx - 7.6, cy + 4, 2, P['muted'], 0.7), rect(cx + 2, cy - 6, 1, 8, hexp(P['muted'], 0.7)), circ(cx + 0.4, cy + 2, 2, P['muted'], 0.7), rect(cx - 6, cy - 4, 9, 1.4, hexp(P['muted'], 0.7))]

S = dict(name='Nocturne', slug='nocturne', default='ivory', aliases='light=ivory dark=moonlit', variants=V,
         widget=('org.kde.nocturne.keys', 'Fallboard', '120,100,460,440'),
         font=('Yrsa', 500, 15, 'yrsa', 'Yrsa[wght].ttf'),
         wm_font='Yrsa,12,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Ivory and ebony keys, grey winter light through broken windows, snow, a single candle and a piano in an empty house.',
         deco_desc='An ivory title band with a strip of keyboard along its foot under a red felt line; small upright key buttons',
         lnf_desc='A quiet drama told through music: ivory and ebony, winter light, a candle and a piano.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=3, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('black', 2, 0.9), (FELT, 1, 0.9)]),
         task=focus_task('muted', FELT, r=3), pop_r=3, panel_r=3,
         splash=dict(title='Nocturne', sub='play it softly', style='dots', letter=4, weight='Font.Medium', size=70),
         icon_cols=[IVORY, EBONY, CANDLE, FELT])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
