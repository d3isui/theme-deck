"""Gambitcrown — a 2000s mecha-rebellion anime mood: an exiled prince playing a nation as a chessboard, an empire in royal
purple and gold, masked rebels, a schoolboy double life, giant knightly machines and every plan three moves ahead. Dark
'Imperial' by default (deep purple, gold and black), light 'Ivory' (ivory, purple and gold, like a royal ballroom)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
ROYAL, GOLDG, IVORYG, ONYX, CRIMG = (90, 40, 140), (214, 176, 80), (244, 236, 216), (18, 14, 24), (190, 30, 60)

IMPER = variant('Gambitcrown', 'imperial', 'Imperial (dark)', True,
    win=(26, 18, 38), view=(15, 10, 24), surf=(38, 28, 54), text=(240, 232, 248), muted=(156, 140, 176),
    accent=GOLDG, selbg=(90, 40, 140), link=(210, 190, 250), visited=(230, 180, 210), pos=(160, 210, 150), neu=GOLDG, neg=(240, 90, 110),
    line=(0, 0, 0), solid='#1a1226', title_on=(244, 236, 250), title_off=(110, 96, 130), shadow=(0, 0, 0), band=(32, 22, 46), sq=(70, 34, 110), sq2=(20, 14, 30))
IVOR = variant('Gambitcrown', 'ivory', 'Ivory (light)', False,
    win=(244, 238, 226), view=(252, 248, 240), surf=(230, 222, 206), text=(36, 20, 52), muted=(120, 106, 130),
    accent=ROYAL, selbg=(90, 40, 140), link=(80, 50, 160), visited=(130, 50, 100), pos=(60, 120, 60), neu=(180, 130, 30), neg=CRIMG,
    line=(228, 220, 204), solid='#f0e8da', title_on=(36, 20, 52), title_off=(166, 154, 170), shadow=(40, 20, 60), band=(240, 232, 216), sq=ROYAL, sq2=IVORYG)
V = (IMPER, IVOR)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """two rows of chequerboard squares along the foot of the band, purple and dark, edged with a gold hairline"""
    nn, x0, x1, bases = cells(n, bx0, bw, 8)
    a = 1 if active else 0.35
    yb = by0 + TT - 1
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out.append(band_rect(n, bx0, by0, bw, yb - 9, 0.8, hexp(GOLDG, 0.9 * a)))
    for k, b in enumerate(bases):
        i = int(round((b - bx0) / 8))
        out.append(rect(b, yb - 8, 4, 4, hexp(P['sq'] if i % 2 == 0 else P['sq2'], a)))
        out.append(rect(b + 4, yb - 8, 4, 4, hexp(P['sq2'] if i % 2 == 0 else P['sq'], a)))
        out.append(rect(b, yb - 4, 4, 4, hexp(P['sq2'] if i % 2 == 0 else P['sq'], a)))
        out.append(rect(b + 4, yb - 4, 4, 4, hexp(P['sq'] if i % 2 == 0 else P['sq2'], a)))
    return out

def btn(P, kind, st, bw, bh):
    """gold coins stamped with a small crown of three points; close is a crimson coin"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = CRIMG if kind == 'close' else GOLDG
    if hov: col = mix(col, WHITE, 0.3)
    dark = mix(col, (0, 0, 0), 0.45)
    crown = f'M{cx - 4:.2f},{cy - 4.6:.2f} L{cx - 4:.2f},{cy - 7.4:.2f} L{cx - 2:.2f},{cy - 5.6:.2f} L{cx:.2f},{cy - 8:.2f} L{cx + 2:.2f},{cy - 5.6:.2f} L{cx + 4:.2f},{cy - 7.4:.2f} L{cx + 4:.2f},{cy - 4.6:.2f} Z'
    return (circ(cx, cy, 8, dark, op) + circ(cx, cy, 7, col, op) + circ(cx, cy, 5.6, None, op, stroke=dark, sw=0.5, sop=op)
            + pth(crown, fill=dark, op=op * 0.8) + glyph(kind, cx, cy + 1, 1.5, ONYX if kind != 'close' else WHITE, op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 14, y + 6, 4, 4, hexp(P['sq'], 0.95)), rect(x + w_ - 10, y + 10, 4, 4, hexp(P['sq'], 0.95)), rect(x + w_ - 10, y + 6, 4, 4, hexp(GOLDG, 0.95)), rect(x + w_ - 14, y + 10, 4, 4, hexp(GOLDG, 0.95))] if n == 'topright' else []

S = dict(name='Gambitcrown', slug='gambitcrown', default='imperial', aliases='dark=imperial light=ivory', variants=V,
         widget=('org.kde.gambitcrown.board', 'Board', '120,100,460,440'),
         font=('Rozha One', 400, 15, 'rozhaone', 'RozhaOne-Regular.ttf'),
         wm_font='Rozha One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='An exiled prince playing a nation like a chessboard: royal purple and gold, masked rebels and giant knightly machines.',
         deco_desc='A royal title band with two rows of chequerboard squares along its foot under a gold hairline; gold-coin crown buttons',
         lnf_desc='A 2000s mecha-rebellion mood: royal purple and gold, a chessboard empire and every plan three moves ahead.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(GOLDG, 2, 0.95), ('sq', 2, 0.9)]),
         task=focus_task(GOLDG, 'sq', r=2), pop_r=2, panel_r=2,
         splash=dict(title='Gambitcrown', sub='three moves ahead, always', style='bar', letter=4, weight='Font.Normal', size=66),
         icon_cols=[ROYAL, GOLDG, IVORYG, ONYX])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
