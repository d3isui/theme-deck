"""Spiral — a retired detective with a fear of heights, a woman who might be someone else, and a city of steep hills and
bell towers: a modernist poster of flat orange-red, black and white, a hypnotic spiral, a falling silhouette, and the
fog-green glow of a hotel sign at night. Light 'Poster' by default, dark 'Belltower'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
OR_RED, BLK, WHT, NEONG, BAYG = (226, 80, 40), (18, 16, 16), (246, 242, 234), (110, 220, 150), (120, 130, 120)

POSTER = variant('Spiral', 'poster', 'Poster (light)', False,
    win=(244, 236, 222), view=(250, 246, 238), surf=(234, 222, 202), text=BLK, muted=(110, 100, 92),
    accent=OR_RED, selbg=BLK, link=(170, 50, 30), visited=(100, 70, 60), pos=(60, 120, 70), neu=(190, 120, 20), neg=(190, 40, 30),
    line=(200, 186, 166), solid='#e25028', title_on=BLK, title_off=(166, 154, 140), shadow=(40, 20, 10), band=(240, 230, 212), mark=OR_RED)
BELL = variant('Spiral', 'belltower', 'Belltower (dark)', True,
    win=(20, 22, 22), view=(12, 13, 13), surf=(32, 34, 34), text=(230, 230, 222), muted=(136, 140, 134),
    accent=NEONG, selbg=(140, 40, 20), link=(140, 220, 180), visited=(240, 150, 110), pos=NEONG, neu=(230, 180, 90), neg=(240, 90, 60),
    line=(0, 0, 0), solid='#141616', title_on=(240, 240, 232), title_off=(104, 108, 102), shadow=(0, 0, 0), band=(28, 30, 30), mark=OR_RED)
V = (POSTER, BELL)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def spiral_d(cx, cy, r, turns=2.2):
    pts = []
    for i in range(0, 61):
        a = i / 60 * turns * 2 * math.pi
        rr = r * i / 60
        pts.append(f'{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}')
    return 'M' + ' L'.join(pts)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a little spiral every 24 px along a hairline at the foot, alternating orange-red and black (white in Belltower)"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 5
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 1, 0.8, hexp(P['text'], 0.5 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        cx = base + 12
        if cx - 4 < x0 or cx + 4 > x1: continue
        i = int(round((base - origin) / 24))
        col = P['mark']
        out.append(pth(spiral_d(cx, y, 3.6), stroke=col, sw=0.9, sop=0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """flat concentric targets — the eye of the spiral; close is solid orange-red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        col = mix(OR_RED, WHITE, 0.2) if hov else OR_RED
        return circ(cx, cy, 8, col, op) + glyph(kind, cx, cy, 2.0, WHT, op, 1.6)
    ring = P['text'] if not hov else OR_RED
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="7.6" style="fill:none;stroke:{hx(ring)};stroke-width:1.2;stroke-opacity:{op:.2f}"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="4.6" style="fill:none;stroke:{hx(ring)};stroke-width:0.8;stroke-opacity:{op * 0.7:.2f}"/>'
            + glyph(kind, cx, cy, 1.6, ring, op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    """a single spiral in the top-right corner of popups"""
    if n != 'topright': return []
    return [pth(spiral_d(x + w_ - 14, y + 14, 8, 2.6), stroke=P['mark'], sw=1.2, sop=0.7)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(OR_RED, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=0, fill=hexp(OR_RED, 0.14), extra=pill_extra(side, hexp(OR_RED), 3, 0))
    return None

S = dict(name='Spiral', slug='spiral', default='poster', aliases='light=poster dark=belltower', variants=V,
         widget=('org.kde.spiral.whirl', 'Whirl', '120,100,440,440'),
         font=('Darker Grotesque', 800, 16, 'darkergrotesque', 'DarkerGrotesque[wght].ttf'),
         wm_font='Darker Grotesque,13,-1,5,800,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Flat orange-red, black and white, a hypnotic spiral, a falling silhouette and a green neon glow.',
         deco_desc='A cream title band with a small spiral every 24 px along a hairline; flat target buttons and an orange-red close',
         lnf_desc='A modernist mystery poster: orange-red, black and white, a hypnotic spiral and a falling figure.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=0, title_size=18),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0,
         splash=dict(title='spiral', sub='don\u2019t look down', style='bar', letter=14, weight='Font.ExtraBold', size=72),
         icon_cols=[OR_RED, BLK, WHT, NEONG])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
