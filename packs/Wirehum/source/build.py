"""Wirehum — a late-90s cyber-psychological anime mood: endless overhead power lines humming above a quiet suburb, utility
poles against a washed-out sky, a lone CRT glowing in a dark bedroom tangled in cables, static between the channels,
whispers on the line, and the uneasy feeling that the network and the real world are bleeding into each other. Dark
'Static' by default (near-black, wire grey, pale phosphor and a signal red), light 'Overcast' (a bleached grey-white sky,
black wires and red)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SIGNAL, PHOSPHOR, WIREG, SKYW, VOIDW = (200, 30, 40), (200, 230, 220), (120, 122, 128), (214, 214, 210), (12, 12, 14)

STATIC = variant('Wirehum', 'static', 'Static (dark)', True,
    win=(18, 18, 20), view=(10, 10, 12), surf=(28, 28, 31), text=(222, 226, 224), muted=(128, 132, 134),
    accent=SIGNAL, selbg=(90, 20, 26), link=PHOSPHOR, visited=(190, 170, 180), pos=(150, 210, 170), neu=(220, 190, 110), neg=(240, 70, 70),
    line=(0, 0, 0), solid='#121214', title_on=(228, 232, 230), title_off=(96, 98, 102), shadow=(0, 0, 0), band=(16, 16, 18), wire=(150, 152, 158), knob=PHOSPHOR)
OVERC = variant('Wirehum', 'overcast', 'Overcast (light)', False,
    win=(228, 228, 226), view=(240, 240, 238), surf=(212, 212, 210), text=(20, 20, 22), muted=(108, 108, 110),
    accent=SIGNAL, selbg=(40, 40, 44), link=(40, 70, 90), visited=(110, 50, 70), pos=(40, 120, 70), neu=(180, 130, 30), neg=SIGNAL,
    line=(214, 214, 212), solid='#dcdcda', title_on=(20, 20, 22), title_off=(150, 150, 150), shadow=(10, 10, 12), band=(232, 232, 230), wire=(28, 28, 30), knob=(90, 110, 104))
V = (STATIC, OVERC)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """two power lines sagging along the foot of the band between insulators every 24 px, every fifth insulator signal red"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 9
    out = []
    for b in bases:
        i = int(round((b - bx0) / 24))
        for dy, sag in ((0, 3.2), (4, 2.4)):
            out.append(pth(f'M{b:.2f},{yb + dy:.2f} Q{b + 12:.2f},{yb + dy + sag * 2:.2f} {b + 24:.2f},{yb + dy:.2f}', stroke=P['wire'], sw=0.7, sop=0.9 * a))
        col = SIGNAL if i % 5 == 3 else P['knob']
        out.append(rect(b - 0.9, yb - 1.6, 1.8, 2.4, hexp(col, a)))
        out.append(rect(b - 0.9, yb + 2.4, 1.8, 2.4, hexp(col, a)))
    return out

def btn(P, kind, st, bw, bh):
    """small round CRT power lamps behind a dark bezel; minimise and maximise glow pale phosphor, close glows signal red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    lamp = SIGNAL if kind == 'close' else PHOSPHOR
    if not hov: lamp = mix(lamp, (0, 0, 0), 0.25)
    bezel = (44, 44, 48) if P['dark'] else (70, 70, 74)
    return (circ(cx, cy, 8, bezel, op) + circ(cx, cy, 6, lamp, op * 0.3) + circ(cx, cy, 4.4, lamp, op)
            + glyph(kind, cx, cy, 1.4, VOIDW, op, 1.2))

def pop_ex(P, n, x, y, w_, h_):
    return [pth(f'M{x + w_ - 24:.2f},{y + 8:.2f} Q{x + w_ - 17:.2f},{y + 13:.2f} {x + w_ - 10:.2f},{y + 8:.2f}', stroke=P['wire'], sw=0.8, sop=0.9), rect(x + w_ - 11, y + 6.4, 2, 3, hexp(SIGNAL, 0.95))] if n == 'topright' else []

S = dict(name='Wirehum', slug='wirehum', default='static', aliases='dark=static light=overcast', variants=V,
         widget=('org.kde.wirehum.lines', 'Lines', '120,100,460,440'),
         font=('Syne Mono', 400, 14, 'synemono', 'SyneMono-Regular.ttf'),
         wm_font='Syne Mono,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Power lines humming over a quiet suburb, a lone CRT glowing in a dark room full of cables, static and whispers on the line.',
         deco_desc='A near-black title band with two power lines sagging along its foot between insulators, every fifth one red; CRT power-lamp buttons',
         lnf_desc='A late-90s cyber-psychological mood: humming power lines, a washed-out sky, a lone CRT and static on the line.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('wire', 1, 0.8), (SIGNAL, 1, 0.9)]),
         task=focus_task('wire', SIGNAL, r=0, alpha=0.12), pop_r=0, panel_r=0,
         splash=dict(title='wirehum', sub='the lines never stop humming', style='bar', letter=6, weight='Font.Normal', size=58),
         icon_cols=[SIGNAL, PHOSPHOR, WIREG, SKYW])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
