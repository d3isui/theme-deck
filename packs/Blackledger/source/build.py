"""Blackledger — a 2000s psychological-thriller anime mood: a brilliant student and a relentless detective locked in a
battle of wits, a quiet bedroom desk at midnight, rain on the window, a candle, an old ledger filled in a careful gothic
hand, and choral music swelling over a tense game of cat and mouse. Dark 'Midnight' by default (black, oxblood and candle
gold), light 'Vellum' (old paper, iron-gall ink and oxblood)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
OXBLOOD, CANDLE, INKB, VELLUM, RAINB = (130, 26, 34), (240, 190, 100), (20, 18, 22), (236, 224, 196), (120, 130, 150)

MIDN = variant('Blackledger', 'midnight', 'Midnight (dark)', True,
    win=(18, 16, 18), view=(9, 8, 10), surf=(30, 26, 28), text=(236, 228, 214), muted=(150, 136, 126),
    accent=(200, 50, 56), selbg=(100, 22, 30), link=(220, 200, 170), visited=(200, 170, 180), pos=(160, 200, 150), neu=CANDLE, neg=(230, 70, 70),
    line=(0, 0, 0), solid='#121012', title_on=(240, 232, 218), title_off=(104, 94, 90), shadow=(0, 0, 0), band=(22, 19, 21), ink=(200, 190, 176), seal=OXBLOOD)
VELL = variant('Blackledger', 'vellum', 'Vellum (light)', False,
    win=(238, 228, 206), view=(246, 238, 220), surf=(224, 210, 184), text=(28, 22, 24), muted=(116, 100, 90),
    accent=OXBLOOD, selbg=(90, 24, 30), link=(60, 60, 90), visited=(110, 50, 70), pos=(60, 110, 60), neu=(170, 120, 30), neg=(170, 30, 30),
    line=(224, 212, 188), solid='#eae0c8', title_on=(28, 22, 24), title_off=(164, 150, 132), shadow=(40, 20, 20), band=(234, 222, 198), ink=INKB, seal=OXBLOOD)
V = (MIDN, VELL)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a ruled ink line along the foot of the band with a small ink drip falling from it every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 6
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out.append(band_rect(n, bx0, by0, bw, yb, 0.9, hexp(P['ink'], 0.85 * a)))
    for b in bases:
        x = b + 15
        out.append(pth(f'M{x - 1:.2f},{yb:.2f} Q{x - 0.8:.2f},{yb + 2.4:.2f} {x:.2f},{yb + 3.2:.2f} Q{x + 0.8:.2f},{yb + 2.4:.2f} {x + 1:.2f},{yb:.2f} Z', fill=P['ink'], op=0.9 * a))
        out.append(circ(x, yb + 4.4, 0.9, P['seal'], 0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """wax seals with a ragged edge; close is pressed in oxblood, the others in black wax"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    wax = OXBLOOD if kind == 'close' else (44, 40, 44)
    if hov: wax = mix(wax, WHITE, 0.2)
    edge = 'M' + ' L'.join(f'{cx + (8 if k % 2 == 0 else 7) * math.cos(k * math.pi / 8):.2f},{cy + (8 if k % 2 == 0 else 7) * math.sin(k * math.pi / 8):.2f}' for k in range(16)) + ' Z'
    return (pth(edge, fill=wax, op=op) + circ(cx, cy, 5.2, None, op, stroke=mix(wax, WHITE, 0.25), sw=0.8, sop=op)
            + glyph(kind, cx, cy, 1.6, mix(wax, WHITE, 0.7), op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 10, 3, P['seal'], 0.9), circ(x + w_ - 10, y + 10, 1.4, None, 0.9, stroke=mix(OXBLOOD, WHITE, 0.3), sw=0.5, sop=0.9)] if n == 'topright' else []

S = dict(name='Blackledger', slug='blackledger', default='midnight', aliases='dark=midnight light=vellum', variants=V,
         widget=('org.kde.blackledger.ledger', 'Ledger', '120,100,460,440'),
         font=('UnifrakturMaguntia', 400, 16, 'unifraktur', 'UnifrakturMaguntia-Book.ttf'),
         wm_font='UnifrakturMaguntia,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A battle of wits at midnight: a quiet desk, rain on the window, a candle, an old ledger in a gothic hand, a choir.',
         deco_desc='A black title band with a ruled ink line along its foot and an ink drip falling every 24 px; wax-seal buttons, the close one oxblood',
         lnf_desc='A 2000s psychological-thriller mood: midnight, rain, candlelight, an old ledger and a battle of wits.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(OXBLOOD, 2, 0.95), ('ink', 1, 0.6)]),
         task=focus_task(OXBLOOD, CANDLE, r=2), pop_r=2, panel_r=2,
         splash=dict(title='Blackledger', sub='every move written down in advance', style='dots', letter=2, weight='Font.Normal', size=76),
         icon_cols=[OXBLOOD, CANDLE, INKB, VELLUM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
