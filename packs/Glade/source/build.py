"""Glade — a young hero's first journey out of the forest, in the early days of 3D: forest green and old gold, heart
containers and a magic meter, a gold-framed pause screen over deep blue night, a sun that rises over the field and a moon
that follows it. Dark 'Temple' by default, light 'Field'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
FOREST, FOREST_D, GOLD, GOLD_D, HEART, GEM = (40, 120, 70), (20, 70, 40), (214, 170, 60), (140, 100, 24), (226, 52, 52), (60, 200, 110)

TEMPLE = variant('Glade', 'temple', 'Temple (dark)', True,
    win=(22, 26, 34), view=(14, 17, 24), surf=(34, 40, 52), text=(236, 232, 214), muted=(160, 160, 150),
    accent=GOLD, selbg=FOREST, link=(230, 190, 90), visited=(170, 200, 240), pos=(120, 210, 110), neu=(240, 200, 80), neg=(232, 70, 60),
    line=(0, 0, 0), solid='#12301e', title_on=(244, 226, 170), title_off=(120, 120, 110), shadow=(0, 10, 4), band=(22, 54, 36))
FIELD = variant('Glade', 'field', 'Field (light)', False,
    win=(232, 232, 206), view=(244, 242, 224), surf=(214, 214, 182), text=(32, 44, 28), muted=(100, 110, 86),
    accent=(46, 120, 64), selbg=(46, 120, 64), link=(40, 100, 60), visited=(150, 100, 20), pos=(40, 130, 50), neu=(170, 120, 20), neg=(180, 50, 40),
    line=(130, 140, 100), solid='#3e7a3a', title_on=(30, 46, 28), title_off=(140, 146, 120), shadow=(20, 40, 10), band=(220, 224, 186))
V = (TEMPLE, FIELD)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the pause screen's gold frame: a double gold rule along the foot of the band"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    g = GOLD if P['dark'] else GOLD_D
    return [band_rect(n, bx0, by0, bw, by0 + TT - 6, 1.4, hexp(g, a)), band_rect(n, bx0, by0, bw, by0 + TT - 3, 2.2, hexp(g, a))]

def heart(cx, cy, s, col, op, edge):
    d = (f'M{cx:.2f},{cy + s * 0.9:.2f} C{cx - s * 1.4:.2f},{cy:.2f} {cx - s * 0.9:.2f},{cy - s * 1.0:.2f} {cx:.2f},{cy - s * 0.35:.2f} '
         f'C{cx + s * 0.9:.2f},{cy - s * 1.0:.2f} {cx + s * 1.4:.2f},{cy:.2f} {cx:.2f},{cy + s * 0.9:.2f} Z')
    return pth(d, fill=col, op=op, stroke=edge, sw=1.2, sop=op)

def diamond(cx, cy, w_, h_, col, op, edge):
    return pth(f'M{cx:.2f},{cy - h_:.2f} L{cx + w_:.2f},{cy:.2f} L{cx:.2f},{cy + h_:.2f} L{cx - w_:.2f},{cy:.2f} Z', fill=col, op=op, stroke=edge, sw=1.2, sop=op)

def btn(P, kind, st, bw, bh):
    """close is a heart; minimise and maximise are cut green gems"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        col = mix(HEART, WHITE, 0.25) if hov else HEART
        return heart(cx, cy, 7.2, col, op, (90, 10, 10)) + glyph('close', cx, cy - 0.5, 2.0, WHITE, op, 1.5)
    col = mix(GEM, WHITE, 0.3) if hov else GEM
    return (diamond(cx, cy, 6.4, 8.4, col, op, FOREST_D) + diamond(cx, cy - 1.6, 3.2, 4.2, mix(col, WHITE, 0.4), op * 0.8, None)
            + glyph(kind, cx, cy + 0.6, 2.2, (10, 50, 24), op, 1.6))

def pop_ex(P, n, x, y, w_, h_):
    """popups get the gold double frame just inside their edge, with a gold stud in each corner"""
    g = GOLD if P['dark'] else GOLD_D
    out = []
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        out.append(rect(x + i0, y + 5, w_ - i0 - i1, 1.2, hexp(g, 0.9)))
    if n in ('bottom', 'bottomleft', 'bottomright'):
        i0 = 10 if n == 'bottomleft' else 0; i1 = 10 if n == 'bottomright' else 0
        out.append(rect(x + i0, y + h_ - 6, w_ - i0 - i1, 1.2, hexp(g, 0.9)))
    if n in ('topleft', 'topright', 'bottomleft', 'bottomright'):
        cx = x + (8 if n.endswith('left') else w_ - 8); cy = y + (8 if n.startswith('top') else h_ - 8)
        out += [diamond(cx, cy, 3, 3, g, 1, None)]
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.4, hexp(GOLD if P['dark'] else GOLD_D, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=6, fill=hexp(GOLD, 0.16), extra=pill_extra(side, hexp(GOLD if P['dark'] else FOREST), 3, 4))
    return None

S = dict(name='Glade', slug='glade', default='temple', aliases='dark=temple light=field', variants=V,
         widget=('org.kde.glade.hearts', 'Hearts', '120,100,460,400'),
         font=('Uncial Antiqua', 400, 14, 'uncial', 'UncialAntiqua-Regular.ttf'),
         wm_font='Uncial Antiqua,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Forest green and old gold, heart containers, cut green gems and a gold-framed pause screen.',
         deco_desc='A forest-green (pale field) title band over a gold double rule; a heart to close and cut green gems',
         lnf_desc='A young hero\'s first journey out of the forest: forest green, old gold, hearts and gems.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=8, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=8, panel_r=8,
         splash=dict(title='glade', sub='out of the forest', style='dots', letter=3, weight='Font.Normal', size=80),
         icon_cols=[FOREST, GOLD, HEART, GEM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
