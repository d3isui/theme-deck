"""Intertitle — a late-1920s silent picture: a black card with a thin ornamental frame and lettering between the scenes,
silvery nitrate flicker, a moonlit marsh, a trolley into a dazzling city and a fairground at night. Dark 'Nitrate' by default
(silver on black), light 'Daybreak' (warm amber tint of an early-morning reel)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SILVER, PEARL, AMBER, SEPIA, INKI = (196, 196, 190), (236, 234, 226), (222, 168, 92), (120, 86, 52), (20, 18, 16)

NITRATE = variant('Intertitle', 'nitrate', 'Nitrate (dark)', True,
    win=(22, 21, 20), view=(12, 12, 11), surf=(34, 33, 31), text=(232, 230, 222), muted=(146, 144, 136),
    accent=SILVER, selbg=(84, 82, 78), link=(210, 206, 190), visited=(196, 170, 140), pos=(170, 200, 160), neu=(220, 196, 130), neg=(220, 110, 96),
    line=(0, 0, 0), solid='#141312', title_on=PEARL, title_off=(96, 94, 90), shadow=(0, 0, 0), band=(14, 14, 13), frame=SILVER)
DAYB = variant('Intertitle', 'daybreak', 'Daybreak (light)', False,
    win=(240, 226, 200), view=(248, 238, 218), surf=(228, 210, 178), text=(54, 36, 20), muted=(130, 100, 70),
    accent=(170, 100, 40), selbg=(110, 70, 36), link=(150, 80, 30), visited=(120, 70, 90), pos=(90, 120, 60), neu=(180, 130, 30), neg=(170, 60, 40),
    line=(214, 192, 156), solid='#ecdcbc', title_on=(54, 36, 20), title_off=(170, 146, 116), shadow=(80, 50, 20), band=(232, 214, 182), frame=SEPIA)
V = (NITRATE, DAYB)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the intertitle card's frame: a double hairline under the band with a small diamond and dots every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT
    col = P['frame']
    out = [band_rect(n, bx0, by0, bw, yb - 6, 0.8, hexp(col, 0.8 * a)), band_rect(n, bx0, by0, bw, yb - 3, 0.8, hexp(col, 0.8 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        cx = base + 12
        if cx - 7 < x0 or cx + 7 > x1: continue
        out.append(pth(f'M{cx - 3:.2f},{yb - 4.6:.2f} L{cx:.2f},{yb - 7.6:.2f} L{cx + 3:.2f},{yb - 4.6:.2f} L{cx:.2f},{yb - 1.6:.2f} Z', fill=P['band'], op=1, stroke=col, sw=0.8, sop=a))
        out.append(circ(cx - 6, yb - 4.6, 0.8, col, a)); out.append(circ(cx + 6, yb - 4.6, 0.8, col, a))
    return out

def btn(P, kind, st, bw, bh):
    """small framed cards with clipped corners, like the corners of a title card; close has a deeper tint"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    col = P['frame']
    fill = P['band'] if kind != 'close' else ((90, 40, 30) if P['dark'] else (200, 140, 100))
    if hov: fill = mix(fill, col, 0.35)
    c = 2.6
    d = f'M{cx - 8 + c:.2f},{cy - 8:.2f} L{cx + 8 - c:.2f},{cy - 8:.2f} L{cx + 8:.2f},{cy - 8 + c:.2f} L{cx + 8:.2f},{cy + 8 - c:.2f} L{cx + 8 - c:.2f},{cy + 8:.2f} L{cx - 8 + c:.2f},{cy + 8:.2f} L{cx - 8:.2f},{cy + 8 - c:.2f} L{cx - 8:.2f},{cy - 8 + c:.2f} Z'
    return pth(d, fill=fill, op=op, stroke=col, sw=1, sop=op) + rr(cx - 6, cy - 6, 12, 12, 0, None, op, stroke=col, sw=0.5, sop=op * 0.6) + glyph(kind, cx, cy, 2.4, PEARL if P['dark'] else INKI, op, 1.3)

def pop_ex(P, n, x, y, w_, h_):
    """a thin inset frame line just inside every popup"""
    if n == 'top': return [rect(x, y + 5, w_, 0.6, hexp(P['frame'], 0.6))]
    if n == 'bottom': return [rect(x, y + h_ - 6, w_, 0.6, hexp(P['frame'], 0.6))]
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 4 if n == 'topleft' else 0; i1 = 4 if n == 'topright' else 0
        return [rect(x + i0, y + 2, w_ - i0 - i1, 0.8, hexp(P['frame'], 0.9)), rect(x + i0, y + 4.5, w_ - i0 - i1, 0.8, hexp(P['frame'], 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 4, 4), r=1, fill=hexp(P['frame'], 0.16), extra=pill_extra(side, hexp(P['frame']), 2, 0))
    return None

S = dict(name='Intertitle', slug='intertitle', default='nitrate', aliases='dark=nitrate light=daybreak', variants=V,
         widget=('org.kde.intertitle.reel', 'Reel', '120,100,460,420'),
         font=('Della Respira', 400, 15, 'dellarespira', 'DellaRespira-Regular.ttf'),
         wm_font='Della Respira,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A late-1920s silent picture: black title cards in thin ornamental frames, nitrate flicker and a city of lights.',
         deco_desc='A title band edged like an intertitle card, a double hairline with a diamond every 24 px; clipped-corner card buttons',
         lnf_desc='A silent picture from the late 1920s: title cards, silver flicker, a moonlit marsh and a dazzling city.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=1, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='Intertitle', sub='and then, the morning', style='dots', letter=4, weight='Font.Normal', size=66),
         icon_cols=[SILVER, PEARL, AMBER, SEPIA])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
