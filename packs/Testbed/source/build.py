"""Testbed — a clinical underground test facility where you solve rooms with a gun that opens two linked holes in the
walls: white panels on grey concrete, black-on-white signage with little pictograms, one blue opening and one orange,
and, behind the panels, rust and pipes. Light 'Chamber' by default, dark 'Backstage' (the maintenance areas behind)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BLUE, ORANGE, PANEL, CONCRETE, SIGN, RUSTB = (40, 140, 240), (250, 140, 30), (244, 246, 246), (150, 152, 150), (24, 24, 26), (120, 76, 46)

CHAMBER = variant('Testbed', 'chamber', 'Chamber (light)', False,
    win=(236, 238, 238), view=(250, 251, 251), surf=(222, 224, 224), text=SIGN, muted=(110, 112, 114),
    accent=(30, 120, 220), selbg=(30, 120, 220), link=(30, 110, 210), visited=(210, 110, 20), pos=(60, 140, 60), neu=(220, 130, 20), neg=(200, 50, 40),
    line=(196, 198, 198), solid='#c4c6c4', title_on=SIGN, title_off=(160, 162, 164), shadow=(30, 34, 40), band=(244, 246, 246), seam=(196, 198, 200))
BACK = variant('Testbed', 'backstage', 'Backstage (dark)', True,
    win=(30, 30, 30), view=(20, 20, 20), surf=(42, 41, 40), text=(222, 220, 214), muted=(140, 136, 130),
    accent=ORANGE, selbg=(90, 56, 30), link=(110, 180, 250), visited=(250, 170, 90), pos=(130, 200, 110), neu=ORANGE, neg=(230, 80, 60),
    line=(0, 0, 0), solid='#242322', title_on=(234, 230, 222), title_off=(110, 106, 100), shadow=(0, 0, 0), band=(38, 37, 36), seam=(70, 66, 62))
V = (CHAMBER, BACK)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """wall panels: a seam along the foot with a panel joint every 24 px, and a thin blue then orange strip under it"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 6, 1, hexp(P['seam'], a)),
           band_rect(n, bx0, by0, bw, by0 + TT - 3, 1.5, hexp(BLUE, 0.85 * a)), band_rect(n, bx0, by0, bw, by0 + TT - 1.5, 1.5, hexp(ORANGE, 0.85 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        if base < x0 or base + 1 > x1: continue
        out.append(rect(base, by0 + TT - 11, 1, 5, hexp(P['seam'], a)))
    return out

def btn(P, kind, st, bw, bh):
    """two linked openings and a sign: blue oval minimises, orange oval maximises, a black sign tile closes"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        tile = mix(SIGN, (200, 40, 40), 0.5) if hov else SIGN
        return (rr(cx - 7.5, cy - 7.5, 15, 15, 2, tile if not P['dark'] else (230, 228, 222), op)
                + glyph(kind, cx, cy, 2.4, (255, 255, 255) if not P['dark'] else SIGN, op, 1.8))
    col = BLUE if kind == 'minimize' else ORANGE
    rim = mix(col, WHITE, 0.4) if hov else col
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="5.8" ry="8.6" style="fill:{hx(rim)};fill-opacity:{op * (0.45 if hov else 0.25):.2f}"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="5.8" ry="8.6" style="fill:none;stroke:{hx(rim)};stroke-width:2;stroke-opacity:{op:.2f}"/>'
            + glyph(kind, cx, cy, 1.8, col if not P['dark'] else mix(col, WHITE, 0.3), op, 1.5))

def pop_ex(P, n, x, y, w_, h_):
    """a blue opening on the left of popups' top edge and an orange one on the right"""
    if n == 'topleft': return [f'<ellipse cx="{x + 12:.2f}" cy="{y + 5:.2f}" rx="5" ry="2" style="fill:{hx(BLUE)};fill-opacity:0.8"/>']
    if n == 'topright': return [f'<ellipse cx="{x + w_ - 12:.2f}" cy="{y + 5:.2f}" rx="5" ry="2" style="fill:{hx(ORANGE)};fill-opacity:0.8"/>']
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.5, hexp(BLUE, 0.85)), rect(x + i0, y + 2.5, w_ - i0 - i1, 1.5, hexp(ORANGE, 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(BLUE, 0.12), extra=pill_extra(side, hexp(ORANGE), 3, 2))
    return None

S = dict(name='Testbed', slug='testbed', default='chamber', aliases='light=chamber dark=backstage', variants=V,
         widget=('org.kde.testbed.sign', 'Sign', '120,100,440,460'),
         font=('Red Hat Display', 500, 14, 'redhatdisplay', 'RedHatDisplay[wght].ttf'),
         wm_font='Red Hat Display,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='White panels on grey concrete, black-on-white signage, one blue opening and one orange.',
         deco_desc='A white panel title band with joints every 24 px over a blue and an orange strip; oval opening buttons and a sign-tile close',
         lnf_desc='A clinical underground test facility: white panels, signage pictograms and two linked openings.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='testbed', sub='the next room is ready', style='bar', letter=2, weight='Font.Medium', size=68),
         icon_cols=[BLUE, ORANGE, CONCRETE, SIGN])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
