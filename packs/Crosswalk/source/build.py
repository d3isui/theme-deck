"""Crosswalk — a 1969 swansong recorded at a studio on a quiet London street: a summer morning, a black-and-white zebra
crossing under leafy trees, amber globes blinking on striped poles, a white car parked on the kerb, and a long medley side
of songs running one into the next. Light 'Summermorning' by default (sky blue, leaf green, road grey and white), dark
'Studiotwo' (late in the control room)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
AMBERX, ROADX, LEAFX, SKYX, ZEBRA = (250, 170, 40), (96, 98, 100), (90, 130, 70), (150, 190, 220), (246, 246, 242)

SUMM = variant('Crosswalk', 'summermorning', 'Summermorning (light)', False,
    win=(238, 240, 238), view=(248, 249, 248), surf=(222, 226, 222), text=(30, 34, 34), muted=(104, 110, 110),
    accent=(60, 110, 160), selbg=(60, 80, 90), link=(40, 100, 160), visited=(110, 70, 110), pos=(70, 120, 60), neu=(200, 140, 20), neg=(180, 60, 40),
    line=(218, 222, 218), solid='#e4e8e4', title_on=(30, 34, 34), title_off=(150, 156, 156), shadow=(20, 30, 30), band=(232, 236, 234), road=ROADX)
STUDIO = variant('Crosswalk', 'studiotwo', 'Studiotwo (dark)', True,
    win=(30, 30, 28), view=(18, 18, 17), surf=(42, 42, 39), text=(232, 230, 222), muted=(144, 140, 130),
    accent=AMBERX, selbg=(90, 70, 30), link=(200, 200, 180), visited=(200, 170, 170), pos=(160, 190, 140), neu=AMBERX, neg=(230, 100, 80),
    line=(0, 0, 0), solid='#1c1c1a', title_on=(236, 234, 226), title_off=(100, 98, 90), shadow=(0, 0, 0), band=(36, 36, 33), road=(60, 60, 58))
V = (SUMM, STUDIO)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a zebra crossing along the foot of the band: white stripes on road grey, one every 8 px"""
    nn, x0, x1, bases = cells(n, bx0, bw, 8)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 6, 6, hexp(P['road'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases: out.append(rect(b + 1, yb - 5, 4, 4, hexp(ZEBRA, 0.95 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """amber crossing globes; the close globe glows hotter"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = (250, 120, 30) if kind == 'close' else AMBERX
    if hov: col = mix(col, WHITE, 0.3)
    return (circ(cx, cy, 9.4, col, op * 0.2) + circ(cx, cy, 7, col, op) + circ(cx - 2.2, cy - 2.6, 2, WHITE, op * 0.55)
            + glyph(kind, cx, cy, 2, (70, 40, 10), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 9, 3.6, AMBERX, 0.9)] if n == 'topright' else []

S = dict(name='Crosswalk', slug='crosswalk', default='summermorning', aliases='light=summermorning dark=studiotwo', variants=V,
         widget=('org.kde.crosswalk.crossing', 'Crossing', '120,100,460,440'),
         font=('Instrument Sans', 600, 14, 'instrumentsans', 'InstrumentSans[wdth,wght].ttf'),
         wm_font='Instrument Sans,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A summer morning on a quiet London street: a zebra crossing under leafy trees and amber globes on striped poles.',
         deco_desc='A pale title band with a zebra crossing along its foot, white stripes on road grey; amber crossing-globe buttons',
         lnf_desc='A 1969 swansong from a London studio street: a zebra crossing, leafy trees and blinking amber globes.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('road', 2, 0.9), (AMBERX, 1, 0.8)]),
         task=focus_task('road', AMBERX, r=4), pop_r=4, panel_r=4,
         splash=dict(title='crosswalk', sub='one more take, then out for some air', style='bar', letter=6, weight='Font.DemiBold', size=60),
         icon_cols=[AMBERX, ROADX, LEAFX, SKYX])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
