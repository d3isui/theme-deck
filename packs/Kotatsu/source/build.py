"""Kotatsu — the family console under the heated table: cream-white plastic, deep maroon trim, a gold faceplate and round
maroon buttons, the warmth of a winter living room. Light 'Cream' on a maroon desktop, dark 'Lacquer' (maroon title bars
with a gold hairline)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
MAROON, DEEP, GOLD, CREAM, BRASS = (160, 30, 43), (92, 14, 22), (201, 162, 90), (241, 236, 224), (168, 128, 60)

CREAMV = variant('Kotatsu', 'cream', 'Cream (light)', False,
    win=(241, 236, 224), view=(250, 247, 240), surf=(229, 221, 204), text=(62, 22, 26), muted=(132, 100, 92),
    accent=MAROON, selbg=MAROON, link=(150, 32, 44), visited=(140, 96, 30), pos=(60, 120, 60), neu=(176, 128, 20), neg=(196, 40, 30),
    line=MAROON, solid='#8e1b24', title_on=(96, 18, 26), title_off=(168, 136, 126), shadow=(60, 10, 14), band=(236, 229, 214),
    green=(70, 120, 40), blue=(40, 80, 150), cyan=(30, 120, 120))
LACQUER = variant('Kotatsu', 'lacquer', 'Lacquer (dark)', True,
    win=(44, 20, 22), view=(32, 14, 16), surf=(60, 28, 30), text=(246, 236, 222), muted=(188, 152, 140),
    accent=GOLD, selbg=MAROON, link=(228, 182, 112), visited=(232, 150, 140), pos=(150, 200, 120), neu=(232, 192, 92), neg=(242, 112, 100),
    line=(14, 4, 6), solid='#3a1216', title_on=(248, 228, 192), title_off=(178, 128, 118), shadow=(20, 2, 4), band=(124, 24, 34),
    blue=(120, 160, 220), cyan=(110, 190, 180))
V = (CREAMV, LACQUER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.55)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the faceplate: a maroon lip under the title band with a gold hairline above it"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.5
    lip = DEEP if P['dark'] else MAROON
    return [band_rect(n, bx0, by0, bw, by0 + TT - 4, 4, hexp(lip, a)), band_rect(n, bx0, by0, bw, by0 + TT - 6, 1.2, hexp(GOLD, a))]

def btn(P, kind, st, bw, bh):
    """round controller buttons: gold for minimise and maximise, maroon (cream on the dark band) to close"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    r = 7.6 if (hov or prs) else 7.0
    if kind == 'close':
        face = (CREAM if P['dark'] else MAROON) if not hov else (214, 50, 50)
        mark = MAROON if (P['dark'] and not hov) else CREAM
    else:
        face, mark = (GOLD if not hov else (222, 186, 110)), DEEP
    return ''.join([circ(cx, cy + 1, r + 0.6, DEEP, op * 0.7), circ(cx, cy, r, face, op),
                    pth(f'M{cx - r * 0.6:.2f},{cy - r * 0.2:.2f} A{r * 0.65:.2f},{r * 0.65:.2f} 0 0,1 {cx + r * 0.2:.2f},{cy - r * 0.62:.2f}',
                        stroke=WHITE, sw=1.2, sop=op * 0.5),
                    glyph(kind, cx, cy, 3.0, mark, op, 1.7)])

def pop_ex(P, n, x, y, w_, h_):
    """popups carry the faceplate along their top: gold hairline over a maroon lip; a little speaker grille top right"""
    lip = MAROON if not P['dark'] else (124, 24, 34)
    out = []
    if n == 'top': out += [rect(x, y + 4, w_, 3, hexp(lip)), rect(x, y + 8.5, w_, 1, hexp(GOLD))]
    if n == 'topleft': out += [rect(x + 14, y + 4, w_ - 14, 3, hexp(lip)), rect(x + 14, y + 8.5, w_ - 14, 1, hexp(GOLD))]
    if n == 'topright':
        out += [rect(x, y + 4, w_ - 14, 3, hexp(lip)), rect(x, y + 8.5, w_ - 14, 1, hexp(GOLD))]
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 14 if n == 'topleft' else 0; i1 = 14 if n == 'topright' else 0
        return [rect(x + i0, y + 2.5, w_ - i0 - i1, 1.2, hexp(GOLD, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=8, fill=hexp(GOLD, 0.22 if P['dark'] else 0.28),
                    extra=pill_extra(side, hexp(MAROON if not P['dark'] else GOLD), 3, 4))
    return None

S = dict(name='Kotatsu', slug='kotatsu', default='cream', aliases='light=cream dark=lacquer', variants=V,
         widget=('org.kde.kotatsu.slots', 'Slots', '120,100,440,400'),
         font=('Mochiy Pop One', 400, 12, 'mochiypop', 'MochiyPopOne-Regular.ttf'),
         wm_font='Mochiy Pop One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='The family console under a warm table: cream plastic, maroon trim, a gold faceplate.',
         deco_desc='A cream title band on a maroon lip with a gold hairline; round gold and maroon controller buttons',
         lnf_desc='Cream plastic, maroon trim and a gold faceplate: the family console of a winter living room.',
         geo=dict(title_edge=(5, 11), edges=(16, 26), bw=22, spacing=5, rtop=12, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=12, panel_r=12,
         splash=dict(title='kotatsu', sub='pull up a cushion', style='dots', letter=1, weight='Font.Normal', size=74),
         icon_cols=[MAROON, GOLD, (40, 80, 150), (70, 120, 40)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
