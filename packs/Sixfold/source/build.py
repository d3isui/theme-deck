"""Sixfold — the thirty-two-bit disc console with the six-button pad: glossy black plastic with a chrome bevel, a round disc
lid, and a row of domed buttons in six colours. Dark 'Black' by default; light 'Grey' (the earlier pale-grey shell) on a
deep blue desktop."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SIX = [(160, 121, 216), (76, 134, 232), (56, 182, 160), (232, 72, 72), (242, 194, 27), (63, 184, 90)]   # X Y Z / A B C
LILAC, BLUE6, TEAL, RED6, YEL6, GRN6 = SIX

BLACK = variant('Sixfold', 'black', 'Black (dark)', True,
    win=(30, 30, 34), view=(20, 20, 23), surf=(44, 44, 50), text=(234, 234, 238), muted=(150, 150, 160),
    accent=(100, 140, 240), selbg=(60, 92, 190), link=(122, 162, 250), visited=(192, 152, 240), pos=(110, 210, 130), neu=(242, 200, 60),
    neg=(240, 90, 90), line=(6, 6, 8), solid='#151518', title_on=(238, 238, 242), title_off=(120, 120, 128), shadow=(0, 0, 0),
    band_top=(58, 58, 64), band_bot=(26, 26, 30), chrome=(150, 150, 158))
GREYV = variant('Sixfold', 'grey', 'Grey (light)', False,
    win=(214, 213, 210), view=(232, 231, 229), surf=(198, 197, 194), text=(30, 30, 36), muted=(100, 100, 108),
    accent=(44, 86, 184), selbg=(44, 86, 184), link=(44, 86, 184), visited=(130, 60, 170), pos=(30, 130, 60), neu=(170, 120, 0),
    neg=(200, 50, 50), line=(110, 109, 106), solid='#24489c', title_on=(28, 28, 34), title_off=(130, 130, 136), shadow=(20, 30, 70),
    band_top=(230, 229, 227), band_bot=(200, 199, 196), chrome=(255, 255, 255))
V = (BLACK, GREYV)

def band(P, active):
    """a glossy band: light at the top, deeper at the foot"""
    if not active: return mix(P['band_bot'], P['win'], 0.4)
    return P['band_bot']

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the gloss: a soft lighter upper half and a chrome hairline under the top edge"""
    nn, mx, x0, x1 = span(n, bx0, bw, 12)
    if nn not in ('topleft', 'top', 'topright') or not active: return []
    return [band_rect(n, bx0, by0, bw, by0 + 1, TT * 0.45, hexp(P['band_top'], 0.55)), band_rect(n, bx0, by0, bw, by0 + 1.5, 1, hexp(P['chrome'], 0.7)),
            band_rect(n, bx0, by0, bw, by0 + TT - 1, 1, hexp((0, 0, 0), 0.35))]

def dome(cx, cy, r, col, op):
    """a domed button: a darker rim, the colour, and a bright highlight up and to the left"""
    return ''.join([circ(cx, cy + 0.8, r + 0.8, mix(col, (0, 0, 0), 0.45), op), circ(cx, cy, r, col, op),
                    circ(cx, cy + r * 0.25, r * 0.7, mix(col, (0, 0, 0), 0.08), op * 0.6),
                    f'<ellipse cx="{cx - r * 0.3:.2f}" cy="{cy - r * 0.42:.2f}" rx="{r * 0.42:.2f}" ry="{r * 0.26:.2f}" style="fill:#ffffff;fill-opacity:{op * 0.7:.2f}"/>'])

def btn(P, kind, st, bw, bh):
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    col = {'close': RED6, 'maximize': GRN6, 'restore': GRN6, 'minimize': YEL6}.get(kind, BLUE6)
    if hov: col = mix(col, WHITE, 0.2)
    return dome(cx, cy + (0.6 if prs else 0), 7.2, col, op) + glyph(kind, cx, cy + 0.6, 2.6, (30, 24, 10) if kind == 'minimize' else WHITE, op * 0.95, 1.6)

def pop_ex(P, n, x, y, w_, h_):
    """six small domes in the top-right corner of popups, three over three"""
    if n != 'topright': return []
    out = []
    for i, c in enumerate(SIX):
        out.append(circ(x + 2 + (i % 3) * 5.2, y + 4 + (i // 3) * 5.4, 2.0, c))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1, hexp(P['chrome'], 0.45))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(BLUE6, 0.2),
                    extra=pill_extra(side, hexp(BLUE6), 3, 4))
    return None

S = dict(name='Sixfold', slug='sixfold', default='black', aliases='dark=black light=grey', variants=V,
         widget=('org.kde.sixfold.pad', 'Pad', '120,100,440,400'),
         font=('Zen Dots', 400, 12, 'zendots', 'ZenDots-Regular.ttf'),
         wm_font='Zen Dots,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Glossy black with a chrome bevel and domed buttons in six colours.',
         deco_desc='A glossy black title band with a chrome hairline; domed red, green and yellow buttons',
         lnf_desc='The disc console with the six-button pad: glossy black, chrome and six bright domes.',
         geo=dict(title_edge=(5, 9), edges=(16, 24), bw=22, spacing=4, rtop=12, title_size=13),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=12, panel_r=10,
         splash=dict(title='sixfold', sub='insert disc', style='dots', letter=6, weight='Font.Normal', size=56),
         icon_cols=[BLUE6, RED6, GRN6, YEL6])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
