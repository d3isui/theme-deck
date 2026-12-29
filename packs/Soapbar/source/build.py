"""Soapbar — an insomniac office worker, his flat-pack catalogue apartment, and the charismatic soap salesman who talks him
into something much darker: a bar of pink soap, grimy basement greens, flickering fluorescent light, cut-along coupon
lines and catalogue labels, and a single frame that flashes by too fast to see. Dark 'Basement' by default, light
'Catalogue' (clean flat-pack white and birch)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SOAP, SOAP_D, GRIME, FLUO, BIRCH, BRUISE = (240, 150, 170), (200, 100, 124), (70, 80, 62), (210, 240, 200), (226, 206, 168), (150, 40, 50)

BASE = variant('Soapbar', 'basement', 'Basement (dark)', True,
    win=(26, 28, 24), view=(16, 17, 14), surf=(38, 42, 36), text=(222, 226, 214), muted=(132, 140, 124),
    accent=SOAP, selbg=(110, 50, 66), link=(200, 230, 190), visited=(230, 160, 170), pos=(150, 200, 140), neu=(220, 200, 120), neg=(220, 70, 80),
    line=(0, 0, 0), solid='#1a1c18', title_on=(232, 236, 222), title_off=(100, 108, 96), shadow=(0, 0, 0), band=(34, 37, 32), cut=(150, 160, 140))
CAT = variant('Soapbar', 'catalogue', 'Catalogue (light)', False,
    win=(244, 242, 238), view=(252, 251, 249), surf=(232, 228, 220), text=(30, 30, 30), muted=(110, 108, 104),
    accent=SOAP_D, selbg=(60, 60, 60), link=(40, 80, 150), visited=(140, 60, 90), pos=(60, 120, 60), neu=(180, 130, 30), neg=BRUISE,
    line=(206, 200, 190), solid='#e2ceaa', title_on=(30, 30, 30), title_off=(160, 158, 154), shadow=(20, 20, 20), band=(236, 232, 224), cut=(140, 136, 128))
V = (BASE, CAT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a cut-along coupon line along the foot: dashes every 6 px with a tiny barcode every 24"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 3
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    out = []
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 3.6 > x1: continue
        out.append(rect(t, y, 3.6, 0.9, hexp(P['cut'], 0.9 * a)))
        if int(round((t - origin) / 6)) % 4 == 1:
            for j, w in enumerate((0.6, 0.4, 0.9, 0.4, 0.6, 0.9)):
                if t + 1 + j * 1.4 + w <= x1: out.append(rect(t + 1 + j * 1.4, y - 7, w, 4.4, hexp(P['cut'], 0.8 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """bars of pink soap, rounded and embossed; the close bar is bruised red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = BRUISE if kind == 'close' else SOAP
    if hov: col = mix(col, WHITE, 0.25)
    return (rr(cx - 9, cy - 6.4, 18, 12.8, 5, mix(col, (0, 0, 0), 0.25), op) + rr(cx - 8.4, cy - 6.8, 16.8, 12, 4.6, col, op)
            + rr(cx - 5.6, cy - 4.4, 11.2, 7.2, 3, mix(col, WHITE, 0.2), op * 0.7) + glyph(kind, cx, cy - 0.6, 1.7, mix(col, (0, 0, 0), 0.5), op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    """a scissors cut mark at the top-left of popups"""
    if n != 'topleft': return []
    return [circ(x + 8, y + 8, 2, P['cut'], 0.7), circ(x + 8, y + 14, 2, P['cut'], 0.7), pth(f'M{x + 9:.2f},{y + 9:.2f} L{x + 20:.2f},{y + 13:.2f} M{x + 9:.2f},{y + 13:.2f} L{x + 20:.2f},{y + 9:.2f}', stroke=P['cut'], sw=0.8, sop=0.7)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(SOAP, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=2, fill=hexp(SOAP, 0.16), extra=pill_extra(side, hexp(SOAP_D), 2, 1))
    return None

S = dict(name='Soapbar', slug='soapbar', default='basement', aliases='dark=basement light=catalogue', variants=V,
         widget=('org.kde.soapbar.soap', 'Soap', '120,100,460,420'),
         font=('Cutive Mono', 400, 13, 'cutivemono', 'CutiveMono-Regular.ttf'),
         wm_font='Cutive Mono,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A bar of pink soap, grimy basement greens, flickering fluorescent light, coupon lines and catalogue labels.',
         deco_desc='A grimy title band over a cut-along coupon line with tiny barcodes; pink soap-bar buttons, the close bruised red',
         lnf_desc='An insomniac office worker, a flat-pack apartment and a soap salesman with a dark idea.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='soapbar', sub='can\u2019t sleep', style='bar', letter=10, weight='Font.Normal', size=58),
         icon_cols=[SOAP, GRIME, FLUO, BIRCH])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
