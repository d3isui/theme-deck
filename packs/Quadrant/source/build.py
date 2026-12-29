"""Quadrant — the white console with the ring of light: glossy white curves, chrome, pale greys, a ring of four green
lights and the bright green of its blade menu, with glossy jewel buttons in four colours. Light 'Arctic' on green by
default, dark 'Elite' (the black model)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GREEN, RED, BLUE, YELLOW, CHROME = (92, 178, 30), (226, 44, 46), (42, 106, 217), (245, 196, 0), (186, 188, 184)

ARCTIC = variant('Quadrant', 'arctic', 'Arctic (light)', False,
    win=(244, 244, 242), view=(252, 252, 251), surf=(230, 230, 228), text=(32, 34, 32), muted=(112, 114, 110),
    accent=GREEN, selbg=(76, 150, 22), link=(60, 136, 16), visited=(40, 100, 180), pos=(64, 150, 20), neu=(190, 140, 0),
    neg=(210, 40, 40), line=(176, 178, 174), solid='#4f9a1a', title_on=(36, 38, 36), title_off=(150, 152, 148), shadow=(20, 50, 0),
    band_top=(252, 252, 251), band=(228, 229, 226), red=(200, 40, 40), blue=(40, 90, 190), yellow=(170, 120, 0))
ELITE = variant('Quadrant', 'elite', 'Elite (dark)', True,
    win=(24, 25, 24), view=(14, 15, 14), surf=(38, 40, 38), text=(234, 236, 232), muted=(150, 154, 148),
    accent=(122, 200, 50), selbg=(76, 150, 22), link=(140, 210, 80), visited=(120, 170, 240), pos=(122, 200, 50), neu=(240, 200, 60),
    neg=(240, 90, 80), line=(0, 0, 0), solid='#111311', title_on=(236, 238, 234), title_off=(110, 114, 108), shadow=(0, 0, 0),
    band_top=(56, 58, 56), band=(28, 29, 28))
V = (ARCTIC, ELITE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a glossy curve: a lighter upper sheen, a chrome line on the top edge and a fine green line at the foot"""
    nn, mx, x0, x1 = span(n, bx0, bw, 14)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.45
    return [band_rect(n, bx0, by0, bw, by0 + 1, TT * 0.48, hexp(P['band_top'], 0.85 * a)), band_rect(n, bx0, by0, bw, by0 + 1, 1, hexp(CHROME if not P['dark'] else (90, 92, 88), a)),
            band_rect(n, bx0, by0, bw, by0 + TT - 2, 2, hexp(GREEN, a))]

def btn(P, kind, st, bw, bh):
    """glossy jewels in the pad's colours: red to close, green to maximise, blue to minimise"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'close': RED, 'maximize': GREEN, 'restore': GREEN, 'minimize': BLUE}.get(kind, YELLOW)
    if hov: col = mix(col, WHITE, 0.2)
    return ''.join([circ(cx, cy + 0.6, 8.0, (0, 0, 0), op * 0.2), circ(cx, cy, 7.4, mix(col, (0, 0, 0), 0.25), op),
                    circ(cx, cy + 0.8, 6.4, col, op),
                    f'<ellipse cx="{cx:.2f}" cy="{cy - 3.2:.2f}" rx="4.8" ry="2.6" style="fill:#ffffff;fill-opacity:{op * 0.55:.2f}"/>',
                    glyph(kind, cx, cy + 0.8, 2.5, WHITE, op, 1.7)])

def quads(cx, cy, r, lit, a=1.0, sw=2.6):
    """the ring of four lights, one of them lit"""
    out = []
    for i in range(4):
        a0, a1 = -90 + i * 90 + 8, -90 + (i + 1) * 90 - 8
        p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
        p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
        out.append(pth(f'M{p0[0]:.2f},{p0[1]:.2f} A{r},{r} 0 0,1 {p1[0]:.2f},{p1[1]:.2f}', stroke=GREEN if i == lit else (150, 152, 148), sw=sw, sop=a, cap='round'))
    return out

def pop_ex(P, n, x, y, w_, h_):
    """the ring of light, small, in the top-right corner of popups"""
    if n == 'topright': return quads(x + w_ - 15, y + 15, 6, 0)
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('bottom', 'bottomleft', 'bottomright'):
        i0 = 14 if n == 'bottomleft' else 0; i1 = 14 if n == 'bottomright' else 0
        return [rect(x + i0, y + h_ - 3, w_ - i0 - i1, 1.4, hexp(GREEN, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(GREEN, 0.16),
                    extra=pill_extra(side, hexp(GREEN), 3, 4))
    return None

S = dict(name='Quadrant', slug='quadrant', default='arctic', aliases='light=arctic dark=elite', variants=V,
         widget=('org.kde.quadrant.ring', 'Ring', '120,100,420,420'),
         font=('Signika', 600, 15, 'signika', 'Signika[GRAD,wght].ttf'),
         wm_font='Signika,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Glossy white curves, chrome, a ring of four green lights and glossy jewel buttons.',
         deco_desc='A glossy white title band with a chrome edge and a green foot; glossy red, green and blue jewel buttons',
         lnf_desc='The white console with the ring of light, and its bright green menu.',
         geo=dict(title_edge=(5, 10), edges=(16, 24), bw=22, spacing=5, rtop=16, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=16, panel_r=18,
         splash=dict(title='quadrant', sub='ring of light', style='dots', letter=2, weight='Font.Bold', size=72),
         icon_cols=[GREEN, RED, BLUE, YELLOW])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
