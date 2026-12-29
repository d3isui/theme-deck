"""Wispgate — a 90s supernatural-brawler anime mood: a delinquent in a school blazer who died once and came back as a
detective for the other side, street fights after class, a tournament on a haunted island, spirit-world gates, demon
realms and glowing wisps of energy. Dark 'Underworld' by default (deep spirit teal, wisp cyan and a hot orange), light
'Schoolyard' (pale concrete, blazer navy and grass green)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
WISP, SPIRIT, HOTOR, BLAZER, GATEW = (120, 240, 230), (20, 60, 66), (250, 110, 40), (40, 50, 100), (170, 40, 40)

UNDER = variant('Wispgate', 'underworld', 'Underworld (dark)', True,
    win=(14, 30, 34), view=(8, 18, 21), surf=(22, 44, 50), text=(226, 244, 240), muted=(120, 160, 160),
    accent=WISP, selbg=(30, 90, 96), link=(150, 230, 230), visited=(200, 170, 220), pos=(150, 230, 160), neu=(240, 200, 90), neg=HOTOR,
    line=(0, 0, 0), solid='#0e1e22', title_on=(232, 248, 244), title_off=(84, 120, 122), shadow=(0, 0, 0), band=(16, 36, 40), flame=WISP)
SCHOOL = variant('Wispgate', 'schoolyard', 'Schoolyard (light)', False,
    win=(232, 234, 230), view=(244, 245, 242), surf=(216, 220, 214), text=(26, 30, 50), muted=(104, 110, 120),
    accent=BLAZER, selbg=(40, 50, 100), link=(40, 70, 150), visited=(110, 60, 110), pos=(60, 130, 60), neu=(200, 140, 30), neg=(200, 60, 30),
    line=(218, 220, 214), solid='#e4e6e2', title_on=(26, 30, 50), title_off=(150, 154, 160), shadow=(20, 30, 50), band=(226, 228, 222), flame=(40, 170, 170))
V = (UNDER, SCHOOL)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """small spirit wisps, teardrop flames with a trailing tail, floating along the foot of the band, one every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 6
    out = []
    for b in bases:
        i = int(round((b - bx0) / 24)); cx = b + 12; cy = yb - (i % 2) * 2.4
        out.append(pth(f'M{cx - 2.8:.2f},{cy:.2f} Q{cx - 2.8:.2f},{cy + 3:.2f} {cx:.2f},{cy + 3:.2f} Q{cx + 2.8:.2f},{cy + 3:.2f} {cx + 2.8:.2f},{cy:.2f} Q{cx + 2:.2f},{cy - 3:.2f} {cx + 3.6:.2f},{cy - 6:.2f} Q{cx - 1:.2f},{cy - 4:.2f} {cx - 2.8:.2f},{cy:.2f} Z', fill=P['flame'], op=0.9 * a))
        out.append(circ(cx - 0.4, cy + 0.8, 1, WHITE, 0.8 * a))
    return out

def btn(P, kind, st, bw, bh):
    """glowing spirit orbs with a bright core; close burns hot orange"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = HOTOR if kind == 'close' else P['flame']
    if hov: col = mix(col, WHITE, 0.35)
    return (circ(cx, cy, 8.4, col, op * 0.22) + circ(cx, cy, 6.4, col, op) + circ(cx - 1.4, cy - 1.4, 2.4, mix(col, WHITE, 0.7), op)
            + glyph(kind, cx, cy, 1.6, (10, 30, 34), op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 10, 3.4, P['flame'], 0.3), circ(x + w_ - 10, y + 10, 2, P['flame'], 0.95)] if n == 'topright' else []

S = dict(name='Wispgate', slug='wispgate', default='underworld', aliases='dark=underworld light=schoolyard', variants=V,
         widget=('org.kde.wispgate.crossroads', 'Crossroads', '120,100,460,440'),
         font=('New Rocker', 400, 15, 'newrocker', 'NewRocker-Regular.ttf'),
         wm_font='New Rocker,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A delinquent detective for the other side: street fights after class, a haunted-island tournament and spirit-world gates.',
         deco_desc='A spirit-teal title band with small floating wisps along its foot, one every 24 px; glowing spirit-orb buttons',
         lnf_desc='A 90s supernatural-brawler mood: school blazers, spirit-world gates, demon realms and glowing wisps.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('flame', 2, 0.9), (HOTOR, 1, 0.8)]),
         task=focus_task('flame', HOTOR, r=4), pop_r=4, panel_r=4,
         splash=dict(title='Wispgate', sub='back from the other side before the bell', style='dots', letter=2, weight='Font.Normal', size=70),
         icon_cols=[WISP, SPIRIT, HOTOR, BLAZER])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
