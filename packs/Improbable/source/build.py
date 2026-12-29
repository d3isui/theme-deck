"""Improbable — a comic science-fiction radio-series-turned-novel: an ordinary man in a dressing gown swept off a demolished
Earth, an electronic guidebook with a big friendly cover, a stolen ship that makes impossible things happen, poetry best
not heard, a towel always within reach and a very large number as the answer. Dark 'Guide' by default (deep space and
lime-green screen glow), light 'Beachtowel' (sunny stripes)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
LIMEI, PINKI, ORANGEI, TEALI, PLUM = (170, 230, 60), (240, 90, 140), (250, 160, 50), (40, 180, 190), (70, 40, 90)
DOTS = ((3, 6, 1.4), (8, 10, 0.8), (13, 5, 2.0), (17, 11, 1.1), (21, 7, 0.6))

GUIDE = variant('Improbable', 'guide', 'Guide (dark)', True,
    win=(24, 18, 36), view=(14, 10, 22), surf=(36, 28, 52), text=(236, 236, 226), muted=(150, 140, 170),
    accent=LIMEI, selbg=(70, 50, 110), link=(170, 230, 120), visited=(230, 160, 220), pos=LIMEI, neu=ORANGEI, neg=PINKI,
    line=(0, 0, 0), solid='#160f22', title_on=(240, 240, 230), title_off=(100, 90, 120), shadow=(0, 0, 0), band=(30, 22, 44), dotc=LIMEI)
TOWEL = variant('Improbable', 'beachtowel', 'Beachtowel (light)', False,
    win=(250, 244, 228), view=(255, 251, 240), surf=(240, 230, 206), text=(40, 30, 50), muted=(124, 110, 130),
    accent=(210, 60, 110), selbg=(80, 50, 110), link=(30, 130, 150), visited=(140, 60, 130), pos=(80, 150, 40), neu=(220, 130, 20), neg=(210, 50, 80),
    line=(232, 220, 196), solid='#f6ecd6', title_on=(40, 30, 50), title_off=(170, 160, 150), shadow=(60, 40, 60), band=(250, 236, 206), dotc=TEALI)
V = (GUIDE, TOWEL)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """improbable little dots of every size bobbing along the foot of the band, and a tiny towel stripe under them"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.3
    yb = by0 + TT - 2
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out.append(band_rect(n, bx0, by0, bw, yb, 1.2, hexp(PINKI, 0.8 * a))); out.append(band_rect(n, bx0, by0, bw, yb + 1.2, 1.2, hexp(ORANGEI, 0.8 * a)))
    for b in bases:
        for dx, dy, r in DOTS: out.append(circ(b + dx, yb - dy, r, P['dotc'], 0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """friendly rounded keys on a handheld gadget, each a different colour; close is pink"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = PINKI if kind == 'close' else (ORANGEI if kind == 'minimize' else TEALI)
    if hov: col = mix(col, WHITE, 0.3)
    dy = 1.2 if prs else 0
    return (rr(cx - 8, cy - 7 + 1.6, 16, 14, 5, mix(col, (0, 0, 0), 0.35), op) + rr(cx - 8, cy - 7 + dy, 16, 14, 5, col, op)
            + rr(cx - 5.6, cy - 5.6 + dy, 6, 2.4, 1.2, WHITE, op * 0.45) + glyph(kind, cx, cy + dy, 2, (30, 20, 40), op, 1.5))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 14 - k * 6, y + 10 + (k % 2) * 3, 1.6 - k * 0.3, P['dotc'], 0.8) for k in range(3)] if n == 'topright' else []

S = dict(name='Improbable', slug='improbable', default='guide', aliases='dark=guide light=beachtowel', variants=V,
         widget=('org.kde.improbable.guidebook', 'Guidebook', '120,100,460,440'),
         font=('Changa', 600, 14, 'changa', 'Changa[wght].ttf'),
         wm_font='Changa,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='An electronic guidebook with a big friendly cover, a ship that makes impossible things happen and a towel within reach.',
         deco_desc='A deep-space title band with improbable dots of every size along its foot over a towel stripe; friendly gadget-key buttons',
         lnf_desc='A comic science-fiction novel: a friendly electronic guidebook, impossible things and a towel.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=24, spacing=3, rtop=10, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(PINKI, 1, 0.9), (ORANGEI, 1, 0.9), (TEALI, 1, 0.9)]),
         task=focus_task('dotc', PINKI, r=10), pop_r=10, panel_r=10,
         splash=dict(title='improbable', sub='bring a towel, just in case', style='blocks', letter=2, weight='Font.Bold', size=60),
         icon_cols=[LIMEI, PINKI, ORANGEI, TEALI])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
