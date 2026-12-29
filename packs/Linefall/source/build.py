"""Linefall — the falling-block puzzle that never ends: a completed row of bevelled blocks under every title, square block
buttons, and two moods from its history. Light 'Pocket' is the pea-green dot-matrix handheld screen in its four shades;
dark 'Square' is a constructivist poster, red and black and cream with a little gold."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
G0, G1, G2, G3 = (202, 214, 148), (156, 178, 84), (48, 98, 48), (15, 56, 15)   # the handheld's four shades
RED, GOLD, CREAM, INKR = (198, 30, 30), (226, 176, 70), (244, 232, 212), (20, 10, 10)

POCKET = variant('Linefall', 'pocket', 'Pocket (light)', False,
    win=(188, 202, 128), view=G0, surf=(170, 188, 106), text=G3, muted=G2,
    accent=G2, selbg=G2, link=G3, visited=(80, 70, 20), pos=(30, 96, 30), neu=(96, 86, 16), neg=(116, 46, 24),
    line=G3, solid='#306230', title_on=G3, title_off=(80, 110, 60), shadow=(15, 40, 15), band=G1,
    blk=G2, blk_hi=(110, 150, 70), blk_lo=G3,
    ansi=[((15, 56, 15), (48, 98, 48)), ((116, 46, 24), (140, 70, 40)), ((30, 96, 30), (48, 120, 48)), ((96, 86, 16), (120, 110, 30)),
          ((24, 70, 60), (40, 96, 80)), ((90, 50, 70), (116, 70, 90)), ((30, 90, 80), (50, 110, 96)), ((110, 140, 70), (202, 214, 148))])
SQUARE = variant('Linefall', 'square', 'Square (dark)', True,
    win=(28, 18, 18), view=(18, 12, 12), surf=(44, 28, 28), text=CREAM, muted=(184, 152, 132),
    accent=RED, selbg=(176, 26, 26), link=GOLD, visited=(232, 146, 124), pos=(134, 192, 112), neu=GOLD, neg=(242, 92, 80),
    line=(0, 0, 0), solid='#8c1414', title_on=CREAM, title_off=(150, 110, 100), shadow=(20, 0, 0), band=(150, 22, 22),
    blk=GOLD, blk_hi=(250, 214, 130), blk_lo=(140, 96, 30))
V = (POCKET, SQUARE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.55)

def block(x, y, s, P, a=1.0, col=None):
    """one bevelled block: a lit top-left edge, a shaded bottom-right, a face"""
    c, hi, lo = (col, mix(col, WHITE, 0.35), mix(col, (0, 0, 0), 0.4)) if col else (P['blk'], P['blk_hi'], P['blk_lo'])
    b = max(1.0, s * 0.18)
    return [rect(x, y, s, s, hexp(lo, a)), path(f'M{x:.2f},{y:.2f} L{x + s:.2f},{y:.2f} L{x + s - b:.2f},{y + b:.2f} L{x + b:.2f},{y + s - b:.2f} L{x:.2f},{y + s:.2f} Z', hexp(hi, a)),
            rect(x + b, y + b, s - 2 * b, s - 2 * b, hexp(c, a))]

def row(x0, x1, y, s, P, a=1.0, origin=0):
    """a completed row of blocks on an 8 px pitch (three to a 24 px tile), cut cleanly at the run's ends"""
    out = []
    k0 = int((x0 - origin) // 8) * 8 + origin
    for x in range(int(k0), int(x1), 8):
        if x >= x0 - 0.01 and x + s <= x1 + 0.01: out += block(x, y, s, P, a)
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.45
    origin = bx0 + bw if nn == 'topleft' else bx0
    return [band_rect(n, bx0, by0, bw, by0 + TT - 9, 9, hexp(P['blk_lo'], 0.25 * a))] + row(x0, x1, by0 + TT - 8, 7, P, a, origin)

def btn(P, kind, st, bw, bh):
    """square blocks with a mark: the close block is the red (cream) one"""
    hov, prs, dim, op = bstate(st)
    s = 16; x, y = (bw - s) / 2, (bh - s) / 2 - 2 + (1 if prs else 0)
    col = None
    if kind == 'close': col = RED if not P['dark'] else CREAM
    if hov: col = mix(col or P['blk'], WHITE, 0.25)
    mark = CREAM if (kind == 'close' and not P['dark']) else (G0 if not P['dark'] else INKR)
    if kind == 'close' and P['dark']: mark = RED
    return ''.join(block(x, y, s, P, op, col)) + glyph(kind, bw / 2, y + s / 2, 3.0, mark, op, 1.8)

def pop_ex(P, n, x, y, w_, h_):
    """a completed row of blocks along the foot of every popup"""
    if n not in ('bottom', 'bottomleft', 'bottomright'): return []
    i0 = 14 if n == 'bottomleft' else 0; i1 = 14 if n == 'bottomright' else 0
    origin = x + w_ if n == 'bottomleft' else x
    return row(x + i0, x + w_ - i1, y + h_ - 12, 7, P, 1, origin)

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 2, hexp(P['blk'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=0, fill=hexp(P['blk'], 0.22 if P['dark'] else 0.3),
                    extra=pill_extra(side, hexp(P['blk_lo'] if not P['dark'] else P['blk']), 3, 4))
    if name == 'hover':
        return dict(borders=task_borders(side, 10, 10), r=0, fill=hexp(P['blk'], 0.12 if P['dark'] else 0.18))
    return None

S = dict(name='Linefall', slug='linefall', default='pocket', aliases='light=pocket dark=square', variants=V,
         widget=('org.kde.linefall.well', 'Well', '120,100,440,440'),
         font=('Ruslan Display', 400, 13, 'ruslan', 'RuslanDisplay-Regular.ttf'),
         wm_font='Ruslan Display,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A completed row of bevelled blocks, pea-green dot-matrix or constructivist red.',
         deco_desc='A title band standing on a completed row of bevelled blocks; square block buttons',
         lnf_desc='The falling-block puzzle that never ends: pea-green dot-matrix or constructivist red.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=0, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0, lw=2,
         splash=dict(title='linefall', sub='', style='blocks', letter=4, weight='Font.Normal', size=66),
         icon_cols=[G2, RED, GOLD, G3])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
