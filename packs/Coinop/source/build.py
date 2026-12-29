"""Coinop — a street-fighting arcade cabinet in a smoky early-nineties arcade: a backlit marquee with chasing bulbs,
black laminate, coin-door orange, chunky convex push-buttons in red, blue and yellow, and that hot yellow lifebar.
Dark 'Cabinet' by default, light 'Marquee'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
LIFE, DRAIN, PUNCH, KICK, COIN, BULB = (250, 214, 40), (220, 40, 30), (214, 36, 40), (40, 90, 210), (244, 128, 32), (255, 236, 170)

CAB = variant('Coinop', 'cabinet', 'Cabinet (dark)', True,
    win=(20, 18, 24), view=(12, 11, 15), surf=(32, 29, 38), text=(240, 236, 228), muted=(150, 144, 160),
    accent=LIFE, selbg=(40, 90, 210), link=(120, 170, 250), visited=(244, 128, 32), pos=(110, 210, 90), neu=LIFE, neg=(240, 70, 60),
    line=(0, 0, 0), solid='#18141e', title_on=(255, 246, 220), title_off=(120, 114, 128), shadow=(0, 0, 0), band=(28, 24, 32), lit=COIN)
MARQ = variant('Coinop', 'marquee', 'Marquee (light)', False,
    win=(246, 240, 226), view=(255, 252, 244), surf=(234, 226, 208), text=(24, 20, 28), muted=(110, 100, 96),
    accent=(214, 36, 40), selbg=(40, 90, 210), link=(30, 70, 180), visited=(180, 80, 20), pos=(40, 130, 50), neu=(190, 140, 0), neg=(200, 40, 30),
    line=(150, 140, 120), solid='#d8402c', title_on=(24, 20, 28), title_off=(160, 150, 136), shadow=(40, 20, 10), band=(250, 230, 170), lit=PUNCH)
V = (CAB, MARQ)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the marquee's chase lights: a row of bulbs on a 24 px pitch along the foot, every other one lit, on a coin-door stripe"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 5, 5, hexp(P['lit'], 0.95 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for i, base in enumerate(range(int(k0), int(x1) + 12, 12)):
        cx = base + 6
        if cx - 2.4 < x0 or cx + 2.4 > x1: continue
        lit = (int(round((base - origin) / 12)) % 2) == 0
        out.append(circ(cx, by0 + TT - 2.5, 2.2, BULB if lit else (90, 70, 40), a * (1 if lit else 0.8)))
    return out

def btn(P, kind, st, bw, bh):
    """convex arcade push-buttons: punch red closes, kick blue maximises, yellow minimises"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'close': PUNCH, 'maximize': KICK, 'restore': KICK, 'minimize': (230, 180, 20)}.get(kind, (150, 150, 160))
    dy = 1.2 if prs else 0
    out = [circ(cx, cy + 1.6, 8.6, (0, 0, 0), op * 0.6),
           circ(cx, cy + dy, 8.2, mix(col, (0, 0, 0), 0.25), op),
           circ(cx, cy - 0.8 + dy, 7.0, mix(col, WHITE, 0.25) if hov else col, op),
           f'<ellipse cx="{cx - 2:.2f}" cy="{cy - 3.4 + dy:.2f}" rx="3.6" ry="1.8" style="fill:#ffffff;fill-opacity:{op * 0.5:.2f}"/>']
    out.append(glyph(kind, cx, cy - 0.6 + dy, 2.2, (255, 255, 255), op, 1.8))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a coin-door orange stripe across the top of popups"""
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
    return [rect(x + i0, y + 3, w_ - i0 - i1, 2, hexp(P['lit'], 0.9))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(LIFE, 0.95)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(DRAIN, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(LIFE, 0.16), extra=pill_extra(side, hexp(LIFE if P['dark'] else PUNCH), 4, 2))
    return None

S = dict(name='Coinop', slug='coinop', default='cabinet', aliases='dark=cabinet light=marquee', variants=V,
         widget=('org.kde.coinop.round', 'Round', '120,100,480,400'),
         font=('Black Han Sans', 400, 15, 'blackhansans', 'BlackHanSans-Regular.ttf'),
         wm_font='Black Han Sans,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Black laminate, a backlit marquee with chasing bulbs, convex push-buttons and a hot yellow lifebar.',
         deco_desc='A marquee title band edged with a coin-door stripe and chasing bulbs; red, blue and yellow arcade push-buttons',
         lnf_desc='An early-nineties street-fighting arcade cabinet: marquee bulbs, push-buttons and yellow lifebars.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='coinop', sub='insert coin', style='blocks', letter=4, weight='Font.Normal', size=76),
         icon_cols=[LIFE, PUNCH, KICK, COIN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
