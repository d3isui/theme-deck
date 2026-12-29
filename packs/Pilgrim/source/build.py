"""Pilgrim — a wordless walk across a glowing desert toward a mountain with a beam of light at its peak: warm sand and
gold, a long red scarf that lifts you when it glows, ancient glyphs, and the deep blue cold of the final climb.
Light 'Dune' by default, dark 'Ascent' (the snow-blue night near the summit)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SAND, GOLDL, SCARF, ROBE, SNOWB, GLOW = (236, 196, 140), (246, 210, 110), (176, 36, 40), (120, 30, 34), (40, 60, 110), (255, 236, 170)

DUNE = variant('Pilgrim', 'dune', 'Dune (light)', False,
    win=(244, 228, 200), view=(250, 240, 220), surf=(234, 214, 180), text=(60, 34, 24), muted=(140, 106, 80),
    accent=SCARF, selbg=(170, 60, 40), link=(150, 70, 30), visited=(120, 50, 70), pos=(110, 120, 50), neu=(200, 140, 30), neg=SCARF,
    line=(210, 184, 146), solid='#e2b47c', title_on=(60, 34, 24), title_off=(176, 150, 122), shadow=(110, 60, 20), band=(240, 220, 186), cloth=SCARF)
ASCENT = variant('Pilgrim', 'ascent', 'Ascent (dark)', True,
    win=(20, 26, 48), view=(12, 16, 32), surf=(30, 38, 66), text=(232, 236, 248), muted=(146, 156, 196),
    accent=GOLDL, selbg=(140, 40, 44), link=(170, 200, 250), visited=(240, 170, 170), pos=(150, 210, 170), neu=GOLDL, neg=(240, 90, 80),
    line=(0, 0, 0), solid='#1a2242', title_on=(250, 240, 214), title_off=(110, 118, 150), shadow=(0, 0, 14), band=(26, 33, 60), cloth=(200, 50, 52))
V = (DUNE, ASCENT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a long red scarf rippling along the foot, with a gold glyph mark woven in every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 5
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    out = []
    for base in range(int(k0), int(x1) + 24, 24):
        l, r = max(x0, base), min(x1, base + 24)
        if r - l < 0.5: continue
        def yy(x): return y + 1.2 * math.sin((x - origin) / 24 * 2 * math.pi)
        m1 = (l + r) / 2
        out.append(pth(f'M{l:.2f},{yy(l) - 2:.2f} Q{m1:.2f},{yy(m1) - 2.6:.2f} {r:.2f},{yy(r) - 2:.2f} L{r:.2f},{yy(r) + 2:.2f} Q{m1:.2f},{yy(m1) + 1.4:.2f} {l:.2f},{yy(l) + 2:.2f} Z', fill=P['cloth'], op=0.92 * a))
        gx = base + 12
        if x0 <= gx - 2 and gx + 2 <= x1:
            out.append(pth(f'M{gx - 1.6:.2f},{yy(gx) - 0.8:.2f} L{gx:.2f},{yy(gx) - 1.8:.2f} L{gx + 1.6:.2f},{yy(gx) - 0.8:.2f} M{gx:.2f},{yy(gx) - 1.8:.2f} L{gx:.2f},{yy(gx) + 1.4:.2f}', stroke=GOLDL, sw=0.8, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """glowing glyph circles: a gold ring with a soft light inside that brightens when you point at it; close glows red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = P['cloth'] if kind == 'close' else (GOLDL if P['dark'] else (200, 140, 50))
    out = []
    if hov or prs: out.append(circ(cx, cy, 10, GLOW, op * 0.5))
    out += [circ(cx, cy, 7.4, col, op * (0.3 if not hov else 0.5)), f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="7.4" style="fill:none;stroke:{hx(col)};stroke-width:1.4;stroke-opacity:{op:.2f}"/>']
    out.append(glyph(kind, cx, cy, 2.0, P['title_on'], op, 1.5))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a faint dune line across the foot of popups"""
    if n != 'bottom' or w_ < 30: return []
    return [pth(f'M{x:.2f},{y + h_ - 4:.2f} Q{x + w_ * 0.35:.2f},{y + h_ - 12:.2f} {x + w_ * 0.6:.2f},{y + h_ - 6:.2f} T{x + w_:.2f},{y + h_ - 8:.2f}', stroke=P['cloth'], sw=1, sop=0.3)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(P['cloth'], 0.85)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(GOLDL, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(GLOW, 0.22), extra=pill_extra(side, hexp(P['cloth']), 3, 3))
    return None

S = dict(name='Pilgrim', slug='pilgrim', default='dune', aliases='light=dune dark=ascent', variants=V,
         widget=('org.kde.pilgrim.dunes', 'Dunes', '120,100,460,420'),
         font=('Gilda Display', 400, 15, 'gildadisplay', 'GildaDisplay-Regular.ttf'),
         wm_font='Gilda Display,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Warm sand and gold, a long red scarf, ancient glyphs and the deep blue cold of the summit.',
         deco_desc='A sand title band with a red scarf rippling along its foot, a gold glyph woven in every 24 px; glowing glyph-ring buttons',
         lnf_desc='A wordless walk across a glowing desert toward a mountain with a beam of light at its peak.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=5, rtop=10, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=10, panel_r=10,
         splash=dict(title='pilgrim', sub='toward the light', style='dots', letter=12, weight='Font.Normal', size=64),
         icon_cols=[SCARF, GOLDL, SAND, SNOWB])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
