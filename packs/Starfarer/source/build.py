"""Starfarer — a space opera from the days of an ancient galactic republic: a battered freighter, a
desert world under two suns, star charts on a holo table, olive-and-brass console frames and soft cyan holograms.
Dark 'Hyperspace' by default (navy with star streaks), light 'Dunesea' (sun-bleached sand and rust)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
HOLO, HOLO_D, BRASSS, OLIVE, SUNS, RUSTS = (110, 220, 230), (40, 120, 140), (196, 166, 96), (110, 116, 80), (250, 200, 120), (170, 90, 50)

HYPER = variant('Starfarer', 'hyperspace', 'Hyperspace (dark)', True,
    win=(14, 20, 34), view=(8, 12, 22), surf=(24, 32, 50), text=(214, 230, 240), muted=(120, 140, 166),
    accent=HOLO, selbg=(40, 80, 110), link=(140, 210, 240), visited=(230, 170, 120), pos=(120, 210, 140), neu=SUNS, neg=(240, 90, 70),
    line=(0, 0, 0), solid='#101828', title_on=(220, 238, 248), title_off=(90, 106, 128), shadow=(0, 0, 8), band=(20, 28, 44), frame=BRASSS)
DUNES = variant('Starfarer', 'dunesea', 'Dunesea (light)', False,
    win=(232, 220, 196), view=(244, 236, 218), surf=(220, 204, 174), text=(46, 34, 24), muted=(122, 104, 84),
    accent=RUSTS, selbg=(110, 80, 50), link=(40, 110, 130), visited=(150, 70, 50), pos=(80, 120, 60), neu=(180, 130, 40), neg=(180, 50, 40),
    line=(196, 178, 146), solid='#d8bc8c', title_on=(46, 34, 24), title_off=(164, 148, 124), shadow=(70, 40, 20), band=(226, 212, 184), frame=OLIVE)
V = (HYPER, DUNES)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a console frame along the foot — a brass rail — with streaks of hyperspace light of three lengths every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 2, 2, hexp(P['frame'], 0.9 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for dx, ln, dy, o in ((1, 9, 6, 0.9), (12, 5, 8, 0.6), (18, 4, 5, 0.75)):
            l, r = base + dx, base + dx + ln
            if l < x0 or r > x1: continue
            out.append(rect(l, by0 + TT - 2 - dy, ln, 1, hexp(HOLO if P['dark'] else HOLO_D, o * a)))
    return out

def btn(P, kind, st, bw, bh):
    """holo emitters: a brass collar round a glowing cyan disc; close glows sunset orange"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    glow = (240, 130, 60) if kind == 'close' else (HOLO if P['dark'] else HOLO_D)
    if hov: glow = mix(glow, WHITE, 0.3)
    out = []
    if hov or prs: out.append(circ(cx, cy, 10, glow, op * 0.3))
    out += [circ(cx, cy, 8.2, P['frame'], op), circ(cx, cy, 6.4, (10, 16, 26), op), circ(cx, cy, 5, glow, op * 0.7)]
    out.append(glyph(kind, cx, cy, 1.8, (255, 255, 255), op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a brass corner bracket in the top-left of popups"""
    if n != 'topleft': return []
    return [pth(f'M{x + 5:.2f},{y + 18:.2f} L{x + 5:.2f},{y + 5:.2f} L{x + 18:.2f},{y + 5:.2f}', stroke=P['frame'], sw=2, sop=0.85)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(P['frame'], 0.9)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(HOLO, 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=4, fill=hexp(HOLO, 0.14), extra=pill_extra(side, hexp(P['frame']), 3, 2))
    return None

S = dict(name='Starfarer', slug='starfarer', default='hyperspace', aliases='dark=hyperspace light=dunesea', variants=V,
         widget=('org.kde.starfarer.holo', 'Holo', '120,100,460,440'),
         font=('Turret Road', 500, 14, 'turretroad', 'TurretRoad-Medium.ttf'),
         wm_font='Turret Road,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A battered freighter, a desert world under two suns, brass console frames and cyan holograms.',
         deco_desc='A navy title band over a brass rail with streaks of hyperspace light; brass-collared holo-emitter buttons',
         lnf_desc='An old-republic space opera: freighter consoles, holo star charts and a desert world under two suns.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=4, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=4, panel_r=4,
         splash=dict(title='starfarer', sub='jumping to lightspeed', style='bar', letter=10, weight='Font.Medium', size=64),
         icon_cols=[HOLO, BRASSS, SUNS, RUSTS])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
