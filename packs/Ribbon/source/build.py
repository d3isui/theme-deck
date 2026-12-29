"""Ribbon — the glossy black console of the late two-thousands and its flowing ribbon menu: piano-black gloss, a chrome
edge, a cross bar of categories and a slow white ribbon over deep blue. Dark 'Piano' by default, light 'Ceramic'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CHROME, XMB = (196, 200, 208), (11, 31, 74)

PIANO = variant('Ribbon', 'piano', 'Piano (dark)', True,
    win=(20, 20, 24), view=(12, 12, 15), surf=(34, 34, 40), text=(238, 240, 246), muted=(150, 154, 166),
    accent=(130, 170, 250), selbg=(52, 86, 170), link=(140, 180, 255), visited=(200, 170, 250), pos=(120, 210, 150), neu=(236, 200, 100),
    neg=(240, 100, 100), line=(0, 0, 0), solid='#0b1f4a', title_on=(240, 242, 248), title_off=(110, 114, 126), shadow=(0, 6, 30),
    band=(18, 18, 22), gloss=(255, 255, 255), wave=(255, 255, 255))
CERAMIC = variant('Ribbon', 'ceramic', 'Ceramic (light)', False,
    win=(240, 241, 244), view=(250, 250, 252), surf=(226, 228, 232), text=(28, 30, 36), muted=(112, 116, 126),
    accent=(52, 86, 170), selbg=(52, 86, 170), link=(52, 86, 170), visited=(120, 60, 160), pos=(30, 130, 70), neu=(170, 120, 0),
    neg=(200, 50, 50), line=(170, 172, 178), solid='#3f6fb8', title_on=(30, 32, 40), title_off=(140, 144, 152), shadow=(20, 40, 90),
    band=(236, 237, 240), gloss=(255, 255, 255), wave=(52, 86, 170))
V = (PIANO, CERAMIC)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """piano gloss: a soft sheen on the upper half and a chrome line along the top edge"""
    nn, mx, x0, x1 = span(n, bx0, bw, 10)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.5
    out = [band_rect(n, bx0, by0, bw, by0 + 1, 1, hexp(CHROME, 0.8 * a))]
    if P['dark']: out.append(band_rect(n, bx0, by0, bw, by0 + 2, TT * 0.42, hexp(P['gloss'], 0.05 * a)))
    else: out.append(band_rect(n, bx0, by0, bw, by0 + TT - 1, 1, hexp(CHROME, a)))
    return out

def btn(P, kind, st, bw, bh):
    """thin chrome rings with a fine mark; hovering lights them up"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    ring = CHROME if P['dark'] else (120, 124, 134)
    out = []
    if hov or prs:
        out.append(circ(cx, cy, 8.6, (255, 255, 255) if P['dark'] else (52, 86, 170), op * 0.16))
        ring = WHITE if P['dark'] else (52, 86, 170)
    out += [circ(cx, cy, 7.2, None, 1, stroke=ring, sw=1.3, sop=op), glyph(kind, cx, cy, 2.6, ring, op, 1.3)]
    return ''.join(out)

def ribbon_path(x0, x1, ymid, amp, period, phase=0):
    pts = []
    xx = x0
    while xx <= x1 + 0.01:
        pts.append((xx, ymid + amp * math.sin(2 * math.pi * (xx + phase) / period)))
        xx += 2
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts)

def pop_ex(P, n, x, y, w_, h_):
    """a thin flowing ribbon across the foot of every popup (one period per 24 px tile, so it runs on seamlessly)"""
    if n not in ('bottom', 'bottomleft', 'bottomright'): return []
    i0 = 14 if n == 'bottomleft' else 0; i1 = 14 if n == 'bottomright' else 0
    origin = x + w_ if n == 'bottomleft' else x
    out = []
    for k, (amp, op, sw) in enumerate(((2.4, 0.55, 1.2), (1.6, 0.3, 1.0))):
        out.append(pth(ribbon_path(x + i0, x + w_ - i1, y + h_ - 9 + k * 2.2, amp, 24, -origin + k * 6), stroke=P['wave'], sw=sw, sop=op))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        return [rect(x + i0, y + 1.2, w_ - i0 - i1, 1, hexp(CHROME, 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=6, fill=hexp((255, 255, 255) if P['dark'] else (52, 86, 170), 0.1),
                    extra=pill_extra(side, hexp(WHITE if P['dark'] else (52, 86, 170)), 2, 4))
    return None

S = dict(name='Ribbon', slug='ribbon', default='piano', aliases='dark=piano light=ceramic', variants=V,
         widget=('org.kde.ribbon.wave', 'Wave', '120,100,460,380'),
         font=('Comfortaa', 600, 14, 'comfortaa', 'Comfortaa[wght].ttf'),
         wm_font='Comfortaa,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Piano-black gloss with a chrome edge and a slow white ribbon over deep blue.',
         deco_desc='A piano-black title band with a chrome edge and a soft sheen; thin chrome ring buttons',
         lnf_desc='Piano-black gloss, chrome and a slow flowing ribbon over deep blue.',
         geo=dict(title_edge=(5, 9), edges=(16, 24), bw=22, spacing=6, rtop=10, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=10, panel_r=8,
         splash=dict(title='ribbon', sub='', style='bar', letter=3, weight='Font.Light', size=64),
         icon_cols=[(52, 86, 170), CHROME, (200, 60, 60), (60, 160, 110)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
