"""Concave — the boxy sixteen-bit console: slate and ash greys, vent ribs, a deep purple slider and the dished lavender keys
beside the round purple ones. Dark 'Slate' by default, light 'Ash'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PURPLE, LAVENDER, DEEPP, ASH, SLATE = (90, 74, 166), (182, 174, 224), (52, 40, 112), (196, 195, 201), (75, 75, 82)

SLATEV = variant('Concave', 'slate', 'Slate (dark)', True,
    win=(50, 49, 58), view=(38, 37, 45), surf=(64, 63, 73), text=(232, 230, 240), muted=(160, 156, 176),
    accent=LAVENDER, selbg=PURPLE, link=(184, 174, 242), visited=(232, 172, 222), pos=(130, 210, 140), neu=(236, 200, 90), neg=(240, 110, 100),
    line=(20, 19, 24), solid='#2b2a33', title_on=(236, 234, 244), title_off=(128, 126, 140), shadow=(0, 0, 0), band=(62, 61, 71),
    rib=(255, 255, 255), magenta=(200, 150, 240))
ASHV = variant('Concave', 'ash', 'Ash (light)', False,
    win=(206, 205, 211), view=(226, 225, 230), surf=(190, 189, 196), text=(36, 34, 48), muted=(104, 100, 120),
    accent=(79, 63, 160), selbg=(79, 63, 160), link=(79, 63, 160), visited=(150, 50, 120), pos=(40, 130, 60), neu=(160, 110, 0), neg=(190, 40, 40),
    line=(96, 95, 104), solid='#4b4b52', title_on=(32, 30, 44), title_off=(124, 122, 134), shadow=(20, 20, 40), band=ASH, rib=(0, 0, 0),
    magenta=(110, 60, 160))
V = (SLATEV, ASHV)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.55)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """vent ribs along the upper edge of the band and a purple rule along its foot"""
    nn, mx, x0, x1 = span(n, bx0, bw, 8)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.5
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 3, 3, hexp(PURPLE if P['dark'] else (79, 63, 160), a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 4) * 4 + origin
    for x in range(int(k0), int(x1), 4):
        if x >= x0 and x + 1.4 <= x1: out.append(rect(x, by0 + 1.5, 1.4, 3.5, hexp(P['rib'], 0.12 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """dished lavender ovals for minimise and maximise, a round purple key to close"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        col = mix(PURPLE, WHITE, 0.15) if hov else PURPLE
        return ''.join([circ(cx, cy + 0.8, 7.6, DEEPP, op), circ(cx, cy, 7.2, col, op),
                        pth(f'M{cx - 4.4:.2f},{cy - 1.2:.2f} A5,5 0 0,1 {cx + 1:.2f},{cy - 5:.2f}', stroke=WHITE, sw=1.2, sop=op * 0.4),
                        glyph('close', cx, cy, 2.7, WHITE, op, 1.7)])
    col = mix(LAVENDER, WHITE, 0.2) if hov else LAVENDER
    return (f'<g transform="rotate(-24 {cx} {cy})">'
            + f'<ellipse cx="{cx}" cy="{cy}" rx="9.4" ry="6.4" style="fill:{hx(DEEPP)};fill-opacity:{op * 0.55:.2f}"/>'
            + f'<ellipse cx="{cx}" cy="{cy + 0.6}" rx="8.6" ry="5.6" style="fill:{hx(col)};fill-opacity:{op:.2f}"/>'
            + f'<ellipse cx="{cx}" cy="{cy + 1.6}" rx="6.6" ry="3.4" style="fill:{hx(mix(col, WHITE, 0.25))};fill-opacity:{op * 0.8:.2f}"/>'
            + '</g>' + glyph(kind, cx, cy + 0.5, 2.5, DEEPP, op, 1.6))

def pop_ex(P, n, x, y, w_, h_):
    """vent ribs at the top of popups, and a purple slider mark in the top-right corner"""
    out = []
    if n in ('top', 'topleft', 'topright'):
        i0 = 16 if n == 'topleft' else 0; i1 = 16 if n == 'topright' else 0
        origin = x + w_ if n == 'topleft' else x
        k0 = int((x + i0 - origin) // 4) * 4 + origin
        for xx in range(int(k0), int(x + w_ - i1), 4):
            if xx >= x + i0: out.append(rect(xx, y + 4, 1.4, 5, hexp(P['rib'], 0.14)))
    if n == 'topright': out.append(rr(x + w_ - 20, y + 3.5, 10, 6, 3, PURPLE))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
        return [rect(x + i0, y + 2, w_ - i0 - i1, 1.4, hexp(PURPLE, 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(LAVENDER, 0.18 if P['dark'] else 0.3),
                    extra=pill_extra(side, hexp(PURPLE if not P['dark'] else LAVENDER), 3, 4))
    return None

S = dict(name='Concave', slug='concave', default='slate', aliases='dark=slate light=ash', variants=V,
         widget=('org.kde.concave.vents', 'Vents', '120,100,440,380'),
         font=('Exo 2', 700, 14, 'exo2', 'Exo2[wght].ttf'),
         wm_font='Exo 2,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Slate and ash greys, vent ribs, a deep purple slider and dished lavender keys.',
         deco_desc='A slate title band with vent ribs and a purple foot; tilted lavender dished keys and a round purple key to close',
         lnf_desc='The boxy sixteen-bit console: slate greys, vent ribs and purple keys.',
         geo=dict(title_edge=(5, 9), edges=(14, 24), bw=22, spacing=4, rtop=5, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=6, panel_r=5,
         splash=dict(title='concave', sub='slide to power', style='bar', letter=4, weight='Font.Bold', size=70),
         icon_cols=[PURPLE, LAVENDER, (120, 120, 130), (200, 80, 80)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
