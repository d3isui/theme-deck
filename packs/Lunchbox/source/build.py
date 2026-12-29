"""Lunchbox — the little cube with a carrying handle: deep indigo plastic, a spice-orange accent, a big green button with
a small red one beside it and two grey kidney-shaped keys. Dark 'Indigo' by default, light 'Platinum' on indigo."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INDIGO, INDIGO_D, SPICE, BIGA, SMALLB, KIDNEY = (76, 63, 145), (46, 37, 96), (243, 146, 0), (63, 180, 91), (226, 59, 59), (172, 172, 182)

INDIGOV = variant('Lunchbox', 'indigo', 'Indigo (dark)', True,
    win=(44, 38, 86), view=(34, 29, 68), surf=(58, 51, 106), text=(240, 238, 252), muted=(170, 164, 206),
    accent=(246, 160, 40), selbg=(120, 100, 210), link=(190, 180, 255), visited=(255, 190, 120), pos=(110, 210, 120), neu=(246, 200, 70),
    neg=(240, 100, 100), line=(20, 16, 44), solid='#3f3478', title_on=(244, 242, 255), title_off=(140, 134, 186), shadow=(10, 6, 30),
    band=(62, 54, 118), lip=INDIGO_D)
PLATINUM = variant('Lunchbox', 'platinum', 'Platinum (light)', False,
    win=(222, 223, 228), view=(238, 239, 242), surf=(206, 207, 214), text=(34, 30, 60), muted=(104, 100, 130),
    accent=INDIGO, selbg=INDIGO, link=INDIGO, visited=(180, 90, 0), pos=(40, 140, 70), neu=(170, 120, 0), neg=(200, 50, 50),
    line=(126, 124, 140), solid='#4c3f91', title_on=(36, 30, 66), title_off=(140, 138, 154), shadow=(30, 20, 70),
    band=(212, 213, 220), lip=INDIGO)
V = (INDIGOV, PLATINUM)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a deep indigo lip along the foot of the band with a spice-orange seam"""
    nn, mx, x0, x1 = span(n, bx0, bw, 12)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.45
    return [band_rect(n, bx0, by0, bw, by0 + TT - 5, 5, hexp(P['lip'], a)), band_rect(n, bx0, by0, bw, by0 + TT - 5, 1.2, hexp(SPICE, a))]

def kidney(cx, cy, s, col, op):
    """a bean-shaped key, curled the way it wraps round the big button"""
    d = (f'M{cx - 8 * s:.2f},{cy + 2 * s:.2f} C{cx - 9 * s:.2f},{cy - 6 * s:.2f} {cx + 6 * s:.2f},{cy - 8 * s:.2f} {cx + 8 * s:.2f},{cy - 2 * s:.2f} '
         f'C{cx + 9 * s:.2f},{cy + 2 * s:.2f} {cx + 5 * s:.2f},{cy + 3 * s:.2f} {cx + 3 * s:.2f},{cy + 1 * s:.2f} '
         f'C{cx + 1 * s:.2f},{cy - 1 * s:.2f} {cx - 3 * s:.2f},{cy:.2f} {cx - 4 * s:.2f},{cy + 4 * s:.2f} C{cx - 5 * s:.2f},{cy + 7 * s:.2f} {cx - 8 * s:.2f},{cy + 6 * s:.2f} {cx - 8 * s:.2f},{cy + 2 * s:.2f} Z')
    return pth(d, fill=col, op=op)

def btn(P, kind, st, bw, bh):
    """the pad's face: the big green button to maximise, the small red one to close, a grey kidney to minimise"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind in ('maximize', 'restore'):
        col = mix(BIGA, WHITE, 0.2) if hov else BIGA
        return circ(cx, cy + 0.8, 8.4, mix(BIGA, (0, 0, 0), 0.4), op) + circ(cx, cy, 8.2, col, op) + glyph(kind, cx, cy, 2.8, WHITE, op, 1.8)
    if kind == 'close':
        col = mix(SMALLB, WHITE, 0.2) if hov else SMALLB
        return circ(cx, cy + 0.8, 6.4, mix(SMALLB, (0, 0, 0), 0.4), op) + circ(cx, cy, 6.2, col, op) + glyph(kind, cx, cy, 2.3, WHITE, op, 1.7)
    col = mix(KIDNEY, WHITE, 0.25) if hov else KIDNEY
    return kidney(cx, cy + 1, 1.0, mix(KIDNEY, (0, 0, 0), 0.35), op) + kidney(cx, cy, 1.0, col, op) + glyph(kind, cx - 0.5, cy - 4.4, 2.2, (36, 30, 70), op, 1.9)

def pop_ex(P, n, x, y, w_, h_):
    """a carrying handle on the top-right of popups, and a spice-orange seam along their foot"""
    out = []
    if n == 'topright':
        out.append(pth(f'M{x + w_ - 30:.2f},{y + 10:.2f} L{x + w_ - 30:.2f},{y + 6:.2f} Q{x + w_ - 30:.2f},{y + 2:.2f} {x + w_ - 26:.2f},{y + 2:.2f} '
                       f'L{x + w_ - 16:.2f},{y + 2:.2f} Q{x + w_ - 12:.2f},{y + 2:.2f} {x + w_ - 12:.2f},{y + 6:.2f} L{x + w_ - 12:.2f},{y + 10:.2f}',
                       stroke=P['lip'] if P['dark'] else INDIGO, sw=2.4))
    if n in ('bottom', 'bottomleft', 'bottomright'):
        i0 = 14 if n == 'bottomleft' else 0; i1 = 14 if n == 'bottomright' else 0
        out.append(rect(x + i0, y + h_ - 6, w_ - i0 - i1, 1.6, hexp(SPICE, 0.9)))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.4, hexp(SPICE, 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(SPICE, 0.18),
                    extra=pill_extra(side, hexp(SPICE), 3, 4))
    return None

S = dict(name='Lunchbox', slug='lunchbox', default='indigo', aliases='dark=indigo light=platinum', variants=V,
         widget=('org.kde.lunchbox.face', 'Face', '120,100,440,420'),
         font=('Baloo 2', 700, 16, 'baloo2', 'Baloo2[wght].ttf'),
         wm_font='Baloo 2,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Deep indigo plastic with a spice-orange seam, a big green button and grey kidney keys.',
         deco_desc='An indigo title band on a deep lip with a spice-orange seam; a big green key, a small red one and a grey kidney',
         lnf_desc='The little cube with the carrying handle: deep indigo and a spice-orange seam.',
         geo=dict(title_edge=(5, 10), edges=(16, 24), bw=22, spacing=4, rtop=12, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=12, panel_r=14,
         splash=dict(title='lunchbox', sub='', style='dots', letter=1, weight='Font.Bold', size=80),
         icon_cols=[INDIGO, SPICE, BIGA, SMALLB])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
