"""Dreamfold — a crew of thieves who break into a man's dreams, three levels deep, to plant one idea: steel-blue rain, a
city that folds up over itself, impossible staircases, a hotel corridor that turns on its side, a van falling in slow
motion, and a small spinning top that may or may not stop. Dark 'Limbo' by default, light 'Café' (warm street-side beige)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
STEELD, RAIND, BRASSD, CAFE, TOPR, SNOWD = (70, 86, 104), (140, 160, 180), (190, 160, 100), (220, 200, 170), (180, 60, 40), (230, 236, 240)

LIMBO = variant('Dreamfold', 'limbo', 'Limbo (dark)', True,
    win=(20, 24, 30), view=(12, 14, 18), surf=(32, 38, 46), text=(218, 226, 234), muted=(126, 138, 152),
    accent=(160, 190, 220), selbg=(50, 66, 86), link=(160, 200, 230), visited=(210, 170, 130), pos=(140, 190, 150), neu=BRASSD, neg=(220, 90, 70),
    line=(0, 0, 0), solid='#161a20', title_on=(228, 234, 240), title_off=(98, 108, 120), shadow=(0, 0, 4), band=(28, 33, 41), step=STEELD)
CAFEV = variant('Dreamfold', 'cafe', 'Café (light)', False,
    win=(238, 232, 220), view=(248, 244, 236), surf=(226, 218, 200), text=(34, 32, 30), muted=(112, 106, 96),
    accent=(60, 90, 120), selbg=(70, 80, 96), link=(50, 80, 120), visited=(130, 80, 50), pos=(70, 110, 60), neu=(170, 120, 40), neg=TOPR,
    line=(198, 190, 172), solid='#b8a88c', title_on=(34, 32, 30), title_off=(160, 154, 142), shadow=(30, 30, 30), band=(230, 222, 206), step=(150, 140, 120))
V = (LIMBO, CAFEV)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """an impossible staircase along the foot: four steps rising over 24 px, then dropping back to the start"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    out = []
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 6 > x1: continue
        i = int(round((t - origin) / 6)) % 4
        h = 2 + i * 2
        out.append(rect(t, yb - h, 6, h, hexp(P['step'], (0.6 + 0.1 * i) * a)))
        out.append(rect(t, yb - h, 6, 0.8, hexp(mix(P['step'], WHITE, 0.4), a)))
    return out

def btn(P, kind, st, bw, bh):
    """small spinning tops in brass; the close top is red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = TOPR if kind == 'close' else BRASSD
    if hov: col = mix(col, WHITE, 0.3)
    top = f'M{cx:.2f},{cy + 8.6:.2f} L{cx - 7.6:.2f},{cy:.2f} Q{cx - 7.6:.2f},{cy - 4.6:.2f} {cx:.2f},{cy - 5:.2f} Q{cx + 7.6:.2f},{cy - 4.6:.2f} {cx + 7.6:.2f},{cy:.2f} Z'
    return (pth(top, fill=col, op=op) + rect(cx - 0.8, cy - 9, 1.6, 4.4, hexp(mix(col, (0, 0, 0), 0.4), op))
            + f'<ellipse cx="{cx:.2f}" cy="{cy - 1.6:.2f}" rx="7" ry="1.4" style="fill:#ffffff;fill-opacity:{op * 0.3:.2f}"/>' + glyph(kind, cx, cy + 0.6, 1.5, (255, 250, 240), op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    """the edge of a folding street, tilting up at the top-right of popups"""
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 30:.2f},{y + 4:.2f} L{x + w_ - 4:.2f},{y + 4:.2f} L{x + w_ - 4:.2f},{y + 26:.2f}', stroke=P['step'], sw=1.2, sop=0.6),
            pth(f'M{x + w_ - 24:.2f},{y + 8:.2f} L{x + w_ - 8:.2f},{y + 8:.2f} L{x + w_ - 8:.2f},{y + 20:.2f}', stroke=P['step'], sw=0.8, sop=0.4)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(P['step'], 0.9)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(BRASSD, 0.7))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=2, fill=hexp(RAIND, 0.16), extra=pill_extra(side, hexp(BRASSD), 3, 1))
    return None

S = dict(name='Dreamfold', slug='dreamfold', default='limbo', aliases='dark=limbo light=cafe', variants=V,
         widget=('org.kde.dreamfold.layers', 'Layers', '120,100,460,440'),
         font=('Manrope', 600, 14, 'manrope', 'Manrope[wght].ttf'),
         wm_font='Manrope,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Steel-blue rain, a folding city, impossible staircases and a small brass spinning top.',
         deco_desc='A steel title band over an impossible staircase that climbs and drops every 24 px; brass spinning-top buttons, the close one red',
         lnf_desc='Thieves who break into dreams three levels deep: a folding city, impossible stairs and a spinning top.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='dreamfold', sub='going deeper', style='bar', letter=12, weight='Font.DemiBold', size=62),
         icon_cols=[STEELD, BRASSD, TOPR, RAIND])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
