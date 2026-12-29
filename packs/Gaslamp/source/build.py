"""Gaslamp — a cursed Victorian city on the night of the hunt: soot-black spires and wet cobblestones, wrought-iron
railings, the warm amber of gas lamps in the fog, tarnished silver and old blood under a pale moon.
Dark 'Hunt' by default, light 'Dawn' (grey-white morning fog over the same streets)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
IRONC, AMBER, BLOOD, FOG, SILVERT, MOONP = (40, 40, 44), (240, 170, 80), (130, 16, 20), (190, 192, 186), (170, 170, 164), (232, 226, 200)

HUNT = variant('Gaslamp', 'hunt', 'Hunt (dark)', True,
    win=(22, 22, 24), view=(14, 14, 15), surf=(34, 33, 35), text=(226, 220, 206), muted=(140, 134, 122),
    accent=AMBER, selbg=(100, 20, 24), link=(210, 196, 160), visited=(200, 120, 110), pos=(150, 170, 110), neu=AMBER, neg=(210, 50, 50),
    line=(0, 0, 0), solid='#18181a', title_on=(236, 226, 200), title_off=(110, 106, 98), shadow=(0, 0, 0), band=(28, 28, 30), rail=(96, 94, 92))
DAWN = variant('Gaslamp', 'dawn', 'Dawn (light)', False,
    win=(220, 220, 214), view=(234, 234, 228), surf=(204, 204, 198), text=(30, 28, 28), muted=(104, 100, 96),
    accent=BLOOD, selbg=(80, 76, 74), link=(60, 64, 80), visited=(120, 50, 50), pos=(70, 100, 50), neu=(160, 110, 30), neg=BLOOD,
    line=(160, 160, 154), solid='#8e8e88', title_on=(30, 28, 28), title_off=(150, 150, 144), shadow=(20, 20, 24), band=(210, 210, 204), rail=IRONC)
V = (HUNT, DAWN)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a wrought-iron railing along the foot: a spear-tipped bar every 6 px on two rails, with a taller finial every 24"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 1
    out = [band_rect(n, bx0, by0, bw, y - 1, 1.2, hexp(P['rail'], a)), band_rect(n, bx0, by0, bw, y - 6, 1, hexp(P['rail'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        cx = t + 3
        if cx - 1.5 < x0 or cx + 1.5 > x1: continue
        tall = int(round((t - origin) / 6)) % 4 == 0
        top = y - (11 if tall else 8)
        out.append(rect(cx - 0.5, top + 2, 1, y - top - 2, hexp(P['rail'], a)))
        out.append(pth(f'M{cx - 1.5:.2f},{top + 2.5:.2f} L{cx:.2f},{top:.2f} L{cx + 1.5:.2f},{top + 2.5:.2f} Z', fill=P['rail'], op=a))
    return out

def btn(P, kind, st, bw, bh):
    """gas-lamp globes in iron cages; they burn amber when you point at them, and the close globe burns blood red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    flame = BLOOD if kind == 'close' else AMBER
    glow = 0.95 if (hov or prs) else 0.55
    out = []
    if hov or prs: out.append(circ(cx, cy, 10, flame, op * 0.25))
    out += [rect(cx - 3, cy - 9, 6, 2, hexp(IRONC if not P['dark'] else (120, 118, 114), op)),
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="6" ry="7.2" style="fill:{hx(flame)};fill-opacity:{op * glow:.2f}"/>',
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="6" ry="7.2" style="fill:none;stroke:{hx(IRONC if not P["dark"] else (140, 136, 130))};stroke-width:1.2;stroke-opacity:{op:.2f}"/>',
            rect(cx - 0.5, cy - 7, 1, 14, hexp(IRONC if not P['dark'] else (140, 136, 130), op * 0.6)),
            rect(cx - 4, cy + 7, 8, 1.6, hexp(IRONC if not P['dark'] else (120, 118, 114), op))]
    out.append(glyph(kind, cx, cy, 1.8, (255, 250, 236), op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a drift of fog along the foot of popups"""
    if n != 'bottom' or w_ < 30: return []
    return [f'<ellipse cx="{x + w_ * 0.3:.2f}" cy="{y + h_ - 6:.2f}" rx="{w_ * 0.35:.2f}" ry="5" style="fill:{hx(FOG)};fill-opacity:0.12"/>',
            f'<ellipse cx="{x + w_ * 0.72:.2f}" cy="{y + h_ - 4:.2f}" rx="{w_ * 0.3:.2f}" ry="4" style="fill:{hx(FOG)};fill-opacity:0.10"/>']

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.2, hexp(P['rail'], 0.9)), rect(x + i0, y + 3.5, w_ - i0 - i1, 1, hexp(AMBER if P['dark'] else BLOOD, 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(AMBER, 0.14), extra=pill_extra(side, hexp(AMBER if P['dark'] else BLOOD), 2, 1))
    return None

S = dict(name='Gaslamp', slug='gaslamp', default='hunt', aliases='dark=hunt light=dawn', variants=V,
         widget=('org.kde.gaslamp.lamp', 'Lamp', '120,100,460,440'),
         font=('Cormorant SC', 600, 15, 'cormorantsc', 'CormorantSC-SemiBold.ttf'),
         wm_font='Cormorant SC,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Soot-black spires, wrought iron, gas lamps glowing amber in the fog and old blood.',
         deco_desc='A soot-dark title band over a spear-tipped wrought-iron railing; gas-lamp globe buttons that burn when you point at them',
         lnf_desc='A cursed Victorian city on the night of the hunt: iron railings, gas lamps, fog and a pale moon.',
         geo=dict(title_edge=(5, 13), edges=(16, 24), bw=22, spacing=4, rtop=1, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='gaslamp', sub='fog over the cobbles', style='bar', letter=10, weight='Font.DemiBold', size=70),
         icon_cols=[AMBER, BLOOD, FOG, IRONC])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
