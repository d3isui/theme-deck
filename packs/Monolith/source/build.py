"""Monolith — the black slab of the early two-thousands: matte black plastic cut with fine horizontal grooves, standing on
end, a cold blue light along its edge and the deep blue of its start-up screen. Dark 'Matte' by default, light 'Silver'
(the slimmer model) on deep blue."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BLUE, GLOW, RESET = (52, 120, 255), (122, 168, 255), (90, 220, 110)

MATTE = variant('Monolith', 'matte', 'Matte (dark)', True,
    win=(18, 18, 22), view=(10, 10, 13), surf=(30, 30, 36), text=(226, 232, 244), muted=(140, 150, 170),
    accent=(60, 120, 255), selbg=(30, 80, 210), link=(100, 160, 255), visited=(170, 150, 250), pos=(100, 210, 170), neu=(230, 200, 90),
    neg=(240, 90, 90), line=(0, 0, 0), solid='#05070f', title_on=(214, 224, 246), title_off=(96, 104, 124), shadow=(0, 4, 24),
    band=(20, 20, 25), groove_hi=(46, 46, 54), groove_lo=(4, 4, 6))
SILVER = variant('Monolith', 'silver', 'Silver (light)', False,
    win=(212, 215, 221), view=(230, 232, 236), surf=(196, 199, 206), text=(24, 28, 40), muted=(96, 104, 120),
    accent=(30, 80, 210), selbg=(30, 80, 210), link=(30, 80, 210), visited=(110, 60, 170), pos=(20, 130, 100), neu=(170, 120, 0),
    neg=(200, 40, 40), line=(120, 124, 132), solid='#0e1a46', title_on=(22, 26, 38), title_off=(124, 130, 142), shadow=(10, 20, 60),
    band=(204, 207, 214), groove_hi=(236, 238, 242), groove_lo=(150, 154, 162))
V = (MATTE, SILVER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """fine grooves cut across the upper band and the blue light along its foot"""
    nn, mx, x0, x1 = span(n, bx0, bw, 4)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.5
    out = []
    for k in range(2):   # kept above the buttons, so nothing runs behind the app icon
        y = by0 + 1.2 + k * 2.2
        out += [band_rect(n, bx0, by0, bw, y, 1, hexp(P['groove_lo'], 0.9 * a)), band_rect(n, bx0, by0, bw, y + 1, 0.8, hexp(P['groove_hi'], 0.8 * a))]
    out += [band_rect(n, bx0, by0, bw, by0 + TT - 2, 2, hexp(BLUE, a)), band_rect(n, bx0, by0, bw, by0 + TT - 4, 2, hexp(GLOW, 0.25 * a))]
    return out

def btn(P, kind, st, bw, bh):
    """flat switches with a lit edge: blue for minimise and maximise, red to close"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    led = (240, 70, 60) if kind == 'close' else BLUE
    body = (34, 34, 40) if P['dark'] else (176, 180, 188)
    if hov: body = mix(body, led, 0.25)
    return ''.join([rr(cx - 9.5, cy - 7, 19, 14, 2.2, (0, 0, 0) if P['dark'] else (120, 124, 132), op),
                    rr(cx - 8.5, cy - 6, 17, 12, 1.6, body, op),
                    rr(cx - 7, cy + 3.6, 14, 1.6, 0.8, led, op),
                    glyph(kind, cx, cy - 1, 2.4, led if not hov else WHITE, op, 1.5)])

def pop_ex(P, n, x, y, w_, h_):
    """grooves across the top of popups"""
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
    out = []
    for k in range(3):
        yy = y + 3 + k * 3.2
        out += [rect(x + i0, yy, w_ - i0 - i1, 1, hexp(P['groove_lo'], 0.9)), rect(x + i0, yy + 1, w_ - i0 - i1, 0.8, hexp(P['groove_hi'], 0.8))]
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.4, hexp(BLUE, 0.9)), rect(x + i0, y + 2.9, w_ - i0 - i1, 2, hexp(GLOW, 0.18))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(BLUE, 0.16 if P['dark'] else 0.2),
                    extra=pill_extra(side, hexp(BLUE), 2, 3))
    if name == 'hover':
        return dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(BLUE, 0.08 if P['dark'] else 0.12))
    return None

S = dict(name='Monolith', slug='monolith', default='matte', aliases='dark=matte light=silver', variants=V,
         widget=('org.kde.monolith.towers', 'Towers', '120,100,440,420'),
         font=('Lexend Exa', 400, 12, 'lexendexa', 'LexendExa[wght].ttf'),
         wm_font='Lexend Exa,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Matte black cut with fine grooves, and a cold blue light along the edge.',
         deco_desc='A matte black title band cut with fine grooves over a blue light; flat switches lit blue and red',
         lnf_desc='The black slab standing on end: matte grooves, a cold blue light and deep blue.',
         geo=dict(title_edge=(6, 8), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=13),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=2,
         splash=dict(title='monolith', sub='', style='bar', letter=10, weight='Font.Light', size=52),
         icon_cols=[BLUE, GLOW, (60, 60, 70), (240, 70, 60)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
