"""Quartet — the rounded grey console of the sixteen-bit years, the one with the four coloured buttons: soft cool greys and
a red, yellow, green and blue that turn up everywhere in short bright dashes. Light 'Shell', dark 'Smoke'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
RED, YELLOW, GREEN, BLUE = (211, 58, 44), (240, 196, 25), (58, 166, 85), (52, 102, 196)
FOUR = (RED, YELLOW, GREEN, BLUE)

SHELL = variant('Quartet', 'shell', 'Shell (light)', False,
    win=(222, 221, 226), view=(238, 237, 241), surf=(206, 205, 211), text=(40, 40, 48), muted=(110, 110, 120),
    accent=BLUE, selbg=BLUE, link=BLUE, visited=(150, 60, 150), pos=(40, 140, 70), neu=(176, 130, 0), neg=RED,
    line=(132, 131, 140), solid='#7a7984', title_on=(44, 44, 52), title_off=(140, 140, 148), shadow=(30, 30, 50), band=(212, 211, 217),
    red=(200, 50, 40), green=(40, 140, 70), yellow=(170, 120, 0), blue=(40, 90, 180), magenta=(150, 60, 150), cyan=(20, 120, 140))
SMOKE = variant('Quartet', 'smoke', 'Smoke (dark)', True,
    win=(40, 40, 46), view=(30, 30, 35), surf=(54, 54, 60), text=(232, 232, 238), muted=(152, 152, 162),
    accent=(96, 144, 232), selbg=BLUE, link=(124, 164, 242), visited=(212, 144, 222), pos=(96, 202, 122), neu=(242, 202, 64), neg=(242, 94, 82),
    line=(14, 14, 18), solid='#2c2c33', title_on=(236, 236, 242), title_off=(130, 130, 140), shadow=(0, 0, 0), band=(56, 56, 63),
    red=(242, 94, 82), green=(96, 202, 122), yellow=(242, 202, 64), blue=(110, 156, 242), magenta=(212, 144, 222), cyan=(90, 200, 210))
V = (SHELL, SMOKE)

def dashes(x0, x1, y, h, a=1.0, origin=0):
    """the four colours in short dashes on a 24 px repeat (6 px each, a 2 px gap)"""
    out = []
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for i, c in enumerate(FOUR):
            a0, a1 = max(x0, base + i * 6 + 1), min(x1, base + i * 6 + 5)
            if a1 > a0: out.append(rect(a0, y, a1 - a0, h, hexp(c, a)))
    return out

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.6)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    origin = bx0 + bw if nn == 'topleft' else bx0   # keep the 24 px rhythm continuous into the top tiles
    return dashes(x0, x1, by0 + TT - 5, 3, a, origin)

def btn(P, kind, st, bw, bh):
    """flat round buttons with a soft dish: red to close, green to maximise, yellow to minimise"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'close': RED, 'maximize': GREEN, 'restore': GREEN, 'minimize': YELLOW}.get(kind, BLUE)
    if hov: col = mix(col, WHITE, 0.18)
    r = 7.4
    rim = (170, 170, 178) if not P['dark'] else (24, 24, 28)
    return ''.join([circ(cx, cy, r + 1.4, rim, op), circ(cx, cy, r, col, op),
                    circ(cx, cy + (0.8 if prs else 0.4), r - 2.2, mix(col, (0, 0, 0), 0.08), op * 0.9),
                    glyph(kind, cx, cy, 2.8, (40, 30, 10) if kind == 'minimize' else WHITE, op, 1.7)])

def pop_ex(P, n, x, y, w_, h_):
    """the four colours dashed along the foot of every popup"""
    if n == 'bottom': return dashes(x, x + w_, y + h_ - 7, 3, 1, x)
    if n == 'bottomleft': return dashes(x + 14, x + w_, y + h_ - 7, 3, 1, x + w_)
    if n == 'bottomright': return dashes(x, x + w_ - 14, y + h_ - 7, 3, 1, x)
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n == 'top': return dashes(x, x + w_, y + 2, 2.4, 0.9, x)
    if n == 'topleft': return dashes(x + 16, x + w_, y + 2, 2.4, 0.9, x + w_)
    if n == 'topright': return dashes(x, x + w_ - 16, y + 2, 2.4, 0.9, x)
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(BLUE, 0.16 if not P['dark'] else 0.28),
                    extra=pill_extra(side, hexp(BLUE if not P['dark'] else (124, 164, 242)), 3, 4))
    return None

S = dict(name='Quartet', slug='quartet', default='shell', aliases='light=shell dark=smoke', variants=V,
         widget=('org.kde.quartet.cart', 'Cart', '120,100,440,400'),
         font=('Rubik', 700, 14, 'rubik', 'Rubik[wght].ttf'),
         wm_font='Rubik,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Soft cool greys with red, yellow, green and blue in short bright dashes.',
         deco_desc='A soft grey title band dashed in red, yellow, green and blue; flat round buttons in the same colours',
         lnf_desc='The rounded grey console with the four coloured buttons.',
         geo=dict(title_edge=(5, 10), edges=(16, 24), bw=22, spacing=5, rtop=14, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=14, panel_r=14,
         splash=dict(title='quartet', sub='red  yellow  green  blue', style='dots', letter=2, weight='Font.Bold', size=78),
         icon_cols=[RED, YELLOW, GREEN, BLUE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
