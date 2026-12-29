"""Augment — a nano-augmented agent at the turn of the millennium, uncovering a conspiracy under a city where it's always
night: slate blue and gunmetal, cyan uplink text, a body diagram that shows damage limb by limb, a blue bio-energy bar,
and amber warning lights. Dark 'Nightcity' by default, light 'Clinic' (the pale grey of an augmentation lab)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SLATE, CYANA, BIO, AMBERW, DMG, OKG = (44, 56, 72), (110, 210, 230), (60, 120, 230), (240, 170, 50), (220, 60, 50), (90, 200, 110)

NIGHT = variant('Augment', 'nightcity', 'Nightcity (dark)', True,
    win=(16, 20, 28), view=(9, 12, 18), surf=(26, 32, 44), text=(206, 222, 232), muted=(116, 136, 156),
    accent=CYANA, selbg=(40, 70, 110), link=(130, 200, 240), visited=(200, 160, 230), pos=OKG, neu=AMBERW, neg=DMG,
    line=(0, 0, 0), solid='#121824', title_on=(214, 234, 244), title_off=(90, 106, 124), shadow=(0, 0, 6), band=(24, 30, 42), hexc=CYANA)
CLINIC = variant('Augment', 'clinic', 'Clinic (light)', False,
    win=(226, 230, 234), view=(240, 242, 245), surf=(210, 216, 222), text=(24, 32, 44), muted=(100, 112, 126),
    accent=(20, 110, 150), selbg=(40, 80, 130), link=(30, 90, 160), visited=(120, 70, 150), pos=(40, 130, 60), neu=(180, 120, 20), neg=(190, 50, 40),
    line=(170, 178, 186), solid='#8e9aa6', title_on=(24, 32, 44), title_off=(150, 158, 168), shadow=(20, 30, 40), band=(216, 222, 228), hexc=(40, 110, 150))
V = (NIGHT, CLINIC)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def hexagon(cx, cy, r):
    return 'M' + ' L'.join(f'{cx + r * math.cos(math.radians(60 * k + 30)):.2f},{cy + r * math.sin(math.radians(60 * k + 30)):.2f}' for k in range(6)) + ' Z'

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a chain of nano-hex cells along the foot, two per 12 px, outlined in cyan with every fourth one lit"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 4
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 1, 1, hexp(P['hexc'], 0.5 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        cx = t + 3
        if cx - 2.8 < x0 or cx + 2.8 > x1: continue
        i = int(round((t - origin) / 6))
        d = hexagon(cx, y - (1.4 if i % 2 else 0), 2.6)
        if i % 4 == 0: out.append(pth(d, fill=P['hexc'], op=0.6 * a))
        out.append(pth(d, stroke=P['hexc'], sw=0.7, sop=0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """augmentation slots: an octagonal port in gunmetal with a cyan ring; close is an amber warning port"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    ring = AMBERW if kind == 'close' else P['hexc']
    if hov: ring = mix(ring, WHITE, 0.3)
    oct_ = 'M' + ' L'.join(f'{cx + 8.6 * math.cos(math.radians(45 * k + 22.5)):.2f},{cy + 8.6 * math.sin(math.radians(45 * k + 22.5)):.2f}' for k in range(8)) + ' Z'
    out = [pth(oct_, fill=SLATE if P['dark'] else (80, 92, 108), op=op), pth(oct_, stroke=ring, sw=1.2, sop=op)]
    if hov or prs: out.append(circ(cx, cy, 6, ring, op * 0.25))
    out.append(glyph(kind, cx, cy, 2.0, ring, op, 1.5))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a scanline bracket at the top-left of popups, like an uplink window"""
    if n != 'topleft': return []
    return [rect(x + 6, y + 6, 18, 1.4, hexp(P['hexc'], 0.8)), rect(x + 6, y + 6, 1.4, 10, hexp(P['hexc'], 0.8))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.4, hexp(P['hexc'], 0.8)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(BIO, 0.7))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(CYANA, 0.12), extra=pill_extra(side, hexp(P['hexc']), 2, 1))
    return None

S = dict(name='Augment', slug='augment', default='nightcity', aliases='dark=nightcity light=clinic', variants=V,
         widget=('org.kde.augment.body', 'Body', '120,100,460,440'),
         font=('Saira Condensed', 600, 15, 'sairacondensed', 'SairaCondensed-SemiBold.ttf'),
         wm_font='Saira Condensed,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Slate blue and gunmetal, cyan uplink text, a body damage diagram and a blue bio-energy bar.',
         deco_desc='A slate title band over a chain of nano-hex cells; octagonal augmentation-port buttons, the close an amber warning',
         lnf_desc='A nano-augmented agent uncovering a conspiracy in a city where it\'s always night.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='augment', sub='uplink incoming', style='bar', letter=10, weight='Font.DemiBold', size=70),
         icon_cols=[CYANA, BIO, AMBERW, SLATE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
