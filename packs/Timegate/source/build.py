"""Timegate — a sixteen-bit adventure that hops between eras through swirling blue gates: a great clock face, brass gears
and pendulums, a pendant that glows, a mid-millennium fair in festival colours and the cold blue of a ruined future.
Light 'Fair' by default (warm parchment and brass), dark 'Gate' (deep blue time-stream)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BRASS, BRASS_D, GATE, PENDANT, FAIR_R, FAIR_G = (210, 166, 80), (150, 112, 46), (70, 130, 240), (110, 220, 230), (210, 70, 60), (90, 160, 80)

FAIR = variant('Timegate', 'fair', 'Fair (light)', False,
    win=(240, 230, 206), view=(248, 242, 226), surf=(228, 216, 186), text=(46, 36, 26), muted=(120, 104, 82),
    accent=(170, 60, 40), selbg=(60, 90, 170), link=(40, 80, 160), visited=(140, 60, 120), pos=(70, 130, 60), neu=(180, 120, 30), neg=(190, 50, 40),
    line=(190, 170, 130), solid='#d8b878', title_on=(46, 36, 26), title_off=(160, 146, 120), shadow=(70, 40, 10), band=(234, 220, 190), gear=BRASS_D)
GATEV = variant('Timegate', 'gate', 'Gate (dark)', True,
    win=(16, 20, 44), view=(10, 12, 30), surf=(26, 32, 62), text=(228, 232, 250), muted=(140, 150, 196),
    accent=PENDANT, selbg=(60, 80, 180), link=(140, 190, 255), visited=(220, 160, 240), pos=(140, 220, 140), neu=BRASS, neg=(240, 90, 80),
    line=(0, 0, 0), solid='#141a3c', title_on=(232, 236, 255), title_off=(100, 108, 150), shadow=(0, 0, 10), band=(22, 28, 58), gear=BRASS)
V = (FAIR, GATEV)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a rack of brass gear teeth along the foot: a toothed strip on a 6 px pitch, with a hub every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 3
    out = [band_rect(n, bx0, by0, bw, y, 3, hexp(P['gear'], 0.9 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        if t + 1 < x0 or t + 5 > x1: continue
        out.append(pth(f'M{t + 1:.2f},{y:.2f} L{t + 2:.2f},{y - 3:.2f} L{t + 4:.2f},{y - 3:.2f} L{t + 5:.2f},{y:.2f} Z', fill=P['gear'], op=0.9 * a))
        if int(round((t - origin) / 6)) % 4 == 2:
            out.append(circ(t + 3, y + 1.5, 0.9, P['band'], a))
    return out

def btn(P, kind, st, bw, bh):
    """glowing pendants: a teardrop gem in a brass setting; close glows festival red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    gem = FAIR_R if kind == 'close' else (PENDANT if P['dark'] else GATE)
    if hov: gem = mix(gem, WHITE, 0.35)
    drop = f'M{cx:.2f},{cy - 9:.2f} C{cx + 3:.2f},{cy - 5:.2f} {cx + 7.5:.2f},{cy - 1:.2f} {cx + 7.5:.2f},{cy + 2.5:.2f} A7.5,7.5 0 0,1 {cx - 7.5:.2f},{cy + 2.5:.2f} C{cx - 7.5:.2f},{cy - 1:.2f} {cx - 3:.2f},{cy - 5:.2f} {cx:.2f},{cy - 9:.2f} Z'
    out = []
    if hov or prs: out.append(circ(cx, cy + 2, 10, gem, op * 0.3))
    out += [pth(drop, fill=BRASS, op=op), circ(cx, cy + 2.4, 5.2, gem, op), circ(cx - 1.6, cy + 0.8, 1.6, WHITE, op * 0.7)]
    out.append(glyph(kind, cx, cy + 2.4, 1.7, (255, 255, 255), op * 0.95, 1.3))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small gear in the top-right corner of popups"""
    if n != 'topright': return []
    cx, cy = x + w_ - 14, y + 14
    teeth = ''.join(f'M{cx + 6 * math.cos(math.radians(a)):.2f},{cy + 6 * math.sin(math.radians(a)):.2f} L{cx + 8.4 * math.cos(math.radians(a)):.2f},{cy + 8.4 * math.sin(math.radians(a)):.2f} ' for a in range(0, 360, 45))
    return [circ(cx, cy, 6, P['gear'], 0.7), pth(teeth, stroke=P['gear'], sw=2.4, sop=0.7), circ(cx, cy, 2, P['view'], 1)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(P['gear'], 0.85)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(GATE, 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(GATE, 0.14), extra=pill_extra(side, hexp(PENDANT if P['dark'] else GATE), 3, 2))
    return None

S = dict(name='Timegate', slug='timegate', default='fair', aliases='light=fair dark=gate', variants=V,
         widget=('org.kde.timegate.clock', 'Clock', '120,100,440,460'),
         font=('Fondamento', 400, 15, 'fondamento', 'Fondamento-Regular.ttf'),
         wm_font='Fondamento,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A great clock face, brass gears, a glowing pendant and the blue swirl of a time gate.',
         deco_desc='A parchment title band over a rack of brass gear teeth; teardrop pendant buttons in brass settings',
         lnf_desc='Hopping between eras through swirling blue gates: clockwork, brass and a glowing pendant.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=5, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=5, panel_r=5,
         splash=dict(title='timegate', sub='the bell is ringing', style='dots', letter=4, weight='Font.Normal', size=70),
         icon_cols=[GATE, BRASS, PENDANT, FAIR_R])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
