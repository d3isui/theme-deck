"""Rainbanner — a 1950s black-and-white epic of a farming village that hires wandering swordsmen to defend its harvest:
mud, thatch, rice paddies, tall cloth banners snapping on poles and a last battle in pouring rain. Dark 'Monsoon' by default
(charcoal, rain and wet ink), light 'Harvest' (rice-paper white, ink and one red seal)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INK, PAPER, SEAL, MUD, ASH = (24, 24, 22), (238, 234, 222), (176, 40, 32), (90, 80, 66), (150, 148, 140)

MONS = variant('Rainbanner', 'monsoon', 'Monsoon (dark)', True,
    win=(30, 30, 29), view=(18, 18, 17), surf=(42, 42, 40), text=(226, 224, 216), muted=(140, 138, 130),
    accent=(210, 206, 194), selbg=(80, 78, 72), link=(200, 200, 190), visited=(200, 170, 160), pos=(160, 190, 150), neu=(210, 190, 120), neg=(220, 90, 70),
    line=(0, 0, 0), solid='#1c1c1b', title_on=(236, 234, 226), title_off=(96, 94, 90), shadow=(0, 0, 0), band=(26, 26, 25), stroke=ASH)
HARV = variant('Rainbanner', 'harvest', 'Harvest (light)', False,
    win=(236, 232, 220), view=(246, 243, 234), surf=(224, 218, 202), text=(24, 24, 22), muted=(110, 106, 98),
    accent=SEAL, selbg=(60, 58, 54), link=(60, 60, 90), visited=(110, 60, 60), pos=(70, 100, 60), neu=(160, 120, 40), neg=SEAL,
    line=(212, 206, 190), solid='#ebe6d8', title_on=(24, 24, 22), title_off=(160, 154, 142), shadow=(40, 36, 30), band=(240, 236, 224), stroke=(60, 58, 54))
V = (MONS, HARV)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """hard slanting rain brushed down the foot of the band in dry ink strokes"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.3
    yb = by0 + TT
    out = []
    for b in bases:
        for dx, y0, ln, w in ((2, 11, 8, 0.9), (7, 8, 5, 0.6)):
            out.append(pth(f'M{b + dx + 2.2:.2f},{yb - y0:.2f} L{b + dx:.2f},{yb - y0 + ln:.2f}', stroke=P['stroke'], sw=w, sop=0.7 * a))
    if nn in ('topleft', 'top', 'topright'):
        out.append(band_rect(n, bx0, by0, bw, yb - 2, 2, hexp(P['stroke'], 0.6 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """square ink seals; the close seal is stamped in red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    col = SEAL if kind == 'close' else (P['text'] if not P['dark'] else (206, 202, 190))
    if hov: col = mix(col, WHITE if P['dark'] else SEAL, 0.3)
    return (rr(cx - 7.6, cy - 7.6, 15.2, 15.2, 1.4, col, op) + rr(cx - 5.8, cy - 5.8, 11.6, 11.6, 0.6, None, op, stroke=P['band'], sw=0.8, sop=op)
            + glyph(kind, cx, cy, 2.2, P['band'], op, 1.5))

def pop_ex(P, n, x, y, w_, h_):
    return [rr(x + w_ - 20, y + 6, 10, 10, 1, SEAL, 0.85)] if n == 'topright' else []

S = dict(name='Rainbanner', slug='rainbanner', default='monsoon', aliases='dark=monsoon light=harvest', variants=V,
         widget=('org.kde.rainbanner.village', 'Village', '120,100,460,440'),
         font=('Grenze', 600, 15, 'grenze', 'Grenze[wght].ttf'),
         wm_font='Grenze,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A black-and-white farming village defended in the rain: mud, thatch, tall cloth banners and wet ink.',
         deco_desc='A charcoal title band with hard slanting rain brushed along its foot in dry ink; square seal buttons, the close in red',
         lnf_desc='A 1950s black-and-white epic: a village, its harvest, banners on poles and a battle in pouring rain.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=1, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('stroke', 2, 0.8), (SEAL, 1, 0.8)]),
         task=focus_task('stroke', SEAL, r=1), pop_r=1, panel_r=1,
         splash=dict(title='Rainbanner', sub='hold the village till the rain stops', style='bar', letter=4, weight='Font.DemiBold', size=66),
         icon_cols=[INK, PAPER, SEAL, ASH])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
