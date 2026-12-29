"""Slagheap — a 1971 hard-rock record built out of an abandoned science-fiction rock opera: synthesizer loops ticking under
power chords, and on the sleeve a tall concrete pillar standing alone on a grey slag heap in a mining valley under a flat
overcast sky, puddles in the cinders. Light 'Overcast' by default (concrete and cloud grey), dark 'Coaldust' (wet black
slag under a storm)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CONCRETE, SLAG, CLOUDS, PUDDLE, RUSTH = (186, 184, 176), (70, 68, 66), (210, 212, 214), (130, 150, 170), (170, 90, 50)

OVERC = variant('Slagheap', 'overcast', 'Overcast (light)', False,
    win=(226, 228, 228), view=(240, 241, 241), surf=(210, 212, 212), text=(30, 32, 34), muted=(104, 108, 110),
    accent=(80, 90, 100), selbg=(60, 66, 72), link=(60, 80, 110), visited=(100, 70, 90), pos=(80, 110, 80), neu=(170, 130, 60), neg=RUSTH,
    line=(208, 210, 210), solid='#dcdede', title_on=(30, 32, 34), title_off=(146, 150, 152), shadow=(20, 24, 28), band=(218, 220, 220), heap=SLAG, post=CONCRETE)
COAL = variant('Slagheap', 'coaldust', 'Coaldust (dark)', True,
    win=(24, 25, 27), view=(14, 15, 16), surf=(36, 38, 40), text=(226, 228, 228), muted=(136, 140, 142),
    accent=(190, 196, 200), selbg=(70, 76, 82), link=(180, 196, 216), visited=(190, 170, 190), pos=(160, 190, 160), neu=(210, 180, 110), neg=(220, 110, 80),
    line=(0, 0, 0), solid='#18191b', title_on=(232, 234, 234), title_off=(92, 96, 98), shadow=(0, 0, 0), band=(30, 31, 33), heap=(56, 54, 52), post=(150, 148, 142))
V = (OVERC, COAL)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """low cinder heaps along the foot of the band with a lone concrete post standing on every other one"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 8:.2f},{yb - 7:.2f} {b + 16:.2f},{yb - 2:.2f} Q{b + 20:.2f},{yb - 4:.2f} {b + 24:.2f},{yb:.2f} Z', fill=P['heap'], op=a))
        out.append(rect(b + 7, yb - 13, 2.6, 9, hexp(P['post'], a)))
        out.append(rect(b + 7, yb - 13, 0.8, 9, hexp(WHITE, 0.3 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """flat cast-concrete blocks with a stencilled mark; close is stencilled in rust"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    face = mix(CONCRETE, WHITE, 0.25) if hov else CONCRETE
    return (rect(cx - 7.6, cy - 7.6, 15.2, 15.2, hexp(mix(face, (0, 0, 0), 0.25), op)) + rect(cx - 7.6, cy - 8.6, 15.2, 15.2, hexp(face, op))
            + circ(cx - 4, cy - 4, 0.6, (120, 118, 112), op) + circ(cx + 3, cy + 4, 0.5, (120, 118, 112), op) + glyph(kind, cx, cy - 1, 2.2, RUSTH if kind == 'close' else (50, 52, 54), op, 1.6))

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 12, y + 3, 3, 11, hexp(P['post'], 0.9))] if n == 'topright' else []

S = dict(name='Slagheap', slug='slagheap', default='overcast', aliases='light=overcast dark=coaldust', variants=V,
         widget=('org.kde.slagheap.monolith', 'Monolith', '120,100,460,440'),
         font=('Hind', 600, 14, 'hind', 'Hind-SemiBold.ttf'),
         wm_font='Hind,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A tall concrete pillar alone on a grey slag heap under a flat overcast sky, puddles in the cinders, synth loops and power chords.',
         deco_desc='A cloud-grey title band with low cinder heaps along its foot and a lone concrete post on each; cast-concrete block buttons',
         lnf_desc='A 1971 hard-rock record: a concrete pillar on a slag heap, overcast sky, synth loops and power chords.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('heap', 2, 0.95), ('post', 1, 0.8)]),
         task=focus_task('heap', RUSTH, r=0), pop_r=0, panel_r=0,
         splash=dict(title='slagheap', sub='a pillar on the hill and loops in the synth', style='bar', letter=6, weight='Font.DemiBold', size=58),
         icon_cols=[CONCRETE, SLAG, CLOUDS, PUDDLE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
