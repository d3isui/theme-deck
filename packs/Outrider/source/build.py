"""Outrider — a late-90s space-western anime mood: a scrappy crew of outlaws and bounty hunters on a red freighter drifting
between frontier planets, saloons on dusty moons, six-shooters loaded with strange glowing rounds, deep-space nebulae
and a jazzy, rattling soundtrack. Dark 'Driftspace' by default (deep space navy, freighter red and tracer teal), light
'Dustport' (a sandy frontier spaceport at noon)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
HULL, TRACER, BRASS, NEBULA, DUST = (200, 50, 46), (60, 220, 210), (214, 170, 80), (70, 40, 120), (220, 190, 140)

DRIFT = variant('Outrider', 'driftspace', 'Driftspace (dark)', True,
    win=(16, 20, 34), view=(9, 11, 22), surf=(26, 32, 50), text=(230, 234, 244), muted=(130, 140, 166),
    accent=TRACER, selbg=(120, 34, 34), link=(140, 220, 230), visited=(210, 170, 220), pos=(140, 220, 150), neu=BRASS, neg=(240, 90, 80),
    line=(0, 0, 0), solid='#10141f', title_on=(236, 240, 250), title_off=(96, 104, 128), shadow=(0, 0, 0), band=(20, 24, 40), shell=BRASS, trail=TRACER)
DUSTP = variant('Outrider', 'dustport', 'Dustport (light)', False,
    win=(240, 228, 206), view=(250, 242, 228), surf=(226, 210, 182), text=(50, 30, 24), muted=(130, 104, 84),
    accent=HULL, selbg=(150, 50, 40), link=(30, 110, 120), visited=(120, 60, 100), pos=(70, 130, 60), neu=(190, 130, 30), neg=(190, 50, 40),
    line=(224, 210, 186), solid='#ece0c8', title_on=(50, 30, 24), title_off=(170, 150, 126), shadow=(80, 50, 30), band=(236, 222, 196), shell=(180, 130, 50), trail=HULL)
V = (DRIFT, DUSTP)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a thin tracer line along the foot of the band with a brass cartridge lying on it every 24 px, its tip glowing"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 5
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out.append(band_rect(n, bx0, by0, bw, yb + 2.4, 0.8, hexp(P['trail'], 0.7 * a)))
    for b in bases:
        out.append(rect(b + 6, yb - 1.8, 9, 3.6, hexp(P['shell'], a)))
        out.append(rect(b + 6, yb - 1.8, 1.4, 3.6, hexp(mix(P['shell'], (0, 0, 0), 0.35), a)))
        out.append(pth(f'M{b + 15:.2f},{yb - 1.8:.2f} Q{b + 19:.2f},{yb:.2f} {b + 15:.2f},{yb + 1.8:.2f} Z', fill=P['trail'], op=a))
    return out

def btn(P, kind, st, bw, bh):
    """revolver cylinders seen end-on: six chambers round a pin; close has a red-hot chamber ring"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    steel = (170, 178, 196) if P['dark'] else (110, 100, 96)
    if hov: steel = mix(steel, WHITE, 0.3)
    ring = HULL if kind == 'close' else steel
    holes = ''.join(circ(cx + 5 * math.cos(k * math.pi / 3 + 0.5), cy + 5 * math.sin(k * math.pi / 3 + 0.5), 1.3, P['band'], op) for k in range(6))
    return circ(cx, cy, 8, ring, op) + holes + circ(cx, cy, 2.4, P['band'], op) + glyph(kind, cx, cy, 1.2, P['text'], op, 1.1)

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 16, y + 8, 7, 3, hexp(P['shell'], 0.9)), circ(x + w_ - 8, y + 9.5, 1.6, P['trail'], 0.9)] if n == 'topright' else []

S = dict(name='Outrider', slug='outrider', default='driftspace', aliases='dark=driftspace light=dustport', variants=V,
         widget=('org.kde.outrider.cylinder', 'Cylinder', '120,100,460,440'),
         font=('Contrail One', 400, 15, 'contrailone', 'ContrailOne-Regular.ttf'),
         wm_font='Contrail One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A space western: a red freighter drifting between frontier moons, glowing six-shooter rounds, nebulae and rattling jazz.',
         deco_desc='A deep-space title band with a tracer line along its foot and a brass cartridge on it every 24 px; revolver-cylinder buttons',
         lnf_desc='A late-90s space-western mood: outlaws, a red freighter, frontier moons, nebulae and glowing rounds.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(HULL, 2, 0.95), ('trail', 1, 0.8)]),
         task=focus_task('trail', HULL, r=4), pop_r=4, panel_r=4,
         splash=dict(title='OUTRIDER', sub='six rounds and a long way to the next moon', style='bar', letter=4, weight='Font.Normal', size=62),
         icon_cols=[HULL, TRACER, BRASS, NEBULA])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
