"""Mandolin — a 1994 novel of a Greek island in the Second World War, kept to its warmth: whitewashed houses and blue
shutters above a dazzling sea, olive groves, a doctor and his daughter, an occupying officer who plays the mandolin and
sings, a pine marten, a festival, a fall of the earth and a long life afterwards. Light 'Aegean' by default (whitewash,
sea blue and olive), dark 'Taverna' (a warm night under strings of lights)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SEAM, OLIVEM, WASHM, SPRUCE, BULB = (30, 110, 170), (120, 130, 70), (248, 246, 240), (170, 120, 70), (250, 210, 120)

AEG = variant('Mandolin', 'aegean', 'Aegean (light)', False,
    win=(246, 246, 242), view=(252, 252, 250), surf=(232, 234, 228), text=(24, 36, 50), muted=(100, 112, 124),
    accent=SEAM, selbg=(30, 80, 130), link=(30, 100, 160), visited=(110, 70, 110), pos=(90, 120, 60), neu=(200, 150, 40), neg=(190, 60, 50),
    line=(226, 228, 222), solid='#f2f2ec', title_on=(24, 36, 50), title_off=(150, 160, 170), shadow=(20, 40, 60), band=(240, 242, 238), meander=SEAM)
TAV = variant('Mandolin', 'taverna', 'Taverna (dark)', True,
    win=(20, 28, 40), view=(12, 17, 26), surf=(30, 40, 56), text=(240, 236, 226), muted=(140, 150, 170),
    accent=BULB, selbg=(50, 70, 110), link=(170, 200, 240), visited=(210, 180, 210), pos=(170, 200, 130), neu=BULB, neg=(240, 110, 90),
    line=(0, 0, 0), solid='#121a26', title_on=(244, 240, 230), title_off=(90, 100, 124), shadow=(0, 0, 0), band=(24, 34, 50), meander=BULB)
V = (AEG, TAV)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a Greek key meander running along the foot of the band, one turn every 8 px"""
    nn, x0, x1, bases = cells(n, bx0, bw, 8)
    a = 1 if active else 0.35
    yb = by0 + TT - 2
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} L{b:.2f},{yb - 6:.2f} L{b + 6:.2f},{yb - 6:.2f} L{b + 6:.2f},{yb - 2:.2f} L{b + 3:.2f},{yb - 2:.2f} L{b + 3:.2f},{yb - 4:.2f} M{b:.2f},{yb:.2f} L{b + 8:.2f},{yb:.2f}', stroke=P['meander'], sw=1, sop=0.85 * a, cap='butt'))
    return out

def btn(P, kind, st, bw, bh):
    """mandolin rosettes: a dark round sound hole ringed with inlay; close has a red inlay"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    inlay = (200, 60, 50) if kind == 'close' else (SEAM if not P['dark'] else BULB)
    if hov: inlay = mix(inlay, WHITE, 0.3)
    dots = ''.join(circ(cx + 6.6 * math.cos(k * math.pi / 6), cy + 6.6 * math.sin(k * math.pi / 6), 0.7, inlay, op) for k in range(12))
    return circ(cx, cy, 8.4, SPRUCE, op) + dots + circ(cx, cy, 5, inlay, op) + circ(cx, cy, 4, (30, 20, 14), op) + glyph(kind, cx, cy, 1.6, (240, 230, 210), op, 1.2)

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 20 + k * 5, y + 8 + (k % 2) * 2, 1.4, BULB, 0.9) for k in range(3)] if n == 'topright' else []

S = dict(name='Mandolin', slug='mandolin', default='aegean', aliases='light=aegean dark=taverna', variants=V,
         widget=('org.kde.mandolin.strings', 'Strings', '120,100,460,440'),
         font=('Caudex', 400, 15, 'caudex', 'Caudex-Regular.ttf'),
         wm_font='Caudex,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Whitewash and blue shutters above a dazzling sea, olive groves, a mandolin playing and a festival night.',
         deco_desc='A whitewash title band with a Greek key meander running along its foot; mandolin-rosette buttons',
         lnf_desc='A novel of a Greek island in wartime, kept to its warmth: whitewash, sea blue, olives and a mandolin.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('meander', 2, 0.9), (OLIVEM, 1, 0.8)]),
         task=focus_task('meander', OLIVEM, r=4), pop_r=4, panel_r=4,
         splash=dict(title='Mandolin', sub='someone is playing down by the harbour', style='dots', letter=3, weight='Font.Normal', size=66),
         icon_cols=[SEAM, OLIVEM, WASHM, SPRUCE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
