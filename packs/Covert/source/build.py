"""Covert — a late-nineties secret-agent shooter, between a satellite-weapon plot and a snowbound dam: black tie and
gold, a gadget wristwatch that is also the menu, a red laser dot, and the cool grey concrete of a Soviet-era facility.
Dark 'Tuxedo' by default, light 'Facility'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GOLD, GOLD_D, LASER, LCD, STEEL = (212, 176, 90), (140, 110, 50), (230, 30, 30), (170, 200, 120), (150, 156, 160)

TUX = variant('Covert', 'tuxedo', 'Tuxedo (dark)', True,
    win=(18, 18, 20), view=(10, 10, 12), surf=(30, 30, 33), text=(232, 228, 216), muted=(140, 136, 126),
    accent=GOLD, selbg=(100, 80, 34), link=(220, 196, 130), visited=(200, 140, 120), pos=(150, 200, 110), neu=GOLD, neg=(240, 70, 60),
    line=(0, 0, 0), solid='#121214', title_on=(240, 226, 186), title_off=(110, 106, 96), shadow=(0, 0, 0), band=(24, 24, 27), trim=GOLD)
FAC = variant('Covert', 'facility', 'Facility (light)', False,
    win=(214, 216, 214), view=(230, 232, 230), surf=(200, 202, 200), text=(28, 30, 30), muted=(100, 104, 104),
    accent=(150, 30, 30), selbg=(60, 66, 70), link=(40, 80, 120), visited=(120, 80, 40), pos=(60, 120, 50), neu=(170, 120, 20), neg=(180, 30, 30),
    line=(150, 154, 154), solid='#8a8e8c', title_on=(28, 30, 30), title_off=(150, 152, 150), shadow=(20, 24, 26), band=(204, 206, 204), trim=GOLD_D)
V = (TUX, FAC)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a gold pinstripe along the foot with a row of small rivet-dots every 12 px, like the bezel of a watch"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 3
    out = [band_rect(n, bx0, by0, bw, y, 1.2, hexp(P['trim'], 0.9 * a)), band_rect(n, bx0, by0, bw, y - 7, 0.8, hexp(P['trim'], 0.5 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        cx = base + 6
        if cx - 1.5 < x0 or cx + 1.5 > x1: continue
        out.append(circ(cx, y - 3.2, 1.1, P['trim'], 0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """tiny watch faces: a gold bezel round a dark dial; close has a red laser dot at its centre"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    bez = mix(GOLD, WHITE, 0.3) if hov else GOLD
    out = [circ(cx, cy, 8.4, mix(GOLD, (0, 0, 0), 0.4), op), circ(cx, cy, 7.6, bez, op), circ(cx, cy, 6.0, (16, 16, 18), op)]
    for k in range(12):
        a_ = math.radians(30 * k)
        out.append(circ(cx + 4.9 * math.cos(a_), cy + 4.9 * math.sin(a_), 0.45, bez, op))
    if kind == 'close':
        out.append(circ(cx, cy, 3.2, LASER, op * (0.35 if not hov else 0.6)))
        out.append(circ(cx, cy, 1.4, (255, 120, 110), op))
    else:
        out.append(glyph(kind, cx, cy, 1.8, bez, op, 1.3))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
    return [rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(P['trim'], 0.8))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.2, hexp(P['trim'], 0.9)), rect(x + i0, y + 4, w_ - i0 - i1, 0.8, hexp(P['trim'], 0.5))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(GOLD, 0.14), extra=pill_extra(side, hexp(LASER), 2, 1))
    return None

S = dict(name='Covert', slug='covert', default='tuxedo', aliases='dark=tuxedo light=facility', variants=V,
         widget=('org.kde.covert.watch', 'Watch', '120,100,440,440'),
         font=('Bai Jamjuree', 600, 14, 'baijamjuree', 'BaiJamjuree-SemiBold.ttf'),
         wm_font='Bai Jamjuree,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Black tie and gold, a gadget wristwatch, a red laser dot and cool facility concrete.',
         deco_desc='A black title band with a gold pinstripe and a row of bezel dots; tiny gold watch-face buttons, the close with a laser dot',
         lnf_desc='A late-nineties secret-agent shooter: black tie, gold, a gadget wristwatch and a red laser dot.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='covert', sub='mission briefing', style='dots', letter=12, weight='Font.DemiBold', size=64),
         icon_cols=[GOLD, LASER, LCD, STEEL])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
