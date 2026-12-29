"""Reactor — the heavy black console of the early two-thousands with the glowing green core: black and gunmetal, a
translucent toxic green jewel, glowing tubes and a slightly alien menu. Dark 'Core' by default, light 'Crystal' (the
see-through green edition)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
TOXIC, LIME, MOSS, GUN, PALE = (141, 198, 63), (190, 236, 110), (52, 92, 20), (58, 62, 56), (214, 245, 154)

COREV = variant('Reactor', 'core', 'Core (dark)', True,
    win=(20, 24, 18), view=(12, 15, 11), surf=(32, 38, 28), text=(226, 240, 214), muted=(140, 160, 126),
    accent=TOXIC, selbg=(70, 120, 30), link=(160, 220, 90), visited=(220, 200, 110), pos=TOXIC, neu=(230, 200, 80),
    neg=(240, 100, 80), line=(0, 0, 0), solid='#0e1a0a', title_on=(214, 245, 154), title_off=(100, 120, 90), shadow=(10, 30, 0),
    band=(24, 28, 22), bevel=(70, 76, 66))
CRYSTAL = variant('Reactor', 'crystal', 'Crystal (light)', False,
    win=(226, 236, 220), view=(240, 246, 236), surf=(210, 224, 202), text=(22, 36, 16), muted=(90, 110, 80),
    accent=(70, 130, 20), selbg=(70, 130, 20), link=(60, 120, 20), visited=(120, 90, 20), pos=(50, 130, 30), neu=(160, 120, 0),
    neg=(190, 50, 40), line=(100, 130, 90), solid='#3c6e1a', title_on=(20, 40, 12), title_off=(110, 130, 100), shadow=(20, 50, 10),
    band=(204, 226, 190), bevel=(255, 255, 255))
V = (COREV, CRYSTAL)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a gunmetal bevel along the top and a glowing green tube along the foot"""
    nn, mx, x0, x1 = span(n, bx0, bw, 10)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    return [band_rect(n, bx0, by0, bw, by0 + 1, 1.4, hexp(P['bevel'], 0.7 * a)),
            band_rect(n, bx0, by0, bw, by0 + TT - 6, 4, hexp(TOXIC, 0.22 * a)), band_rect(n, bx0, by0, bw, by0 + TT - 5, 2, hexp(LIME if P['dark'] else TOXIC, a))]

def btn(P, kind, st, bw, bh):
    """translucent green jewels with a glint; the close jewel burns red when you point at it"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = TOXIC if not (kind == 'close' and hov) else (232, 70, 50)
    if hov and kind != 'close': col = LIME
    out = [circ(cx, cy, 9.2, col, op * 0.18), circ(cx, cy, 7.4, mix(col, (0, 0, 0), 0.45), op),
           circ(cx, cy, 6.2, col, op * 0.9), circ(cx, cy + 1.6, 4.0, mix(col, WHITE, 0.35), op * 0.55),
           f'<ellipse cx="{cx - 2.2:.2f}" cy="{cy - 3.0:.2f}" rx="2.6" ry="1.5" style="fill:#ffffff;fill-opacity:{op * 0.75:.2f}"/>',
           glyph(kind, cx, cy + 0.4, 2.5, (10, 24, 4), op, 1.7)]
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small glowing core in the top-left corner of popups, and a tube along their foot"""
    out = []
    if n == 'topleft': out += [circ(x + 12, y + 12, 6, TOXIC, 0.2), circ(x + 12, y + 12, 3.4, LIME, 0.9), circ(x + 11, y + 11, 1.2, WHITE, 0.8)]
    if n in ('bottom', 'bottomleft', 'bottomright'):
        i0 = 14 if n == 'bottomleft' else 0; i1 = 14 if n == 'bottomright' else 0
        out += [rect(x + i0, y + h_ - 9, w_ - i0 - i1, 4, hexp(TOXIC, 0.18)), rect(x + i0, y + h_ - 8, w_ - i0 - i1, 2, hexp(TOXIC, 0.85))]
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.6, hexp(TOXIC, 0.9)), rect(x + i0, y + 3.1, w_ - i0 - i1, 3, hexp(TOXIC, 0.15))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(TOXIC, 0.18 if P['dark'] else 0.25),
                    extra=pill_extra(side, hexp(LIME if P['dark'] else (70, 130, 20)), 3, 4))
    return None

S = dict(name='Reactor', slug='reactor', default='core', aliases='dark=core light=crystal', variants=V,
         widget=('org.kde.reactor.core', 'Core', '120,100,440,420'),
         font=('Black Ops One', 400, 14, 'blackopsone', 'BlackOpsOne-Regular.ttf'),
         wm_font='Black Ops One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Black and gunmetal with a translucent toxic-green core and glowing tubes.',
         deco_desc='A black title band with a gunmetal bevel and a glowing green tube; translucent green jewel buttons',
         lnf_desc='The heavy black console with the glowing green core.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=-8, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=-8, panel_r=6,
         splash=dict(title='reactor', sub='core online', style='bar', letter=4, weight='Font.Normal', size=70),
         icon_cols=[TOXIC, (60, 62, 58), LIME, (232, 70, 50)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
