"""Marionette — a crime family's patriarch and the son who inherits everything: a black poster with a hand working the
strings of a puppet, crisp white serif capitals, a red rose in a lapel, candlelit wood panelling and the oranges on
the kitchen table. Dark 'Family' by default, light 'Wedding' (champagne linen and sunlight in the garden)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
ROSE, ORANGE_, GOLDM, WOODM, CHAMP = (150, 16, 24), (230, 130, 40), (200, 170, 110), (70, 44, 28), (236, 224, 196)

FAM = variant('Marionette', 'family', 'Family (dark)', True,
    win=(14, 13, 12), view=(6, 6, 6), surf=(26, 24, 22), text=(232, 226, 214), muted=(140, 132, 120),
    accent=(210, 60, 60), selbg=(110, 20, 26), link=(220, 190, 140), visited=(220, 140, 120), pos=(150, 180, 120), neu=ORANGE_, neg=(220, 60, 60),
    line=(0, 0, 0), solid='#0c0b0a', title_on=(244, 240, 230), title_off=(100, 96, 90), shadow=(0, 0, 0), band=(20, 19, 18), string=(220, 214, 200))
WED = variant('Marionette', 'wedding', 'Wedding (light)', False,
    win=(240, 232, 214), view=(248, 244, 232), surf=(228, 218, 196), text=(28, 22, 18), muted=(118, 104, 90),
    accent=ROSE, selbg=(110, 30, 34), link=(110, 70, 40), visited=(140, 50, 50), pos=(70, 110, 50), neu=(180, 110, 30), neg=ROSE,
    line=(200, 186, 160), solid='#d8c8a4', title_on=(28, 22, 18), title_off=(166, 154, 136), shadow=(50, 30, 20), band=(234, 224, 202), string=(60, 48, 40))
V = (FAM, WED)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """puppet strings hanging along the foot: a hairline control bar with a string dropping every 6 px, a cross every 24"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 9
    out = [band_rect(n, bx0, by0, bw, y, 0.8, hexp(P['string'], 0.8 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        sx = t + 3
        if sx < x0 or sx + 0.5 > x1: continue
        i = int(round((t - origin) / 6))
        ln = (6, 8, 5, 7)[i % 4]
        out.append(rect(sx, y + 0.8, 0.5, ln, hexp(P['string'], 0.65 * a)))
        if i % 4 == 1 and sx - 2 >= x0 and sx + 2.5 <= x1: out.append(rect(sx - 2, y + 0.8 + ln, 4.5, 0.8, hexp(P['string'], 0.8 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """black velvet buttons in thin gold rings; close is a red rose bud"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        petal = mix(ROSE, WHITE, 0.2) if hov else ROSE
        out = [circ(cx, cy, 7.6, petal, op)]
        for k in range(5):
            a_ = math.radians(72 * k - 90)
            out.append(pth(f'M{cx:.2f},{cy:.2f} Q{cx + 7 * math.cos(a_ - 0.5):.2f},{cy + 7 * math.sin(a_ - 0.5):.2f} {cx + 5 * math.cos(a_ + 0.4):.2f},{cy + 5 * math.sin(a_ + 0.4):.2f}', stroke=(80, 6, 12), sw=0.9, sop=op))
        out.append(glyph(kind, cx, cy, 1.6, (255, 230, 230), op * (1 if hov else 0.7), 1.3))
        return ''.join(out)
    body = (30, 28, 26) if P['dark'] else (40, 32, 28)
    if hov: body = mix(body, GOLDM, 0.3)
    return circ(cx, cy, 8, GOLDM, op) + circ(cx, cy, 7, body, op) + glyph(kind, cx, cy, 1.9, (236, 226, 204), op, 1.4)

def pop_ex(P, n, x, y, w_, h_):
    """two puppet strings dropping into the top of popups"""
    if n != 'top' or w_ < 60: return []
    return [rect(x + w_ * 0.3, y, 0.6, 12, hexp(P['string'], 0.5)), rect(x + w_ * 0.7, y, 0.6, 9, hexp(P['string'], 0.5))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['string'], 0.8)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(ROSE, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(ROSE, 0.18), extra=pill_extra(side, hexp(ROSE if not P['dark'] else (210, 60, 60)), 2, 1))
    return None

S = dict(name='Marionette', slug='marionette', default='family', aliases='dark=family light=wedding', variants=V,
         widget=('org.kde.marionette.strings', 'Strings', '120,100,440,440'),
         font=('Gloock', 400, 15, 'gloock', 'Gloock-Regular.ttf'),
         wm_font='Gloock,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A black poster, a hand working puppet strings, white serif capitals, a red rose and oranges.',
         deco_desc='A black title band with puppet strings dangling along its foot; velvet buttons in gold rings and a rose-bud close',
         lnf_desc='A crime family\'s patriarch and his heir: black, white serif, puppet strings and a red rose.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=5, rtop=1, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='marionette', sub='the family business', style='bar', letter=10, weight='Font.Normal', size=62),
         icon_cols=[ROSE, ORANGE_, GOLDM, CHAMP])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
