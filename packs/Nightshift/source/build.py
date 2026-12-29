"""Nightshift — a mid-70s New York night-driving drama: a yellow cab cruising wet streets, steam rising from the manholes,
neon smeared across the windshield in red and magenta, late-show marquees, an all-night diner and a sleepless driver's
diary. Dark 'Neon' by default (wet black, magenta and cab yellow), light 'Grit' (sun-bleached concrete at 6 a.m.)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CAB, MAGN, REDN, TEALN, STEAM = (244, 196, 30), (230, 50, 140), (230, 40, 40), (50, 200, 200), (200, 200, 210)
STREAKS = ((2, 7, MAGN), (6, 4, TEALN), (11, 9, REDN), (16, 5, CAB), (20, 3, MAGN))

NEON = variant('Nightshift', 'neon', 'Neon (dark)', True,
    win=(18, 16, 20), view=(10, 9, 12), surf=(28, 26, 32), text=(236, 230, 226), muted=(150, 140, 150),
    accent=CAB, selbg=(110, 30, 80), link=(240, 140, 200), visited=(200, 160, 220), pos=(120, 210, 170), neu=CAB, neg=(250, 80, 80),
    line=(0, 0, 0), solid='#121014', title_on=(244, 238, 232), title_off=(96, 90, 100), shadow=(0, 0, 0), band=(14, 13, 16), wet=1.0)
GRIT = variant('Nightshift', 'grit', 'Grit (light)', False,
    win=(224, 220, 210), view=(238, 236, 228), surf=(208, 204, 192), text=(30, 30, 30), muted=(110, 108, 100),
    accent=(180, 130, 0), selbg=(60, 60, 60), link=(140, 30, 90), visited=(90, 60, 110), pos=(40, 120, 100), neu=(170, 120, 0), neg=(180, 40, 40),
    line=(204, 200, 188), solid='#dcd8cc', title_on=(30, 30, 30), title_off=(150, 146, 136), shadow=(30, 30, 30), band=(216, 212, 200), wet=0.55)
V = (NEON, GRIT)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """neon smeared on wet tarmac: short vertical streaks in magenta, teal, red and cab yellow rising from the foot"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = (1 if active else 0.3) * P['wet']
    yb = by0 + TT - 1
    out = []
    for b in bases:
        for dx, h, col in STREAKS:
            out.append(rect(b + dx, yb - h, 1.6, h, hexp(col, 0.75 * a)))
            out.append(rect(b + dx - 0.6, yb - 0.8, 2.8, 0.8, hexp(col, 0.9 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """cab roof lights: little lit rounded boxes; close glows red, the others cab yellow"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = REDN if kind == 'close' else CAB
    if hov: col = mix(col, WHITE, 0.35)
    return (rr(cx - 10, cy - 7, 20, 14, 3, col, op * 0.22) + rr(cx - 8, cy - 5.6, 16, 11.2, 2.6, col, op) + rect(cx - 8, cy + 3.6, 16, 2, hexp((30, 28, 30), op))
            + glyph(kind, cx, cy - 1, 1.8, (30, 20, 10), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 18 + k * 3, y + 14 - k * 4, 4 + k, STEAM, 0.12) for k in range(3)] if n == 'topright' else []

S = dict(name='Nightshift', slug='nightshift', default='neon', aliases='dark=neon light=grit', variants=V,
         widget=('org.kde.nightshift.meter', 'Meter', '120,100,460,440'),
         font=('Unica One', 400, 15, 'unicaone', 'UnicaOne-Regular.ttf'),
         wm_font='Unica One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A yellow cab cruising wet 70s streets at night: steam from the manholes and neon smeared across the windshield.',
         deco_desc='A wet black title band with neon streaks in magenta, teal, red and yellow rising from its foot; cab roof-light buttons',
         lnf_desc='A 70s New York night drive: a yellow cab, steam, wet streets and neon smeared on the glass.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=24, spacing=3, rtop=3, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(CAB, 2, 0.95), (MAGN, 1, 0.8)]),
         task=focus_task(MAGN, CAB, r=3), pop_r=3, panel_r=3,
         splash=dict(title='nightshift', sub='any hour, anywhere', style='bar', letter=8, weight='Font.Normal', size=66),
         icon_cols=[CAB, MAGN, TEALN, REDN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
