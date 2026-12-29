"""Whiteshirt — a 1975 debut that fused street poetry and rock: a plain black-and-white photograph taken in soft window
light against a bare white wall, a crisp white shirt, a dark jacket slung over one shoulder, a thin ribbon at the collar,
and a triangle of daylight falling across the wall. Light 'Daylight' by default (white wall, soft greys and black),
dark 'Negative' (the same picture as a film negative)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
WALLW, GREYW, JACKET, SILVER, SHADW = (244, 242, 238), (170, 168, 164), (24, 24, 26), (200, 200, 198), (210, 208, 204)

DAY = variant('Whiteshirt', 'daylight', 'Daylight (light)', False,
    win=(240, 238, 234), view=(250, 249, 246), surf=(226, 224, 220), text=(20, 20, 20), muted=(110, 108, 104),
    accent=(40, 40, 40), selbg=(60, 60, 60), link=(60, 60, 80), visited=(90, 70, 80), pos=(70, 100, 70), neu=(150, 120, 60), neg=(150, 50, 50),
    line=(220, 218, 214), solid='#efedea', title_on=(20, 20, 20), title_off=(156, 154, 150), shadow=(20, 20, 20), band=(244, 242, 238), seam=GREYW)
NEG = variant('Whiteshirt', 'negative', 'Negative (dark)', True,
    win=(26, 26, 28), view=(14, 14, 16), surf=(38, 38, 40), text=(232, 232, 228), muted=(140, 140, 136),
    accent=(220, 220, 216), selbg=(80, 80, 80), link=(200, 200, 210), visited=(190, 180, 190), pos=(170, 200, 170), neu=(210, 190, 130), neg=(220, 110, 100),
    line=(0, 0, 0), solid='#1a1a1c', title_on=(236, 236, 232), title_off=(96, 96, 94), shadow=(0, 0, 0), band=(30, 30, 32), seam=(110, 110, 108))
V = (DAY, NEG)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a shirt seam along the foot of the band: a fold line with a row of small running stitches beside it"""
    nn, x0, x1, bases = cells(n, bx0, bw, 6)
    a = 1 if active else 0.35
    yb = by0 + TT - 4
    out = [band_rect(n, bx0, by0, bw, yb, 0.8, hexp(P['seam'], 0.8 * a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases: out.append(rect(b + 1, yb - 2.6, 3, 0.8, hexp(P['seam'], 0.9 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """photographic grey-card chips: light, middle and — for close — solid black"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    tone = {'minimize': (220, 218, 214), 'close': JACKET}.get(kind, (150, 148, 144))
    if hov: tone = mix(tone, WHITE, 0.25) if kind != 'close' else (70, 70, 72)
    return rr(cx - 7.6, cy - 7.6, 15.2, 15.2, 0.6, tone, op, stroke=(60, 60, 60), sw=0.6, sop=op * 0.6) + glyph(kind, cx, cy, 2, WHITE if kind == 'close' else (20, 20, 20), op, 1.3)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 4:.2f},{y + 3:.2f} L{x + w_ - 4:.2f},{y + 14:.2f} L{x + w_ - 14:.2f},{y + 3:.2f} Z', fill=P['seam'], op=0.3)]

S = dict(name='Whiteshirt', slug='whiteshirt', default='daylight', aliases='light=daylight dark=negative', variants=V,
         widget=('org.kde.whiteshirt.window', 'Wallwindow', '120,100,460,440'),
         font=('Cutive', 400, 14, 'cutive', 'Cutive-Regular.ttf'),
         wm_font='Cutive,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A plain black-and-white photograph in soft window light: a white shirt, a dark jacket and a triangle of daylight on a wall.',
         deco_desc='A white-wall title band with a shirt seam and running stitches along its foot; grey-card chip buttons, the close black',
         lnf_desc='A 1975 debut of street poetry and rock: black and white, soft window light, a white shirt and a dark jacket.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('seam', 1, 0.8)]),
         task=focus_task('seam', 'text', r=0, alpha=0.12, mh=2), pop_r=0, panel_r=0,
         splash=dict(title='whiteshirt', sub='light from the window, nothing else', style='bar', letter=4, weight='Font.Normal', size=56),
         icon_cols=[WALLW, GREYW, JACKET, SILVER])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
