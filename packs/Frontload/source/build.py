"""Frontload — the grey toaster of the eighties: two-tone grey plastic, a dark ribbed lower half, black stripes, square
black pads with round red buttons and pill-shaped rubber keys, a red power light. Light 'Grey', dark 'Blackbox'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
LGREY, MGREY, DGREY, BLACK, RED = (196, 196, 194), (150, 150, 148), (74, 74, 74), (20, 20, 20), (204, 30, 30)

GREY = variant('Frontload', 'grey', 'Grey (light)', False,
    win=(206, 206, 203), view=(226, 226, 223), surf=(190, 190, 187), text=(24, 24, 24), muted=(96, 96, 96),
    accent=RED, selbg=RED, link=(176, 28, 28), visited=(110, 60, 140), pos=(40, 120, 50), neu=(170, 120, 0), neg=RED,
    line=(70, 70, 70), solid='#5a5a5a', title_on=(20, 20, 20), title_off=(110, 110, 108), shadow=(0, 0, 0),
    band=LGREY, lower=DGREY, stripe=BLACK, blue=(40, 70, 150), cyan=(20, 110, 120))
BLACKBOX = variant('Frontload', 'blackbox', 'Blackbox (dark)', True,
    win=(28, 28, 28), view=(16, 16, 16), surf=(42, 42, 42), text=(232, 232, 232), muted=(150, 150, 150),
    accent=(232, 52, 44), selbg=(196, 32, 32), link=(242, 96, 86), visited=(190, 160, 240), pos=(120, 200, 110), neu=(230, 190, 70),
    neg=(240, 80, 70), line=(0, 0, 0), solid='#141414', title_on=(238, 238, 238), title_off=(120, 120, 120), shadow=(0, 0, 0),
    band=(40, 40, 40), lower=(22, 22, 22), stripe=(92, 92, 92), blue=(110, 150, 230), cyan=(90, 190, 190))
V = (GREY, BLACKBOX)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the ribbed lower half: a dark strip along the foot of the title band with two stripes in it"""
    nn, mx, x0, x1 = span(n, bx0, bw)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.55
    y = by0 + TT - 9
    return [band_rect(n, bx0, by0, bw, y, 9, hexp(P['lower'], a)), band_rect(n, bx0, by0, bw, y + 2.5, 1.2, hexp(P['stripe'], a)),
            band_rect(n, bx0, by0, bw, y + 5.5, 1.2, hexp(P['stripe'], a))]

def btn(P, kind, st, bw, bh):
    """close is a round red button on a black square pad; the rest are rubber pills"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        red = (236, 56, 48) if hov else RED
        return ''.join([rr(cx - 9, cy - 9, 18, 18, 3, BLACK, op), circ(cx, cy, 6.6 if not prs else 6.0, red, op),
                        pth(f'M{cx - 4:.2f},{cy - 1:.2f} A4.6,4.6 0 0,1 {cx + 1:.2f},{cy - 4.4:.2f}', stroke=WHITE, sw=1.1, sop=op * 0.45),
                        glyph('close', cx, cy, 2.6, WHITE, op, 1.6)])
    pill = (60, 60, 60) if hov else BLACK
    return ''.join([rr(cx - 10, cy - 6, 20, 12, 6, MGREY if not P['dark'] else (70, 70, 70), op * 0.9),
                    rr(cx - 9, cy - 5, 18, 10, 5, pill, op), glyph(kind, cx, cy, 2.6, (230, 230, 230), op, 1.5)])

def pop_ex(P, n, x, y, w_, h_):
    """popups: two black stripes run along the top, the way they cross the pad"""
    out = []
    if n in ('top', 'topleft', 'topright'):
        i0 = 14 if n == 'topleft' else 0; i1 = 14 if n == 'topright' else 0
        out += [rect(x + i0, y + 4, w_ - i0 - i1, 1.6, hexp(P['stripe'], 0.85)), rect(x + i0, y + 7.5, w_ - i0 - i1, 1.6, hexp(P['stripe'], 0.85))]
    if n == 'topright': out.append(circ(x + w_ - 9, y + 6, 2.4, RED))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 2, w_ - i0 - i1, 1.4, hexp(P['stripe'], 0.7))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(P['lower'], 0.35 if not P['dark'] else 0.8),
                    extra=pill_extra(side, hexp(RED), 3, 4))
    if name == 'hover':
        return dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(P['lower'], 0.2 if not P['dark'] else 0.5))
    return None

S = dict(name='Frontload', slug='frontload', default='grey', aliases='light=grey dark=blackbox', variants=V,
         widget=('org.kde.frontload.bay', 'Bay', '120,100,440,380'),
         font=('Jersey 10', 400, 18, 'jersey10', 'Jersey10-Regular.ttf'),
         wm_font='Jersey 10,14,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Two-tone grey plastic, a ribbed dark half, black stripes and a red power light.',
         deco_desc='A grey title band over a dark ribbed strip with two stripes; a round red button on a black pad to close, rubber pills for the rest',
         lnf_desc='The grey front-loader: two-tone plastic, black stripes and a red power light.',
         geo=dict(title_edge=(4, 12), edges=(14, 24), bw=22, spacing=5, rtop=4, title_size=19),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=5, panel_r=4,
         splash=dict(title='frontload', sub='push down to play', style='blocks', letter=3, weight='Font.Normal', size=84),
         icon_cols=[RED, DGREY, (40, 70, 150), (150, 150, 148)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
