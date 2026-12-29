"""Doorframe — a 1950s Technicolor western: the dark inside of a homestead cabin framing a blinding desert of red buttes,
long years of riding, wind across the sage and a door that closes at the end. Dark 'Threshold' by default (cabin brown
around a bright doorway), light 'Butte' (sun-bleached sky over rust-red rock)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
RUST, SKYD, SAND, LOG, SAGE = (190, 84, 44), (150, 196, 224), (236, 206, 150), (58, 36, 22), (140, 156, 110)

THRESH = variant('Doorframe', 'threshold', 'Threshold (dark)', True,
    win=(34, 24, 18), view=(22, 15, 11), surf=(48, 34, 25), text=(244, 226, 196), muted=(170, 140, 110),
    accent=(236, 150, 80), selbg=(130, 66, 32), link=(240, 190, 120), visited=(200, 160, 180), pos=SAGE, neu=(230, 190, 90), neg=(230, 90, 60),
    line=(0, 0, 0), solid='#22170f', title_on=(248, 232, 204), title_off=(120, 96, 76), shadow=(0, 0, 0), band=(40, 27, 19), rock=RUST, sky=(236, 200, 150))
BUTTE = variant('Doorframe', 'butte', 'Butte (light)', False,
    win=(244, 232, 210), view=(250, 242, 228), surf=(232, 214, 186), text=(60, 32, 18), muted=(140, 100, 72),
    accent=RUST, selbg=(140, 60, 30), link=(160, 70, 30), visited=(110, 70, 100), pos=(100, 120, 70), neu=(180, 130, 30), neg=(180, 50, 30),
    line=(220, 196, 164), solid='#f2e4c8', title_on=(60, 32, 18), title_off=(176, 146, 118), shadow=(90, 40, 20), band=(206, 228, 240), rock=RUST, sky=SKYD)
V = (THRESH, BUTTE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

BUTTES = ((0, 4), (3, 9), (9, 9), (11, 6), (15, 6), (16, 3), (24, 3))   # one 24 px stretch of skyline: (x, height)
def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a low skyline of flat-topped buttes along the foot of the title band"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 2, 2, hexp(mix(P['rock'], (0, 0, 0), 0.25), a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        if base < x0 or base + 24 > x1: continue
        d = f'M{base:.2f},{yb - 2:.2f} ' + ' '.join(f'L{base + x:.2f},{yb - 2 - h:.2f}' for x, h in BUTTES) + f' L{base + 24:.2f},{yb - 2:.2f} Z'
        out.append(pth(d, fill=P['rock'], op=0.95 * a))
    return out

def btn(P, kind, st, bw, bh):
    """small square cabin windows in a log frame, a slice of bright sky in each; close glows sunset red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    sky = (238, 110, 70) if kind == 'close' else P['sky']
    if hov: sky = mix(sky, WHITE, 0.3)
    out = [rr(cx - 8.6, cy - 8.6, 17.2, 17.2, 1.2, LOG, op), rr(cx - 6.4, cy - 6.4, 12.8, 12.8, 0.5, sky, op),
           pth(f'M{cx - 6.4:.2f},{cy + 6.4:.2f} L{cx - 6.4:.2f},{cy + 2:.2f} L{cx - 3:.2f},{cy + 2:.2f} L{cx - 2:.2f},{cy + 4:.2f} L{cx + 3:.2f},{cy + 4:.2f} L{cx + 4:.2f},{cy + 1:.2f} L{cx + 6.4:.2f},{cy + 1:.2f} L{cx + 6.4:.2f},{cy + 6.4:.2f} Z', fill=RUST, op=op * 0.9),
           glyph(kind, cx, cy - 1.4, 2, LOG, op, 1.5)]
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [circ(x + w_ - 16, y + 12, 4.5, (250, 210, 120) if P['dark'] else (240, 170, 70), 0.9)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 4 if n == 'topleft' else 0; i1 = 4 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(LOG, 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(P['rock'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 4, 4), r=2, fill=hexp(P['rock'], 0.16), extra=pill_extra(side, hexp(P['rock']), 3, 0))
    return None

S = dict(name='Doorframe', slug='doorframe', default='threshold', aliases='dark=threshold light=butte', variants=V,
         widget=('org.kde.doorframe.porch', 'Porch', '120,100,460,440'),
         font=('Kameron', 700, 14, 'kameron', 'Kameron[wght].ttf'),
         wm_font='Kameron,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='The dark inside of a cabin framing a blinding desert of red buttes, wind across the sage and long years riding.',
         deco_desc='A title band with a low skyline of flat-topped buttes along its foot; cabin-window buttons with sky in each',
         lnf_desc='A 1950s Technicolor western: a cabin doorway framing red buttes under a hard blue sky.',
         geo=dict(title_edge=(5, 14), edges=(14, 22), bw=24, spacing=3, rtop=2, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='DOORFRAME', sub='the long ride home', style='bar', letter=8, weight='Font.Bold', size=64),
         icon_cols=[RUST, SKYD, SAND, LOG])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
