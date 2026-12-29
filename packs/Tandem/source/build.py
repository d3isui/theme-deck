"""Tandem — the two-screen console: a glossy black (or white) box, a chunky handheld pad with its own screen, fine
diagonal pinstripes from its menu and a bright, friendly cyan. Dark 'Pad' (black) on near-black, light 'Basic' (white) on
cyan; menu bar and dock by default, like its two screens."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CYAN, CYAN_D = (0, 163, 217), (0, 120, 170)

PADV = variant('Tandem', 'pad', 'Pad (dark)', True,
    win=(26, 26, 28), view=(16, 16, 18), surf=(40, 40, 44), text=(236, 238, 240), muted=(150, 154, 158),
    accent=CYAN, selbg=(0, 130, 180), link=(60, 190, 240), visited=(180, 160, 250), pos=(110, 210, 130), neu=(240, 200, 80),
    neg=(240, 100, 90), line=(0, 0, 0), solid='#0a0a0c', title_on=(238, 240, 242), title_off=(110, 114, 118), shadow=(0, 10, 20),
    band=(30, 30, 33), stripe=(255, 255, 255))
BASIC = variant('Tandem', 'basic', 'Basic (light)', False,
    win=(244, 245, 246), view=(252, 252, 253), surf=(228, 230, 232), text=(40, 44, 48), muted=(120, 126, 132),
    accent=(0, 154, 199), selbg=(0, 154, 199), link=(0, 130, 180), visited=(130, 80, 180), pos=(40, 150, 70), neu=(190, 140, 0),
    neg=(210, 50, 40), line=(180, 184, 188), solid='#009ac7', title_on=(44, 48, 52), title_off=(150, 154, 158), shadow=(0, 50, 80),
    band=(240, 241, 242), stripe=(0, 0, 0), blue=(0, 110, 170), cyan=(0, 130, 150))
V = (PADV, BASIC)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def stripes(x0, x1, y0, h, col, a, origin=0, period=6):
    """fine diagonal pinstripes in a strip, on a period that divides the 24 px tile"""
    out = []
    k0 = int((x0 - h - origin) // period) * period + origin
    for x in range(int(k0), int(x1) + period, period):
        a0, a1 = x, x + h   # each stripe runs from (x, y0 + h) up to (x + h, y0)
        lo, hi = max(x0, a0), min(x1, a1)
        if hi <= lo: continue
        ya, yb = y0 + h - (lo - a0), y0 + h - (hi - a0)
        out.append(pth(f'M{lo:.2f},{ya:.2f} L{hi:.2f},{yb:.2f}', stroke=col, sw=1, sop=a, cap='butt'))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a band of fine diagonal pinstripes at the foot of the title bar over a cyan line"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    origin = bx0 + bw if nn == 'topleft' else bx0
    return stripes(x0, x1, by0 + TT - 7, 4, P['stripe'], 0.12 * a, origin) + [band_rect(n, bx0, by0, bw, by0 + TT - 2, 2, hexp(CYAN, a))]

def btn(P, kind, st, bw, bh):
    """rounded-square keys; pointing at one fills it with cyan"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    face = (44, 44, 48) if P['dark'] else (228, 230, 232)
    mark = (220, 224, 228) if P['dark'] else (80, 86, 92)
    if hov or prs: face, mark = (CYAN if kind != 'close' else (232, 64, 52)), WHITE
    return ''.join([rr(cx - 8.5, cy - 8, 17, 17, 5, (0, 0, 0), op * 0.25), rr(cx - 8.5, cy - 8.5, 17, 17, 5, face, op), glyph(kind, cx, cy, 2.6, mark, op, 1.7)])

def pop_ex(P, n, x, y, w_, h_):
    """a cyan bar on top of popups with pinstripes beneath it"""
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
    origin = x + w_ if n == 'topleft' else x
    return [rect(x + i0, y + 3, w_ - i0 - i1, 2.4, hexp(CYAN))] + stripes(x + i0, x + w_ - i1, y + 7, 5, P['stripe'], 0.1, origin)

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.6, hexp(CYAN, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=7, fill=hexp(CYAN, 0.18), extra=pill_extra(side, hexp(CYAN), 3, 4))
    return None

S = dict(name='Tandem', slug='tandem', default='pad', aliases='dark=pad light=basic', variants=V,
         widget=('org.kde.tandem.pad', 'Screens', '120,100,440,420'),
         font=('Dosis', 600, 16, 'dosis', 'Dosis[wght].ttf'),
         wm_font='Dosis,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Glossy black or white, fine diagonal pinstripes and a bright, friendly cyan.',
         deco_desc='A glossy title band with fine diagonal pinstripes over a cyan line; rounded-square keys that fill with cyan',
         lnf_desc='The two-screen console: glossy black or white, pinstripes and a bright cyan.',
         geo=dict(title_edge=(5, 9), edges=(16, 24), bw=22, spacing=5, rtop=10, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=12, panel_r=12,
         splash=dict(title='tandem', sub='two screens, one sofa', style='bar', letter=3, weight='Font.DemiBold', size=76),
         icon_cols=[CYAN, (120, 126, 132), (232, 64, 52), (110, 210, 130)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
