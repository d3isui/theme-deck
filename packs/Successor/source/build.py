"""Successor — two stories of one family half a century apart: a boy arriving by steamship into a sepia harbour and
growing up in a crowded tenement street hung with festival lanterns, and his son ruling alone from a cold lakeside
house in winter. Light 'Sepia' by default (old photographs and gaslight), dark 'Lakeside' (grey-blue ice and dusk)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SEPIA_, SEPIA_D, LANT_R, LANT_W, LANT_G, LAKE, GOLDS = (196, 160, 112), (110, 80, 50), (190, 50, 40), (240, 230, 200), (70, 130, 70), (60, 80, 100), (200, 166, 96)
LANTERNS = [LANT_R, LANT_W, LANT_G]

SEP = variant('Successor', 'sepia', 'Sepia (light)', False,
    win=(236, 222, 196), view=(244, 236, 216), surf=(224, 206, 174), text=(54, 36, 20), muted=(128, 104, 78),
    accent=(150, 60, 30), selbg=(110, 76, 46), link=(90, 60, 30), visited=(130, 50, 40), pos=(80, 110, 50), neu=(170, 120, 40), neg=(170, 50, 40),
    line=(200, 180, 146), solid='#c4a478', title_on=(54, 36, 20), title_off=(164, 146, 120), shadow=(70, 44, 20), band=(230, 214, 184), wire=SEPIA_D)
LAKEV = variant('Successor', 'lakeside', 'Lakeside (dark)', True,
    win=(22, 26, 32), view=(13, 16, 20), surf=(34, 40, 48), text=(220, 224, 228), muted=(130, 138, 148),
    accent=GOLDS, selbg=(50, 60, 76), link=(160, 190, 220), visited=(210, 160, 130), pos=(140, 180, 140), neu=GOLDS, neg=(210, 90, 80),
    line=(0, 0, 0), solid='#1a2028', title_on=(232, 232, 228), title_off=(100, 108, 118), shadow=(0, 0, 0), band=(30, 35, 42), wire=(130, 120, 100))
V = (SEP, LAKEV)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a string of festival lanterns sagging along the foot: one paper lantern every 8 px in red, white and green"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 8
    out = [band_rect(n, bx0, by0, bw, y, 0.7, hexp(P['wire'], 0.9 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 8) * 8 + origin
    for t in range(int(k0), int(x1) + 8, 8):
        cx = t + 4
        if cx - 2.4 < x0 or cx + 2.4 > x1: continue
        i = int(round((t - origin) / 8)) % 3
        out.append(rect(cx - 0.3, y + 0.7, 0.6, 1.4, hexp(P['wire'], a)))
        out.append(f'<ellipse cx="{cx:.2f}" cy="{y + 4.4:.2f}" rx="2.2" ry="2.6" style="fill:{hx(LANTERNS[i])};fill-opacity:{0.95 * a:.2f}"/>')
    return out

def btn(P, kind, st, bw, bh):
    """oval cameo frames in old gold holding a sepia portrait tone; close is framed in deep red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    frame = LANT_R if kind == 'close' else GOLDS
    inner = mix(SEPIA_, WHITE, 0.3) if hov else SEPIA_
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="7.4" ry="8.8" style="fill:{hx(frame)};fill-opacity:{op:.2f}"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="5.6" ry="7" style="fill:{hx(inner)};fill-opacity:{op:.2f}"/>'
            + glyph(kind, cx, cy, 1.8, SEPIA_D if kind != 'close' else (110, 20, 20), op, 1.5))

def pop_ex(P, n, x, y, w_, h_):
    """photo-album corners on popups"""
    out = []
    if n == 'topleft': out.append(pth(f'M{x + 4:.2f},{y + 4:.2f} L{x + 18:.2f},{y + 4:.2f} L{x + 4:.2f},{y + 18:.2f} Z', fill=P['wire'], op=0.6))
    if n == 'topright': out.append(pth(f'M{x + w_ - 4:.2f},{y + 4:.2f} L{x + w_ - 18:.2f},{y + 4:.2f} L{x + w_ - 4:.2f},{y + 18:.2f} Z', fill=P['wire'], op=0.6))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        w = (w_ - i0 - i1) / 3
        return [rect(x + i0 + k * w, y + 1, w, 2.4, hexp(LANTERNS[k], 0.9)) for k in range(3)]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(SEPIA_, 0.2), extra=pill_extra(side, hexp(LANT_R if not P['dark'] else GOLDS), 3, 2))
    return None

S = dict(name='Successor', slug='successor', default='sepia', aliases='light=sepia dark=lakeside', variants=V,
         widget=('org.kde.successor.album', 'Album', '120,100,460,440'),
         font=('EB Garamond', 500, 15, 'ebgaramond', 'EBGaramond[wght].ttf'),
         wm_font='EB Garamond,12,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Sepia photographs and gaslight, festival lanterns over a tenement street, and a cold winter lake.',
         deco_desc='A sepia title band with a string of red, white and green festival lanterns; oval cameo-frame buttons',
         lnf_desc='Two stories of one family: a sepia harbour and festival street, and a cold lakeside house in winter.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='successor', sub='a new world', style='dots', letter=6, weight='Font.Medium', size=64),
         icon_cols=[SEPIA_, LANT_R, LANT_G, LAKE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
