"""Clocktower — a mid-80s time-travel comedy: a stainless sports car with glowing segment displays on the dash, twin trails
of fire on the tarmac, a 1950s town square with a stopped courthouse clock and a bolt of lightning striking it, skateboards,
neon and a dance at the school. Dark 'Eightyfive' by default (night, neon magenta and amber digits), light 'Fiftyfive'
(pastel 50s town square)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BOLT, FIRE, SEGR, SEGG, SEGA, NEONC = (255, 236, 110), (250, 120, 30), (255, 60, 50), (60, 230, 90), (255, 180, 40), (240, 60, 170)

EIGHT = variant('Clocktower', 'eightyfive', 'Eightyfive (dark)', True,
    win=(20, 16, 30), view=(12, 10, 20), surf=(32, 26, 46), text=(240, 232, 244), muted=(150, 136, 170),
    accent=SEGA, selbg=(110, 40, 100), link=(250, 150, 220), visited=(200, 170, 240), pos=(110, 220, 140), neu=SEGA, neg=SEGR,
    line=(0, 0, 0), solid='#140f1e', title_on=(250, 242, 250), title_off=(100, 90, 120), shadow=(0, 0, 0), band=(24, 18, 36), road=(46, 40, 60))
FIFTY = variant('Clocktower', 'fiftyfive', 'Fiftyfive (light)', False,
    win=(246, 238, 222), view=(252, 248, 238), surf=(236, 222, 200), text=(40, 34, 40), muted=(130, 116, 112),
    accent=(210, 70, 80), selbg=(70, 110, 140), link=(40, 110, 160), visited=(140, 70, 110), pos=(60, 140, 100), neu=(210, 150, 30), neg=(200, 50, 50),
    line=(230, 216, 196), solid='#f2e6d0', title_on=(40, 34, 40), title_off=(176, 160, 150), shadow=(60, 40, 30), band=(176, 220, 214), road=(110, 104, 100))
V = (EIGHT, FIFTY)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """twin trails of fire streaking along the foot of the band, with a little lightning bolt flashing over every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out += [band_rect(n, bx0, by0, bw, yb - 5, 1.4, hexp(FIRE, 0.9 * a)), band_rect(n, bx0, by0, bw, yb - 2.4, 1.4, hexp(FIRE, 0.9 * a))]
    for b in bases:
        out.append(rect(b + 4, yb - 5.6, 5, 0.8, hexp(BOLT, 0.9 * a))); out.append(rect(b + 14, yb - 3, 5, 0.8, hexp(BOLT, 0.9 * a)))
        x = b + 12; y = yb - 15
        out.append(pth(f'M{x + 1:.2f},{y:.2f} L{x - 2:.2f},{y + 5:.2f} L{x + 0.6:.2f},{y + 5:.2f} L{x - 1.6:.2f},{y + 9:.2f} L{x + 3:.2f},{y + 4:.2f} L{x + 0.4:.2f},{y + 4:.2f} L{x + 2.6:.2f},{y:.2f} Z', fill=BOLT, op=0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """small round clock faces with real hands; the close clock has a red rim"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    rim = SEGR if kind == 'close' else ((190, 160, 90) if not hov else BOLT)
    return (circ(cx, cy, 8.2, rim, op) + circ(cx, cy, 6.6, (250, 246, 232), op)
            + ''.join(rect(cx - 0.4 + 5.2 * math.sin(k * math.pi / 2), cy - 0.4 - 5.2 * math.cos(k * math.pi / 2), 0.8, 0.8, hexp((40, 34, 40), op)) for k in range(4))
            + glyph(kind, cx, cy, 2.2, (40, 34, 40), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [rr(x + w_ - 40 + k * 9, y + 6, 7, 10, 1, (20, 16, 20), 0.9) for k in range(3)] + [rect(x + w_ - 38 + k * 9, y + 10, 3, 1.4, hexp((SEGR, SEGG, SEGA)[k], 1)) for k in range(3)]

S = dict(name='Clocktower', slug='clocktower', default='eightyfive', aliases='dark=eightyfive light=fiftyfive', variants=V,
         widget=('org.kde.clocktower.circuits', 'Circuits', '120,100,460,440'),
         font=('Kumar One', 400, 14, 'kumarone', 'KumarOne-Regular.ttf'),
         wm_font='Kumar One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Segment displays glowing on a dashboard, twin trails of fire, a stopped town clock and a bolt of lightning.',
         deco_desc='A night title band with twin fire trails along its foot and a small lightning bolt every 24 px; clock-face buttons',
         lnf_desc='A mid-80s time-travel comedy: glowing segment displays, trails of fire and lightning on a town clock.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(FIRE, 2, 0.95), (NEONC, 1, 0.8)]),
         task=focus_task(SEGA, FIRE, r=4), pop_r=4, panel_r=4,
         splash=dict(title='CLOCKTOWER', sub='right on time, give or take thirty years', style='blocks', letter=4, weight='Font.Normal', size=52),
         icon_cols=[BOLT, FIRE, SEGR, SEGG])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
