"""Redsauce — a 1970s crime saga in New York: red-checked tablecloths in a back-room trattoria, a straw-wrapped bottle with
a candle in it, a long walk through a kitchen into a red-lit nightclub, gold chains and a garlic-thin sauce simmering all
night. Light 'Trattoria' by default (cream and gingham red), dark 'Copa' (nightclub red and gold)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
TOMATO, GOLDR, CREAM, BASIL, WINE = (196, 36, 36), (212, 170, 80), (248, 240, 222), (60, 110, 60), (100, 20, 30)

TRAT = variant('Redsauce', 'trattoria', 'Trattoria (light)', False,
    win=(246, 238, 222), view=(252, 247, 236), surf=(236, 224, 202), text=(52, 22, 18), muted=(130, 96, 80),
    accent=TOMATO, selbg=(140, 30, 30), link=(170, 40, 30), visited=(110, 60, 90), pos=BASIL, neu=(190, 130, 30), neg=TOMATO,
    line=(222, 204, 176), solid='#f4ead6', title_on=(52, 22, 18), title_off=(170, 140, 120), shadow=(70, 20, 10), band=(244, 234, 214), check=TOMATO)
COPA = variant('Redsauce', 'copa', 'Copa (dark)', True,
    win=(40, 14, 16), view=(26, 8, 10), surf=(56, 20, 22), text=(248, 228, 206), muted=(186, 140, 120),
    accent=GOLDR, selbg=(130, 30, 34), link=(240, 196, 120), visited=(230, 150, 150), pos=(150, 200, 120), neu=(240, 200, 90), neg=(250, 90, 80),
    line=(0, 0, 0), solid='#2a0c0e', title_on=(250, 230, 200), title_off=(140, 90, 80), shadow=(0, 0, 0), band=(50, 16, 18), check=(150, 30, 34))
V = (TRAT, COPA)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a hem of red gingham along the foot of the title band"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT
    col = P['check']
    out = [band_rect(n, bx0, by0, bw, yb - 8, 8, hexp(mix(col, P['band'], 0.55), a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 8) * 8 + origin
    for base in range(int(k0), int(x1) + 8, 8):
        if base < x0 or base + 4 > x1: continue
        out.append(rect(base, yb - 8, 4, 4, hexp(col, a)))
        if base + 8 <= x1: out.append(rect(base + 4, yb - 4, 4, 4, hexp(col, a)))
    out.append(band_rect(n, bx0, by0, bw, yb - 9, 1, hexp(GOLDR, 0.8 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """little white dinner plates with a gold rim; close is a plate of red sauce"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    out = [circ(cx + 0.6, cy + 1, 8.6, (0, 0, 0), op * 0.18), circ(cx, cy, 8.6, CREAM, op), circ(cx, cy, 8.6, None, op, stroke=GOLDR, sw=1.2), circ(cx, cy, 5.6, (238, 228, 208), op)]
    if kind == 'close':
        out.append(circ(cx, cy, 4.8, TOMATO if not hov else (230, 60, 50), op))
        out.append(glyph(kind, cx, cy, 1.8, CREAM, op, 1.3))
    else:
        out.append(glyph(kind, cx, cy, 2.2, WINE if not hov else TOMATO, op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [rect(x + w_ - 30 + k * 6, y + 6 + (k % 2) * 0, 3, 3, hexp(P['check'], 0.85)) for k in range(4)] + \
           [rect(x + w_ - 27 + k * 6, y + 9, 3, 3, hexp(P['check'], 0.85)) for k in range(3)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(P['check'], 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(GOLDR, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=6, fill=hexp(P['check'], 0.16), extra=pill_extra(side, hexp(GOLDR), 3, 2))
    return None

S = dict(name='Redsauce', slug='redsauce', default='trattoria', aliases='light=trattoria dark=copa', variants=V,
         widget=('org.kde.redsauce.booth', 'Booth', '120,100,460,440'),
         font=('Yeseva One', 400, 15, 'yesevaone', 'YesevaOne-Regular.ttf'),
         wm_font='Yeseva One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Red-checked tablecloths in a back-room trattoria, a candle in a straw bottle and a red-lit nightclub.',
         deco_desc='A cream title band hemmed with red gingham under a gold rule; little dinner-plate buttons, the close a plate of sauce',
         lnf_desc='A 1970s New York crime saga: gingham tablecloths, a straw-wrapped bottle and a nightclub glowing red.',
         geo=dict(title_edge=(5, 14), edges=(14, 22), bw=24, spacing=3, rtop=6, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=6, panel_r=6,
         splash=dict(title='Redsauce', sub='a table by the stage', style='dots', letter=2, weight='Font.Normal', size=66),
         icon_cols=[TOMATO, GOLDR, CREAM, BASIL])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
