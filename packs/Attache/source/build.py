"""Attache — a survival-horror trip to a rural village, through its travelling salesman's case: oiled black-brown leather
with cream saddle stitching, brass latches and rivets, an inventory grid, oxblood and the sick orange of a village at dusk.
Dark 'Village' by default, light 'Dossier' (a manila case file)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BRASS, BRASS_D, OXBLOOD, STITCH, DUSK = (204, 160, 72), (122, 88, 30), (132, 34, 26), (226, 206, 160), (214, 110, 40)

VILLAGE = variant('Attache', 'village', 'Village (dark)', True,
    win=(32, 25, 21), view=(22, 17, 14), surf=(48, 38, 31), text=(238, 224, 198), muted=(170, 150, 122),
    accent=BRASS, selbg=OXBLOOD, link=(226, 182, 92), visited=(204, 132, 110), pos=(124, 190, 92), neu=(232, 190, 80), neg=(224, 72, 52),
    line=(0, 0, 0), solid='#2a1a10', title_on=(240, 222, 186), title_off=(130, 110, 92), shadow=(10, 4, 0),
    band=(54, 38, 28), hide=(70, 50, 36))
DOSSIER = variant('Attache', 'dossier', 'Dossier (light)', False,
    win=(232, 220, 192), view=(242, 234, 214), surf=(216, 202, 172), text=(46, 32, 22), muted=(120, 100, 76),
    accent=OXBLOOD, selbg=OXBLOOD, link=(130, 50, 30), visited=(100, 80, 30), pos=(70, 110, 40), neu=(160, 110, 20), neg=(170, 40, 30),
    line=(124, 96, 64), solid='#6e4a2a', title_on=(50, 34, 22), title_off=(140, 122, 96), shadow=(40, 20, 0),
    band=(214, 198, 164), hide=(196, 176, 136))
V = (VILLAGE, DOSSIER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def stitches(x0, x1, y, col, a, origin=0, step=6, dash=3.6):
    """saddle stitching: short dashes on a 6 px pitch (four to a 24 px tile)"""
    out = []
    k0 = int((x0 - origin) // step) * step + origin
    for x in range(int(k0), int(x1) + step, step):
        lo, hi = max(x0, x), min(x1, x + dash)
        if hi > lo: out.append(rect(lo, y, hi - lo, 1.4, hexp(col, a)))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the case lid: a darker hide welt along the foot with a row of saddle stitching above it"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.45
    origin = bx0 + bw if nn == 'topleft' else bx0
    return [band_rect(n, bx0, by0, bw, by0 + TT - 5, 5, hexp(P['hide'], a))] + stitches(x0, x1, by0 + TT - 9, STITCH if P['dark'] else OXBLOOD, 0.85 * a, origin)

def btn(P, kind, st, bw, bh):
    """brass hardware: round domed rivet-heads with a dark mark; close is an oxblood button in a brass ring"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        face = mix(OXBLOOD, WHITE, 0.2) if hov else OXBLOOD
        return ''.join([circ(cx, cy, 8.0, BRASS_D, op), circ(cx, cy, 6.8, BRASS, op), circ(cx, cy, 5.4, face, op),
                        glyph('close', cx, cy, 2.2, STITCH, op, 1.6)])
    face = mix(BRASS, WHITE, 0.25) if hov else BRASS
    return ''.join([circ(cx, cy + 0.8, 7.4, BRASS_D, op), circ(cx, cy, 7.0, face, op),
                    f'<ellipse cx="{cx - 2:.2f}" cy="{cy - 2.6:.2f}" rx="3" ry="1.8" style="fill:#fff4d0;fill-opacity:{op * 0.7:.2f}"/>',
                    glyph(kind, cx, cy, 2.6, (60, 36, 14), op, 1.7)])

def pop_ex(P, n, x, y, w_, h_):
    """stitching just inside the top and bottom of every popup, and a brass rivet in each top corner"""
    out = []
    col = STITCH if P['dark'] else OXBLOOD
    if n in ('top', 'topleft', 'topright', 'bottom', 'bottomleft', 'bottomright'):
        top = n.startswith('top')
        i0 = 14 if n.endswith('left') else 0; i1 = 14 if n.endswith('right') else 0
        origin = x + w_ if n.endswith('left') else x
        out += stitches(x + i0, x + w_ - i1, y + 6 if top else y + h_ - 8, col, 0.7, origin)
    if n == 'topleft': out += [circ(x + 9, y + 9, 3, BRASS_D), circ(x + 9, y + 9, 2.2, BRASS)]
    if n == 'topright': out += [circ(x + w_ - 9, y + 9, 3, BRASS_D), circ(x + w_ - 9, y + 9, 2.2, BRASS)]
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        return stitches(x + i0, x + w_ - i1, y + 3, STITCH if P['dark'] else OXBLOOD, 0.75, x + w_ if n == 'topleft' else x)
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(BRASS, 0.18 if P['dark'] else 0.25),
                    extra=pill_extra(side, hexp(BRASS if P['dark'] else OXBLOOD), 3, 4))
    return None

S = dict(name='Attache', slug='attache', default='village', aliases='dark=village light=dossier', variants=V,
         widget=('org.kde.attache.case', 'Case', '120,100,460,420'),
         font=('Eczar', 600, 15, 'eczar', 'Eczar[wght].ttf'),
         wm_font='Eczar,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Oiled leather with saddle stitching, brass latches, oxblood and a village at dusk.',
         deco_desc='A leather title band with saddle stitching over a darker welt; brass rivet buttons and an oxblood one to close',
         lnf_desc='A travelling salesman\'s case: oiled leather, saddle stitching, brass and oxblood.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=8, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=8, panel_r=6,
         splash=dict(title='attache', sub='latch the case', style='bar', letter=3, weight='Font.DemiBold', size=72),
         icon_cols=[BRASS, OXBLOOD, DUSK, (124, 190, 92)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
