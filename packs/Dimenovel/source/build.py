"""Dimenovel — tangled crime stories told out of order, styled like a cheap pulp paperback: a worn, creased, sun-faded
yellow cover, a fat red title box, halftone dots, a ten-cent price, a dance contest, chrome diner booths, and a briefcase
that glows gold when it opens. Light 'Paperback' by default, dark 'Diner' (red vinyl, chrome and night)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PULPY, PULPR, INKD, GLOWD, CHROME, VINYL = (232, 200, 110), (196, 36, 30), (24, 20, 18), (250, 210, 90), (200, 206, 212), (150, 20, 26)

PAPER = variant('Dimenovel', 'paperback', 'Paperback (light)', False,
    win=(238, 222, 176), view=(246, 236, 204), surf=(228, 206, 150), text=INKD, muted=(120, 96, 60),
    accent=PULPR, selbg=(150, 30, 26), link=(140, 40, 30), visited=(90, 60, 40), pos=(70, 110, 40), neu=(180, 120, 20), neg=PULPR,
    line=(200, 176, 120), solid='#e6c46a', title_on=INKD, title_off=(160, 136, 96), shadow=(80, 50, 10), band=(234, 212, 156), dot=PULPR)
DINER = variant('Dimenovel', 'diner', 'Diner (dark)', True,
    win=(26, 18, 18), view=(16, 10, 10), surf=(40, 26, 26), text=(240, 228, 212), muted=(160, 130, 120),
    accent=GLOWD, selbg=(130, 20, 26), link=(240, 200, 120), visited=(230, 140, 120), pos=(150, 200, 120), neu=GLOWD, neg=(240, 70, 60),
    line=(0, 0, 0), solid='#1e1212', title_on=(248, 236, 216), title_off=(120, 96, 90), shadow=(0, 0, 0), band=(38, 24, 24), dot=GLOWD)
V = (PAPER, DINER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a red printed rule along the foot with a row of halftone dots above it, swelling and shrinking every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 3
    out = [band_rect(n, bx0, by0, bw, y, 3, hexp(PULPR, a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 4) * 4 + origin
    for t in range(int(k0), int(x1) + 4, 4):
        cx = t + 2
        if cx - 1.4 < x0 or cx + 1.4 > x1: continue
        i = int(round((t - origin) / 4)) % 6
        r = (0.5, 0.8, 1.1, 1.3, 1.1, 0.8)[i]
        out.append(circ(cx, y - 2.6, r, P['dot'], 0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round price stickers: red with a white rim, and a black one for close with a gold glint"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        out = [circ(cx, cy, 8, INKD, op), circ(cx, cy, 5 if not hov else 6.4, GLOWD, op * (0.6 if not hov else 0.9))]
        out.append(glyph(kind, cx, cy, 1.8, INKD, op, 1.5))
        return ''.join(out)
    col = mix(PULPR, WHITE, 0.2) if hov else PULPR
    return circ(cx, cy, 8, (246, 238, 220), op) + circ(cx, cy, 6.8, col, op) + glyph(kind, cx, cy, 1.9, (250, 240, 220), op, 1.5)

def pop_ex(P, n, x, y, w_, h_):
    """a creased, worn corner at the top-right of popups"""
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 22:.2f},{y + 1:.2f} L{x + w_ - 1:.2f},{y + 22:.2f}', stroke=P['muted'], sw=0.8, sop=0.5),
            pth(f'M{x + w_ - 12:.2f},{y + 1:.2f} L{x + w_ - 1:.2f},{y + 1:.2f} L{x + w_ - 1:.2f},{y + 12:.2f} Z', fill=P['muted'], op=0.25)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(PULPR, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=2, fill=hexp(PULPR, 0.14), extra=pill_extra(side, hexp(PULPR if not P['dark'] else GLOWD), 3, 0))
    return None

S = dict(name='Dimenovel', slug='dimenovel', default='paperback', aliases='light=paperback dark=diner', variants=V,
         widget=('org.kde.dimenovel.cover', 'Cover', '120,100,420,460'),
         font=('Bevan', 400, 14, 'bevan', 'Bevan-Regular.ttf'),
         wm_font='Bevan,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A worn yellow pulp paperback, a fat red title box, halftone dots, chrome diners and a glowing briefcase.',
         deco_desc='A yellowed title band over a red printed rule with halftone dots; red price-sticker buttons and a black close with a gold glint',
         lnf_desc='Tangled crime stories told out of order, styled like a cheap, worn pulp paperback.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='dimenovel', sub='out of order', style='blocks', letter=2, weight='Font.Normal', size=60),
         icon_cols=[PULPY, PULPR, GLOWD, INKD])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
