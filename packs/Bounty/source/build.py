"""Bounty — the closing years of the frontier: a bounty hunter riding through red-rock country at sundown, with tacked-up
wanted posters, twisted hemp rope, brass conchos, dust and a hard sunset orange. Light 'Poster' (aged sepia paper) by
default, dark 'Campfire'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SEPIA, INK, ROPE, BRASS, SUNDOWN, BANDANA = (226, 206, 164), (52, 36, 24), (170, 136, 86), (196, 156, 70), (226, 110, 40), (170, 40, 34)

POSTER = variant('Bounty', 'poster', 'Poster (light)', False,
    win=(232, 216, 180), view=(242, 230, 200), surf=(218, 198, 156), text=INK, muted=(118, 96, 70),
    accent=(170, 70, 30), selbg=(120, 60, 30), link=(110, 70, 30), visited=(130, 50, 40), pos=(90, 110, 50), neu=(170, 120, 30), neg=BANDANA,
    line=(170, 146, 106), solid='#c8a46c', title_on=INK, title_off=(156, 136, 104), shadow=(60, 36, 16), band=(222, 202, 160), rope=ROPE)
CAMP = variant('Bounty', 'campfire', 'Campfire (dark)', True,
    win=(34, 26, 22), view=(24, 18, 15), surf=(48, 37, 30), text=(240, 222, 190), muted=(170, 146, 114),
    accent=SUNDOWN, selbg=(120, 50, 24), link=(230, 170, 100), visited=(220, 130, 110), pos=(160, 180, 90), neu=(230, 180, 70), neg=(230, 80, 60),
    line=(10, 6, 4), solid='#2a1e18', title_on=(250, 226, 186), title_off=(120, 100, 84), shadow=(0, 0, 0), band=(44, 33, 27), rope=(150, 116, 70))
V = (POSTER, CAMP)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a twisted hemp rope along the foot: one twist every 6 px, a darker binding every 24"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 7
    out = [band_rect(n, bx0, by0, bw, y, 5, hexp(P['rope'], 0.95 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 6 > x1: continue
        out.append(pth(f'M{t:.2f},{y + 5:.2f} L{t + 4:.2f},{y:.2f}', stroke=mix(P['rope'], (0, 0, 0), 0.4), sw=1.2, sop=0.8 * a))
        if int(round((t - origin) / 6)) % 4 == 0:
            out.append(rect(t + 1, y - 0.5, 2, 6, hexp(mix(P['rope'], (0, 0, 0), 0.55), a)))
    return out

def btn(P, kind, st, bw, bh):
    """brass conchos — round scalloped studs; the close one holds a bandana-red centre"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    rim = mix(BRASS, WHITE, 0.25) if hov else BRASS
    pts = []
    for k in range(24):
        r = 8.6 if k % 2 == 0 else 7.6
        a_ = math.radians(15 * k)
        pts.append(f'{cx + r * math.cos(a_):.2f},{cy + r * math.sin(a_):.2f}')
    out = [pth('M' + ' L'.join(pts) + ' Z', fill=rim, op=op), circ(cx, cy, 6.2, mix(BRASS, (0, 0, 0), 0.35), op)]
    inner = BANDANA if kind == 'close' else (mix(BRASS, WHITE, 0.15) if not P['dark'] else mix(BRASS, (0, 0, 0), 0.1))
    out.append(circ(cx, cy, 5.2, inner, op))
    out.append(glyph(kind, cx, cy, 2.0, (255, 246, 226) if kind == 'close' else INK, op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """tacks in the top corners of popups, like a poster nailed to a post"""
    if n == 'topleft': return [circ(x + 10, y + 10, 2.4, BRASS, 0.95), circ(x + 9.4, y + 9.4, 0.8, WHITE, 0.6)]
    if n == 'topright': return [circ(x + w_ - 10, y + 10, 2.4, BRASS, 0.95), circ(x + w_ - 10.6, y + 9.4, 0.8, WHITE, 0.6)]
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(P['rope'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(SUNDOWN, 0.16), extra=pill_extra(side, hexp(SUNDOWN if P['dark'] else BANDANA), 3, 2))
    return None

S = dict(name='Bounty', slug='bounty', default='poster', aliases='light=poster dark=campfire', variants=V,
         widget=('org.kde.bounty.wanted', 'Wanted', '120,100,420,460'),
         font=('Sancreek', 400, 14, 'sancreek', 'Sancreek-Regular.ttf'),
         wm_font='Sancreek,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Aged wanted-poster paper, twisted rope, brass conchos, dust and a sundown orange.',
         deco_desc='A sepia title band over a twisted hemp rope; scalloped brass concho buttons, the close with a bandana-red centre',
         lnf_desc='The last days of the frontier: wanted posters, rope, brass and a red-rock sundown.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='bounty', sub='ride out at sundown', style='dots', letter=6, weight='Font.Normal', size=70),
         icon_cols=[SUNDOWN, BRASS, BANDANA, INK])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
