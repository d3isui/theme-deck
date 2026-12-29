"""Plaza — the slim white console of the motion-control years and its waiting-room menu: glossy white, soft greys, rounded
channel tiles and a calm, clear light blue that glows when you point at things. Light 'Plaza' by default on light blue,
dark 'Shadow' (the black model)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SKY, DEEPSKY, SOFT = (52, 190, 237), (0, 150, 214), (190, 194, 198)

PLAZAV = variant('Plaza', 'plaza', 'Plaza (light)', False,
    win=(246, 247, 248), view=(255, 255, 255), surf=(232, 234, 236), text=(60, 64, 68), muted=(136, 140, 146),
    accent=SKY, selbg=DEEPSKY, link=(0, 140, 210), visited=(120, 90, 200), pos=(60, 170, 80), neu=(210, 150, 0), neg=(220, 60, 50),
    line=SOFT, solid='#5cc6ec', title_on=(70, 74, 78), title_off=(160, 164, 170), shadow=(0, 60, 90), band=(250, 251, 252),
    red=(200, 50, 40), green=(40, 140, 60), yellow=(170, 120, 0), blue=(0, 120, 190), cyan=(0, 140, 170))
SHADOW = variant('Plaza', 'shadow', 'Shadow (dark)', True,
    win=(30, 32, 35), view=(20, 22, 24), surf=(44, 47, 51), text=(230, 234, 238), muted=(150, 156, 162),
    accent=SKY, selbg=(0, 130, 190), link=(90, 200, 240), visited=(180, 160, 250), pos=(110, 210, 130), neu=(240, 200, 80), neg=(240, 100, 90),
    line=(6, 6, 8), solid='#16181b', title_on=(232, 236, 240), title_off=(120, 126, 132), shadow=(0, 20, 40), band=(36, 39, 43))
V = (PLAZAV, SHADOW)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.6)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a soft grey line under the band with a faint blue glow, like a channel tile's edge"""
    nn, mx, x0, x1 = span(n, bx0, bw, 18)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    return [band_rect(n, bx0, by0, bw, by0 + TT - 1.2, 1.2, hexp(SOFT if not P['dark'] else (70, 74, 80), a)),
            band_rect(n, bx0, by0, bw, by0 + TT - 3.6, 2.4, hexp(SKY, 0.14 * a))]

def btn(P, kind, st, bw, bh):
    """soft round buttons with a grey mark; pointing at one rings it in glowing blue"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1.5
    face = (255, 255, 255) if not P['dark'] else (52, 56, 61)
    edge = (196, 200, 204) if not P['dark'] else (80, 86, 92)
    mark = (120, 126, 132) if not P['dark'] else (200, 206, 212)
    out = []
    if hov or prs:
        out.append(circ(cx, cy, 10.2, SKY, op * 0.3)); edge, mark = SKY, (0, 130, 196) if not P['dark'] else SKY
    out += [circ(cx, cy, 8.0, face, op, stroke=edge, sw=1.6, sop=op), glyph(kind, cx, cy, 2.6, mark, op, 1.6)]
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    return []

def panel_ex(P, n, x, y, w_, h_):
    return []

def task(P, name, side):
    """the focused app gets a tile's glowing blue edge"""
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=12, fill=hexp(SKY, 0.12), line=hexp(SKY, 0.9), lw=1.6)
    if name == 'hover':
        return dict(borders=task_borders(side, 10, 10), r=12, fill=hexp(SKY, 0.08), line=hexp(SKY, 0.5), lw=1.2)
    return None

S = dict(name='Plaza', slug='plaza', default='plaza', aliases='light=plaza dark=shadow', variants=V,
         widget=('org.kde.plaza.channels', 'Channels', '120,100,440,420'),
         font=('Quicksand', 600, 15, 'quicksand', 'Quicksand[wght].ttf'),
         wm_font='Quicksand,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Glossy white, soft greys, rounded channel tiles and a calm glowing light blue.',
         deco_desc='A clean white title band with a soft grey edge; round white buttons that ring in blue when you point at them',
         lnf_desc='The slim white console and its calm waiting-room menu.',
         geo=dict(title_edge=(5, 9), edges=(18, 26), bw=22, spacing=6, rtop=18, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=18, panel_r=22, lw=1.6,
         splash=dict(title='plaza', sub='press A to continue', style='dots', letter=2, weight='Font.DemiBold', size=76),
         icon_cols=[SKY, (150, 156, 162), (60, 170, 80), (220, 60, 50)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
