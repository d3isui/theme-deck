"""Millpond — a 1970 debut that more or less invented heavy metal on a rainy Friday: a church bell tolling in a thunderstorm,
a slow, doomed tritone riff, and a sleeve photo of an old watermill by a still, black pond in dead autumn bracken, the
whole picture tinted a sickly pink and green, with a lone shape in a dark cloak standing in the foreground. Dark 'Eerie'
by default (bruised pink, sickly green and black), light 'Bracken' (faded autumn browns)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BRUISE, SICKLY, POND2, BRACKEN, MILLW = (200, 120, 140), (130, 150, 100), (20, 22, 20), (150, 100, 60), (90, 80, 70)

EERIE = variant('Millpond', 'eerie', 'Eerie (dark)', True,
    win=(30, 24, 28), view=(18, 14, 17), surf=(44, 36, 40), text=(236, 220, 226), muted=(160, 136, 146),
    accent=BRUISE, selbg=(100, 50, 66), link=(210, 190, 200), visited=(200, 170, 200), pos=SICKLY, neu=(210, 180, 110), neg=(230, 90, 90),
    line=(0, 0, 0), solid='#1c161a', title_on=(240, 226, 232), title_off=(110, 92, 100), shadow=(0, 0, 0), band=(36, 29, 33), frond=(110, 90, 70))
BRACK = variant('Millpond', 'bracken', 'Bracken (light)', False,
    win=(234, 226, 214), view=(244, 238, 228), surf=(220, 208, 192), text=(46, 34, 30), muted=(124, 106, 96),
    accent=(140, 70, 80), selbg=(90, 60, 56), link=(70, 80, 70), visited=(110, 70, 90), pos=(90, 110, 60), neu=(170, 120, 40), neg=(160, 50, 50),
    line=(220, 210, 196), solid='#e6dccc', title_on=(46, 34, 30), title_off=(166, 152, 140), shadow=(50, 30, 30), band=(228, 218, 204), frond=BRACKEN)
V = (EERIE, BRACK)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """dead bracken fronds curling up from the foot of the band, three to every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        for dx, h, curl in ((4, 9, 1), (12, 12, -1), (19, 8, 1)):
            x = b + dx
            out.append(pth(f'M{x:.2f},{yb:.2f} Q{x + curl * 1.6:.2f},{yb - h * 0.6:.2f} {x + curl * 3:.2f},{yb - h:.2f} Q{x + curl * 5:.2f},{yb - h - 1:.2f} {x + curl * 4:.2f},{yb - h + 2:.2f}', stroke=P['frond'], sw=0.9, sop=0.9 * a))
            for k in range(3): out.append(pth(f'M{x + curl * k * 0.6:.2f},{yb - 2 - k * 2.4:.2f} l{-curl * 2.2:.2f},{-1:.2f}', stroke=P['frond'], sw=0.6, sop=0.7 * a))
    return out

def btn(P, kind, st, bw, bh):
    """little wooden mill wheels with paddles; close turns in a bruised red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    wood = (150, 60, 70) if kind == 'close' else MILLW
    if hov: wood = mix(wood, WHITE, 0.3)
    paddles = ''.join(pth(f'M{cx + 4 * math.cos(k * math.pi / 4):.2f},{cy + 4 * math.sin(k * math.pi / 4):.2f} L{cx + 8.4 * math.cos(k * math.pi / 4):.2f},{cy + 8.4 * math.sin(k * math.pi / 4):.2f}', stroke=wood, sw=2, sop=op) for k in range(8))
    return paddles + circ(cx, cy, 5.4, None, op, stroke=wood, sw=1.4, sop=op) + circ(cx, cy, 1.8, wood, op) + glyph(kind, cx, cy, 1.4, P['text'], op * 0.9, 1)

def pop_ex(P, n, x, y, w_, h_):
    return [pth(f'M{x + w_ - 10:.2f},{y + 14:.2f} Q{x + w_ - 8:.2f},{y + 8:.2f} {x + w_ - 6:.2f},{y + 4:.2f} Q{x + w_ - 3:.2f},{y + 4:.2f} {x + w_ - 4:.2f},{y + 7:.2f}', stroke=P['frond'], sw=1, sop=0.85)] if n == 'topright' else []

S = dict(name='Millpond', slug='millpond', default='eerie', aliases='dark=eerie light=bracken', variants=V,
         widget=('org.kde.millpond.watermill', 'Watermill', '120,100,460,440'),
         font=('Junge', 400, 15, 'junge', 'Junge-Regular.ttf'),
         wm_font='Junge,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='An old watermill by a still black pond in dead bracken, tinted sickly pink and green, a bell tolling in the rain.',
         deco_desc='A bruised-dark title band with dead bracken fronds curling up along its foot; little mill-wheel buttons',
         lnf_desc='A 1970 debut that invented heavy metal: a watermill by a black pond, bracken and a sickly pink-green tint.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(BRUISE, 1, 0.8), (SICKLY, 1, 0.8)]),
         task=focus_task(BRUISE, SICKLY, r=2), pop_r=2, panel_r=2,
         splash=dict(title='Millpond', sub='rain, a bell, and the riff', style='bar', letter=4, weight='Font.Normal', size=70),
         icon_cols=[BRUISE, SICKLY, POND2, BRACKEN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
