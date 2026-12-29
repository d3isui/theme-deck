"""Governess — an 1847 novel of a plain, fierce young woman: a cold charity school, a red room she is locked in as a child,
a post as governess in a brooding hall on the moors, a mysterious laugh from the attic, a fire, a wedding stopped at the
altar and a long walk across the heath. Light 'Dove' by default (dove grey, plain linen and ink), dark 'Redroom' (deep
crimson damask and candle)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
DOVE, CRIMSON, JET, LINEN, THREAD = (176, 176, 172), (120, 24, 34), (24, 22, 24), (238, 232, 218), (150, 40, 50)

DOVEV = variant('Governess', 'dove', 'Dove (light)', False,
    win=(232, 230, 224), view=(244, 242, 236), surf=(218, 216, 208), text=(30, 30, 32), muted=(106, 104, 100),
    accent=(110, 30, 40), selbg=(60, 58, 60), link=(60, 70, 100), visited=(110, 60, 70), pos=(80, 100, 70), neu=(160, 120, 50), neg=CRIMSON,
    line=(212, 210, 202), solid='#e4e2da', title_on=(30, 30, 32), title_off=(150, 148, 142), shadow=(30, 30, 30), band=(226, 224, 216), lace=(150, 148, 142))
RED = variant('Governess', 'redroom', 'Redroom (dark)', True,
    win=(42, 14, 18), view=(28, 8, 11), surf=(58, 20, 25), text=(240, 226, 216), muted=(176, 136, 130),
    accent=(230, 190, 120), selbg=(110, 30, 40), link=(230, 200, 170), visited=(220, 170, 180), pos=(170, 200, 150), neu=(230, 190, 110), neg=(250, 100, 90),
    line=(0, 0, 0), solid='#2a0a0e', title_on=(246, 232, 222), title_off=(130, 84, 84), shadow=(0, 0, 0), band=(56, 18, 24), lace=(200, 150, 140))
V = (DOVEV, RED)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a plain scalloped lace edging along the foot of the band, a pinhole in each scallop"""
    nn, x0, x1, bases = cells(n, bx0, bw, 8)
    a = 1 if active else 0.35
    yb = by0 + TT - 5
    out = [band_rect(n, bx0, by0, bw, yb - 0.6, 0.6, hexp(P['lace'], 0.8 * a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} A4,3.4 0 0,0 {b + 8:.2f},{yb:.2f}', stroke=P['lace'], sw=0.8, sop=0.9 * a))
        out.append(circ(b + 4, yb + 1, 0.6, P['lace'], a))
    return out

def btn(P, kind, st, bw, bh):
    """faceted black jet buttons; the close is a garnet"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = CRIMSON if kind == 'close' else JET
    if hov: col = mix(col, WHITE, 0.2)
    facets = ''.join(pth(f'M{cx:.2f},{cy:.2f} L{cx + 6.6 * math.cos(k * math.pi / 3):.2f},{cy + 6.6 * math.sin(k * math.pi / 3):.2f} L{cx + 6.6 * math.cos((k + 1) * math.pi / 3):.2f},{cy + 6.6 * math.sin((k + 1) * math.pi / 3):.2f} Z', fill=mix(col, WHITE, 0.08 * (k % 3)), op=op) for k in range(6))
    return circ(cx, cy, 7.6, mix(col, (120, 120, 120), 0.3), op) + facets + circ(cx - 4.2, cy - 4.4, 0.9, WHITE, op * 0.6) + glyph(kind, cx, cy, 1.8, (230, 226, 216), op, 1.2)

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 16, y + 6, 1, 9, hexp(P['lace'], 0.7)), circ(x + w_ - 15.5, y + 5, 1.2, P['lace'], 0.8)] if n == 'topright' else []

S = dict(name='Governess', slug='governess', default='dove', aliases='light=dove dark=redroom', variants=V,
         widget=('org.kde.governess.sampler', 'Sampler', '120,100,460,440'),
         font=('Lustria', 400, 15, 'lustria', 'Lustria-Regular.ttf'),
         wm_font='Lustria,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A brooding hall on the moors: dove grey and plain linen, a red damask room, jet buttons and a fire in the attic.',
         deco_desc='A dove-grey title band with plain scalloped lace along its foot; faceted jet buttons, the close a garnet',
         lnf_desc='An 1847 novel of a plain, fierce governess: dove grey, red damask, jet and the wild heath.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('lace', 1, 0.8), (CRIMSON, 1, 0.8)]),
         task=focus_task('lace', CRIMSON, r=2), pop_r=2, panel_r=2,
         splash=dict(title='Governess', sub='a long walk across the heath', style='bar', letter=3, weight='Font.Normal', size=68),
         icon_cols=[DOVE, CRIMSON, JET, LINEN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
