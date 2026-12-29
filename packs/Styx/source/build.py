"""Styx — fighting your way out of the underworld, again and again: blood crimson and ink black, a gold Greek key running
round everything, heavy ink outlines and blessings in the colours of the gods. Dark 'Tartarus' by default, light
'Elysium' (the gold-green fields)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GOLD, GOLD_D, CRIMSON, CRIMSON_D, INK = (232, 180, 70), (150, 104, 30), (190, 26, 40), (110, 10, 22), (12, 6, 8)

TARTARUS = variant('Styx', 'tartarus', 'Tartarus (dark)', True,
    win=(24, 14, 18), view=(16, 9, 12), surf=(40, 22, 28), text=(246, 226, 200), muted=(180, 140, 130),
    accent=GOLD, selbg=(170, 30, 40), link=(240, 190, 90), visited=(220, 120, 140), pos=(140, 210, 110), neu=(240, 190, 70), neg=(240, 80, 70),
    line=INK, solid='#3a0a12', title_on=(250, 222, 160), title_off=(140, 100, 90), shadow=(20, 0, 4), band=(110, 12, 26), meander=GOLD)
ELYSIUM = variant('Styx', 'elysium', 'Elysium (light)', False,
    win=(238, 232, 206), view=(246, 242, 224), surf=(224, 216, 182), text=(40, 34, 20), muted=(120, 108, 80),
    accent=(150, 116, 26), selbg=(66, 118, 72), link=(60, 110, 70), visited=(150, 80, 40), pos=(60, 130, 60), neu=(170, 120, 20), neg=(170, 50, 40),
    line=(60, 48, 24), solid='#5e7f3e', title_on=(40, 32, 16), title_off=(150, 140, 110), shadow=(40, 40, 10), band=(222, 206, 150), meander=(120, 90, 24))
V = (TARTARUS, ELYSIUM)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def meander(x0, x1, y, h, col, a, origin=0):
    """the Greek key: one hook every 12 px (two to a 24 px tile), drawn as a polyline and cut cleanly at the ends"""
    out = []
    u = h / 4.0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        pts = [(base, y + h), (base, y), (base + 9, y), (base + 9, y + 3 * u), (base + 3, y + 3 * u), (base + 3, y + u), (base + 6, y + u), (base + 6, y + 2 * u)]
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            lo, hi = max(x0, min(ax, bx)), min(x1, max(ax, bx))
            if ax == bx:
                if x0 <= ax <= x1: out.append(pth(f'M{ax:.2f},{ay:.2f} L{bx:.2f},{by:.2f}', stroke=col, sw=1.3, sop=a, cap='square'))
            elif hi > lo:
                out.append(pth(f'M{lo:.2f},{ay:.2f} L{hi:.2f},{by:.2f}', stroke=col, sw=1.3, sop=a, cap='square'))
        lo, hi = max(x0, base), min(x1, base + 12)   # the line along the foot ties the hooks together
        if hi > lo: out.append(pth(f'M{lo:.2f},{y + h:.2f} L{hi:.2f},{y + h:.2f}', stroke=col, sw=1.3, sop=a, cap='butt'))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a gold Greek key along the foot of the band between two ink rules"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    origin = bx0 + bw if nn == 'topleft' else bx0
    return [band_rect(n, bx0, by0, bw, by0 + TT - 11, 11, hexp(INK, 0.55 * a))] + meander(x0, x1, by0 + TT - 9.5, 7, P['meander'] if P['dark'] else GOLD, a, origin)

def btn(P, kind, st, bw, bh):
    """gold-rimmed discs of ink with a gold mark; the close one burns crimson"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    face = CRIMSON if kind == 'close' else INK
    if hov: face = mix(face, CRIMSON if kind != 'close' else (255, 90, 80), 0.45)
    return ''.join([circ(cx, cy, 8.2, INK, op), circ(cx, cy, 7.2, GOLD, op), circ(cx, cy, 5.8, face, op),
                    glyph(kind, cx, cy, 2.4, GOLD if kind != 'close' else (255, 230, 190), op, 1.7)])

def pop_ex(P, n, x, y, w_, h_):
    """the Greek key along the top and foot of popups"""
    if n not in ('top', 'topleft', 'topright', 'bottom', 'bottomleft', 'bottomright'): return []
    top = n.startswith('top')
    i0 = 14 if n.endswith('left') else 0; i1 = 14 if n.endswith('right') else 0
    origin = x + w_ if n.endswith('left') else x
    return meander(x + i0, x + w_ - i1, y + 5 if top else y + h_ - 12, 6, P['meander'], 0.85, origin)

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.6, hexp(P['meander'], 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(CRIMSON, 0.22 if P['dark'] else 0.14), extra=pill_extra(side, hexp(GOLD if P['dark'] else CRIMSON), 3, 4))
    return None

S = dict(name='Styx', slug='styx', default='tartarus', aliases='dark=tartarus light=elysium', variants=V,
         widget=('org.kde.styx.boons', 'Boons', '120,100,460,420'),
         font=('Julius Sans One', 400, 13, 'juliussans', 'JuliusSansOne-Regular.ttf'),
         wm_font='Julius Sans One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Crimson and ink black, a gold Greek key round everything and heavy ink outlines.',
         deco_desc='A crimson (gold) title band over a gold Greek key on ink; gold-rimmed ink buttons, crimson to close',
         lnf_desc='Fighting your way out of the underworld: crimson, ink, gold and the Greek key.',
         geo=dict(title_edge=(4, 14), edges=(16, 24), bw=22, spacing=4, rtop=4, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=4, panel_r=4, lw=2.2,
         splash=dict(title='styx', sub='once more', style='bar', letter=10, weight='Font.Normal', size=80),
         icon_cols=[CRIMSON, GOLD, (110, 180, 220), (140, 210, 110)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
