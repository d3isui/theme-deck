"""Inkflag — a 2000 Atlanta hip-hop record that pushed southern rap into psychedelic funk, drum and bass and gospel at
once: bold black-and-white ink stripes, a funky imaginary underground nation, trunk-rattling bass,
loud colourful clothes and a mothership's worth of strange ideas. Dark 'Inkstripe' by default (black and white with a
hot red spark), light 'Bleached' (white ground, black ink)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INKF, WHITEF, SPARKF, CHROMEF, PURPF = (16, 16, 16), (244, 244, 240), (230, 40, 50), (190, 196, 204), (130, 60, 200)

INKS = variant('Inkflag', 'inkstripe', 'Inkstripe (dark)', True,
    win=(18, 18, 18), view=(8, 8, 8), surf=(30, 30, 30), text=(240, 240, 236), muted=(140, 140, 136),
    accent=SPARKF, selbg=(110, 30, 34), link=(220, 220, 216), visited=(200, 170, 220), pos=(150, 220, 150), neu=(240, 200, 80), neg=SPARKF,
    line=(0, 0, 0), solid='#121212', title_on=(244, 244, 240), title_off=(96, 96, 94), shadow=(0, 0, 0), band=(14, 14, 14), stripe=WHITEF)
BLEACH = variant('Inkflag', 'bleached', 'Bleached (light)', False,
    win=(240, 240, 236), view=(250, 250, 248), surf=(226, 226, 222), text=(14, 14, 14), muted=(104, 104, 100),
    accent=SPARKF, selbg=(40, 40, 40), link=(40, 40, 60), visited=(100, 60, 110), pos=(40, 130, 60), neu=(180, 130, 30), neg=SPARKF,
    line=(222, 222, 218), solid='#f0f0ec', title_on=(14, 14, 14), title_off=(150, 150, 146), shadow=(10, 10, 10), band=(246, 246, 242), stripe=INKF)
V = (INKS, BLEACH)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """bold black-and-white stripes along the foot of the band with a small speaker cone riding over every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out += [band_rect(n, bx0, by0, bw, yb - 6, 1.6, hexp(P['stripe'], a)), band_rect(n, bx0, by0, bw, yb - 2.6, 1.6, hexp(P['stripe'], a))]
    for b in bases:
        out.append(circ(b + 12, yb - 11, 3.2, None, a, stroke=P['stripe'], sw=0.9, sop=a) + circ(b + 12, yb - 11, 1.2, P['stripe'], a))
    return out

def btn(P, kind, st, bw, bh):
    """subwoofer cones: a black cone in a chrome surround with a dust cap; close has a red cap"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    cap = SPARKF if kind == 'close' else (60, 60, 64)
    if hov: cap = mix(cap, WHITE, 0.3)
    return (circ(cx, cy, 8.4, CHROMEF, op) + circ(cx, cy, 7, INKF, op) + circ(cx, cy, 4.6, None, op, stroke=(60, 60, 60), sw=0.6, sop=op)
            + circ(cx, cy, 4.4, cap, op) + glyph(kind, cx, cy, 1.9, WHITEF, op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 10, 2.4, SPARKF, 0.95)] if n == 'topright' else []

S = dict(name='Inkflag', slug='inkflag', default='inkstripe', aliases='dark=inkstripe light=bleached', variants=V,
         widget=('org.kde.inkflag.mothership', 'Mothership', '120,100,460,440'),
         font=('Familjen Grotesk', 700, 14, 'familjen', 'FamiljenGrotesk[wght].ttf'),
         wm_font='Familjen Grotesk,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Bold black-and-white ink stripes, a funky imaginary underground nation, trunk-rattling bass and a mothership of ideas.',
         deco_desc='A black title band with bold white stripes along its foot and a small speaker cone every 24 px; subwoofer-cone buttons',
         lnf_desc='A 2000 Atlanta hip-hop record gone psychedelic: stark black-and-white stripes, bass and a red spark.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('stripe', 2, 0.95), (SPARKF, 1, 0.9)]),
         task=focus_task('stripe', SPARKF, r=0, alpha=0.1), pop_r=0, panel_r=0,
         splash=dict(title='INKFLAG', sub='bass in the trunk, ink in the stripes', style='blocks', letter=4, weight='Font.Bold', size=60),
         icon_cols=[INKF, WHITEF, SPARKF, CHROMEF])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
