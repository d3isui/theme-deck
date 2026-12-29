"""Knothole — a 1960 novel of a 1930s Alabama childhood: a sleepy town in heavy summer heat, front porches and picket
fences, a shuttered house nobody visits, small gifts left in the knothole of an old oak (twine, carved soap, a broken
watch), a courthouse balcony and a father who sits up all night at the jail door. Light 'Summer' by default (dusty gold
and whitewash), dark 'Porchnight' (cicada night, lamp on the porch)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
DUSTK, WASH, OAKK, PORCHL, TWINE = (220, 190, 130), (240, 236, 224), (110, 80, 54), (250, 210, 130), (190, 160, 110)

SUMK = variant('Knothole', 'summer', 'Summer (light)', False,
    win=(244, 236, 216), view=(250, 246, 234), surf=(232, 220, 194), text=(50, 38, 26), muted=(128, 110, 86),
    accent=(150, 90, 40), selbg=(100, 76, 50), link=(60, 90, 120), visited=(110, 70, 80), pos=(90, 120, 60), neu=(190, 140, 40), neg=(170, 60, 40),
    line=(228, 216, 190), solid='#efe2c4', title_on=(50, 38, 26), title_off=(170, 156, 132), shadow=(70, 50, 30), band=(240, 228, 200), picket=WASH, rail=(180, 160, 128))
PORCH = variant('Knothole', 'porchnight', 'Porchnight (dark)', True,
    win=(28, 26, 22), view=(18, 16, 14), surf=(40, 37, 31), text=(238, 228, 206), muted=(150, 138, 116),
    accent=PORCHL, selbg=(90, 70, 40), link=(220, 200, 160), visited=(200, 170, 170), pos=(160, 190, 130), neu=PORCHL, neg=(220, 110, 80),
    line=(0, 0, 0), solid='#1c1a16', title_on=(242, 232, 210), title_off=(104, 96, 82), shadow=(0, 0, 0), band=(32, 30, 25), picket=(110, 104, 92), rail=(80, 74, 64))
V = (SUMK, PORCH)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a whitewashed picket fence along the foot of the band, one pointed picket every 8 px on two rails"""
    nn, x0, x1, bases = cells(n, bx0, bw, 8)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out += [band_rect(n, bx0, by0, bw, yb - 7, 1.2, hexp(P['rail'], a)), band_rect(n, bx0, by0, bw, yb - 3, 1.2, hexp(P['rail'], a))]
    for b in bases:
        out.append(pth(f'M{b + 2:.2f},{yb:.2f} L{b + 2:.2f},{yb - 9:.2f} L{b + 4:.2f},{yb - 11:.2f} L{b + 6:.2f},{yb - 9:.2f} L{b + 6:.2f},{yb:.2f} Z', fill=P['picket'], op=a, stroke=P['rail'], sw=0.5, sop=0.8 * a))
    return out

def btn(P, kind, st, bw, bh):
    """oak knots: a dark oval knot ringed with grain; close has a red twine bow tied round it"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    wood = mix(OAKK, WHITE, 0.25) if hov else OAKK
    out = (circ(cx, cy, 8.4, wood, op) + f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="6.4" ry="5.2" style="fill:none;stroke:{hx(mix(wood, (0, 0, 0), 0.3))};stroke-width:0.8;stroke-opacity:{op:.2f}"/>'
           + f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="4.2" ry="3.2" style="fill:{hx((40, 26, 16))};fill-opacity:{op:.2f}"/>' + glyph(kind, cx, cy, 1.6, TWINE, op, 1.2))
    if kind == 'close': out += pth(f'M{cx - 8:.2f},{cy + 6:.2f} L{cx + 8:.2f},{cy + 6:.2f}', stroke=(190, 50, 40), sw=1.4, sop=op)
    return out

def pop_ex(P, n, x, y, w_, h_):
    return [pth(f'M{x + w_ - 20:.2f},{y + 8:.2f} Q{x + w_ - 14:.2f},{y + 14:.2f} {x + w_ - 8:.2f},{y + 8:.2f}', stroke=TWINE, sw=1.2, sop=0.85)] if n == 'topright' else []

S = dict(name='Knothole', slug='knothole', default='summer', aliases='light=summer dark=porchnight', variants=V,
         widget=('org.kde.knothole.oak', 'Oak', '120,100,460,440'),
         font=('Goudy Bookletter 1911', 400, 15, 'goudybookletter', 'GoudyBookletter1911.ttf'),
         wm_font='Goudy Bookletter 1911,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A sleepy Alabama town in 1930s summer heat: porches, picket fences and small gifts left in an old oak\'s knothole.',
         deco_desc='A dusty-gold title band with a whitewashed picket fence along its foot; oak-knot buttons',
         lnf_desc='A 1930s Southern childhood: summer heat, front porches, picket fences and an old oak with a knothole.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=3, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('rail', 2, 0.9), ('picket', 1, 0.9)]),
         task=focus_task('rail', OAKK, r=3), pop_r=3, panel_r=3,
         splash=dict(title='Knothole', sub='somebody left something in the oak', style='dots', letter=3, weight='Font.Normal', size=68),
         icon_cols=[DUSTK, WASH, OAKK, PORCHL])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
