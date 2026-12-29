"""Gelworks — the forgotten lower levels of a test facility, built in the fifties and seventies and now overgrown: cream
enamel and mustard, walnut veneer, round sans signage, vines pushing through, and three experimental gels — bouncy blue,
speedy orange and paintable white — dripping from rusty pipes. Light 'Vintage' by default, dark 'Underground'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GBLUE, GORANGE, GWHITE, MUSTARD, WALNUT, VINE = (40, 130, 230), (250, 130, 30), (240, 240, 236), (214, 168, 50), (110, 70, 40), (90, 130, 60)

VINT = variant('Gelworks', 'vintage', 'Vintage (light)', False,
    win=(240, 232, 212), view=(248, 244, 230), surf=(228, 218, 192), text=(52, 36, 24), muted=(128, 110, 88),
    accent=(200, 100, 20), selbg=(110, 70, 40), link=(30, 100, 190), visited=(180, 90, 20), pos=(80, 120, 50), neu=(190, 140, 30), neg=(190, 60, 40),
    line=(200, 186, 156), solid='#d6a832', title_on=(52, 36, 24), title_off=(166, 150, 124), shadow=(70, 44, 20), band=(236, 226, 200), wood=WALNUT)
UNDER = variant('Gelworks', 'underground', 'Underground (dark)', True,
    win=(34, 28, 24), view=(22, 18, 15), surf=(48, 40, 34), text=(236, 224, 204), muted=(156, 140, 120),
    accent=GORANGE, selbg=(110, 70, 30), link=(110, 180, 250), visited=(250, 170, 90), pos=(150, 190, 110), neu=MUSTARD, neg=(230, 80, 60),
    line=(10, 8, 6), solid='#2a221c', title_on=(244, 230, 206), title_off=(120, 106, 92), shadow=(0, 0, 0), band=(44, 37, 31), wood=(150, 100, 56))
V = (VINT, UNDER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a seventies triple stripe along the foot — mustard, orange and walnut — with a curl of vine every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 7, 2, hexp(MUSTARD, a)), band_rect(n, bx0, by0, bw, by0 + TT - 5, 2, hexp(GORANGE, a)),
           band_rect(n, bx0, by0, bw, by0 + TT - 3, 2, hexp(P['wood'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        vx = base + 6
        if vx < x0 or vx + 10 > x1: continue
        y = by0 + TT - 7
        out.append(pth(f'M{vx:.2f},{y:.2f} Q{vx + 3:.2f},{y - 5:.2f} {vx + 6:.2f},{y - 3:.2f} Q{vx + 8:.2f},{y - 1.6:.2f} {vx + 6.6:.2f},{y - 0.6:.2f}', stroke=VINE, sw=1.1, sop=0.9 * a))
        out.append(f'<ellipse cx="{vx + 3:.2f}" cy="{y - 3.6:.2f}" rx="1.6" ry="0.9" style="fill:{hx(VINE)};fill-opacity:{0.9 * a:.2f}"/>')
    return out

def btn(P, kind, st, bw, bh):
    """glossy gel drops: blue minimises, orange maximises, and a white drop outlined in rust closes"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    col = {'minimize': GBLUE, 'maximize': GORANGE, 'restore': GORANGE}.get(kind, GWHITE)
    if hov: col = mix(col, WHITE, 0.3)
    drop = f'M{cx:.2f},{cy - 9:.2f} C{cx + 2:.2f},{cy - 5:.2f} {cx + 7.2:.2f},{cy - 1:.2f} {cx + 7.2:.2f},{cy + 2.4:.2f} A7.2,7.2 0 0,1 {cx - 7.2:.2f},{cy + 2.4:.2f} C{cx - 7.2:.2f},{cy - 1:.2f} {cx - 2:.2f},{cy - 5:.2f} {cx:.2f},{cy - 9:.2f} Z'
    out = [pth(drop, fill=col, op=op)]
    if kind == 'close': out.append(pth(drop, stroke=(150, 70, 40), sw=1.2, sop=op))
    out.append(f'<ellipse cx="{cx - 2.4:.2f}" cy="{cy:.2f}" rx="1.6" ry="2.4" style="fill:#ffffff;fill-opacity:{op * 0.6:.2f}"/>')
    out.append(glyph(kind, cx, cy + 2.6, 1.8, (255, 255, 255) if kind != 'close' else (150, 70, 40), op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a trailing vine at the top-left corner of popups"""
    if n != 'topleft': return []
    return [pth(f'M{x + 4:.2f},{y + 18:.2f} Q{x + 6:.2f},{y + 8:.2f} {x + 18:.2f},{y + 5:.2f}', stroke=VINE, sw=1.4, sop=0.8),
            f'<ellipse cx="{x + 9:.2f}" cy="{y + 9:.2f}" rx="2.4" ry="1.2" style="fill:{hx(VINE)};fill-opacity:0.8"/>']

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.4, hexp(MUSTARD, 0.95)), rect(x + i0, y + 2.4, w_ - i0 - i1, 1.4, hexp(GORANGE, 0.95)), rect(x + i0, y + 3.8, w_ - i0 - i1, 1.4, hexp(P['wood'], 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=8, fill=hexp(MUSTARD, 0.2), extra=pill_extra(side, hexp(GORANGE), 3, 3))
    return None

S = dict(name='Gelworks', slug='gelworks', default='vintage', aliases='light=vintage dark=underground', variants=V,
         widget=('org.kde.gelworks.vats', 'Vats', '120,100,460,440'),
         font=('League Spartan', 700, 14, 'leaguespartan', 'LeagueSpartan[wght].ttf'),
         wm_font='League Spartan,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Cream enamel, mustard and walnut, seventies stripes, vines, and blue, orange and white gels.',
         deco_desc='A cream title band over a mustard, orange and walnut stripe with curls of vine; gel-drop buttons',
         lnf_desc='The forgotten fifties-and-seventies levels of a test facility: retro stripes, vines and dripping gels.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=8, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=8, panel_r=8,
         splash=dict(title='gelworks', sub='science never stops', style='bar', letter=2, weight='Font.Bold', size=72),
         icon_cols=[GBLUE, GORANGE, MUSTARD, WALNUT])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
