"""Pasteup — a late-40s neorealist picture of postwar Rome: a man with a ladder and a paste bucket pasting film posters on
city walls, the bicycle he needs for the job, crowded trams, a pawnshop stacked with linen, rain at a football stadium and
a long walk home holding his son's hand. Light 'Neorealist' by default (grey paper, soot and one faded poster colour), dark
'Nightrome' (wet cobbles under street lamps)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SOOT, PAPERP, FADER, PASTE, COBBLE = (44, 44, 42), (226, 222, 210), (176, 76, 60), (240, 236, 220), (120, 118, 112)

NEO = variant('Pasteup', 'neorealist', 'Neorealist (light)', False,
    win=(226, 224, 216), view=(240, 238, 232), surf=(210, 208, 198), text=(34, 34, 32), muted=(110, 108, 102),
    accent=FADER, selbg=(70, 70, 68), link=(70, 80, 110), visited=(110, 70, 70), pos=(80, 110, 70), neu=(170, 130, 50), neg=(170, 60, 40),
    line=(206, 204, 196), solid='#dedcd2', title_on=(34, 34, 32), title_off=(150, 148, 140), shadow=(30, 30, 30), band=(218, 216, 206), scrap=(200, 196, 182))
NIGHTR = variant('Pasteup', 'nightrome', 'Nightrome (dark)', True,
    win=(28, 28, 27), view=(16, 16, 15), surf=(40, 40, 38), text=(228, 224, 214), muted=(140, 136, 128),
    accent=(220, 180, 110), selbg=(80, 76, 70), link=(200, 200, 190), visited=(200, 160, 150), pos=(160, 190, 140), neu=(220, 190, 110), neg=(220, 100, 80),
    line=(0, 0, 0), solid='#1c1c1b', title_on=(232, 228, 218), title_off=(98, 96, 90), shadow=(0, 0, 0), band=(32, 32, 30), scrap=(70, 68, 64))
V = (NEO, NIGHTR)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """scraps of old pasted posters along the foot of the band, overlapping and slightly crooked, one faded red among them"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        out.append(f'<g transform="rotate(-3 {b + 6:.2f} {yb - 4:.2f})">' + rect(b + 1, yb - 8, 10, 7, hexp(P['scrap'], a)) + rect(b + 3, yb - 6, 6, 1, hexp(P['muted'], 0.6 * a)) + '</g>')
        out.append(f'<g transform="rotate(2 {b + 17:.2f} {yb - 4:.2f})">' + rect(b + 12, yb - 9, 10, 8, hexp(mix(FADER, P['band'], 0.35), a)) + rect(b + 14, yb - 7, 6, 1.2, hexp(PASTE, 0.7 * a)) + '</g>')
    return out

def btn(P, kind, st, bw, bh):
    """round chrome bicycle bells with a little thumb lever; the close bell is enamelled faded red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    body = FADER if kind == 'close' else (190, 192, 196)
    if hov: body = mix(body, WHITE, 0.35)
    return (rect(cx + 5, cy - 8, 4, 1.6, hexp((90, 90, 92), op)) + circ(cx, cy, 7.8, mix(body, (0, 0, 0), 0.25), op) + circ(cx, cy - 0.6, 7, body, op)
            + circ(cx - 2.4, cy - 3, 1.8, WHITE, op * 0.7) + glyph(kind, cx, cy, 1.8, (30, 30, 30), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [f'<g transform="rotate(-4 {x + w_ - 18:.2f} {y + 11:.2f})">' + rect(x + w_ - 26, y + 6, 16, 10, hexp(mix(FADER, P['band'], 0.3), 0.9)) + '</g>'] if n == 'topright' else []

S = dict(name='Pasteup', slug='pasteup', default='neorealist', aliases='light=neorealist dark=nightrome', variants=V,
         widget=('org.kde.pasteup.hoarding', 'Hoarding', '120,100,460,440'),
         font=('Quattrocento', 700, 14, 'quattrocento', 'Quattrocento-Bold.ttf'),
         wm_font='Quattrocento,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Postwar Rome in grey: posters pasted on city walls, a ladder and paste bucket, a bicycle and crowded trams.',
         deco_desc='A grey-paper title band with crooked scraps of old pasted posters along its foot; bicycle-bell buttons',
         lnf_desc='A late-40s neorealist picture of postwar Rome: posters on walls, a bicycle and a long walk home.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('scrap', 2, 0.95), (FADER, 1, 0.7)]),
         task=focus_task('muted', FADER, r=2), pop_r=2, panel_r=2,
         splash=dict(title='Pasteup', sub='one more wall before dark', style='bar', letter=4, weight='Font.Bold', size=64),
         icon_cols=[SOOT, PAPERP, FADER, COBBLE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
