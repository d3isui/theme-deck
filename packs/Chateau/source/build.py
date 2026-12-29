"""Chateau — a weekend house party at a country chateau in the last summer before the war, where everyone is in love with
the wrong person: champagne and ivory, gilt and walnut, an art-deco poster, a rabbit shoot in the woods, a masked ball,
and a mechanical fairground organ with tiny dancing figures. Light 'Salon' by default, dark 'Masquerade'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CHAMPC, GILTC, WALNUT, ROSEC, TEALC, IVORY = (232, 214, 172), (200, 166, 90), (90, 56, 34), (196, 100, 110), (40, 110, 110), (246, 240, 226)

SALON = variant('Chateau', 'salon', 'Salon (light)', False,
    win=(242, 236, 222), view=(250, 247, 238), surf=(232, 222, 200), text=(40, 30, 24), muted=(122, 108, 92),
    accent=TEALC, selbg=(90, 56, 34), link=(30, 100, 100), visited=(150, 70, 80), pos=(70, 110, 60), neu=(180, 130, 30), neg=(170, 50, 50),
    line=(204, 192, 166), solid='#dcc89a', title_on=(40, 30, 24), title_off=(166, 154, 136), shadow=(60, 40, 20), band=(236, 228, 210), pipe=GILTC)
MASK = variant('Chateau', 'masquerade', 'Masquerade (dark)', True,
    win=(18, 16, 18), view=(10, 9, 10), surf=(30, 27, 30), text=(236, 230, 218), muted=(146, 136, 124),
    accent=GILTC, selbg=(80, 30, 40), link=(230, 200, 140), visited=(220, 150, 160), pos=(150, 190, 150), neu=GILTC, neg=(220, 90, 90),
    line=(0, 0, 0), solid='#141214', title_on=(244, 236, 220), title_off=(110, 102, 96), shadow=(0, 0, 0), band=(26, 23, 26), pipe=GILTC)
V = (SALON, MASK)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the pipes of a fairground organ along the foot: gilt pipes every 4 px rising and falling in a 24 px wave"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT - 1
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 4) * 4 + origin
    hs = [3, 5, 7, 9, 7, 5]
    out = [band_rect(n, bx0, by0, bw, yb, 1, hexp(P['pipe'], a))]
    for t in range(int(k0), int(x1) + 4, 4):
        if t + 0.8 < x0 or t + 3.2 > x1: continue
        h = hs[int(round((t - origin) / 4)) % 6]
        out.append(rect(t + 0.8, yb - h, 2.4, h, hexp(P['pipe'], 0.9 * a)))
        out.append(circ(t + 2, yb - h, 1.2, P['pipe'], 0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """gilt-framed oval mirrors; the close mirror is tinted rose"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    glass = ROSEC if kind == 'close' else ((220, 230, 230) if not P['dark'] else (70, 80, 84))
    if hov: glass = mix(glass, WHITE, 0.3)
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="7" ry="8.8" style="fill:{hx(GILTC)};fill-opacity:{op:.2f}"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="5.2" ry="7" style="fill:{hx(glass)};fill-opacity:{op:.2f}"/>'
            f'<ellipse cx="{cx - 1.6:.2f}" cy="{cy - 2.6:.2f}" rx="1.4" ry="2.6" style="fill:#ffffff;fill-opacity:{op * 0.5:.2f}"/>'
            + glyph(kind, cx, cy, 1.6, (60, 40, 24) if kind != 'close' else (255, 240, 240), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    """a small masquerade mask in the top-right corner of popups"""
    if n != 'topright': return []
    cx, cy = x + w_ - 18, y + 12
    return [pth(f'M{cx - 10:.2f},{cy - 2:.2f} Q{cx - 5:.2f},{cy - 6:.2f} {cx:.2f},{cy - 2:.2f} Q{cx + 5:.2f},{cy - 6:.2f} {cx + 10:.2f},{cy - 2:.2f} Q{cx + 8:.2f},{cy + 5:.2f} {cx:.2f},{cy + 2:.2f} Q{cx - 8:.2f},{cy + 5:.2f} {cx - 10:.2f},{cy - 2:.2f} Z',
                fill=GILTC, op=0.7), circ(cx - 4.4, cy, 1.6, P['view'], 1), circ(cx + 4.4, cy, 1.6, P['view'], 1)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.4, hexp(GILTC, 0.95)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(TEALC, 0.7))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(CHAMPC, 0.3), extra=pill_extra(side, hexp(TEALC if not P['dark'] else GILTC), 3, 2))
    return None

S = dict(name='Chateau', slug='chateau', default='salon', aliases='light=salon dark=masquerade', variants=V,
         widget=('org.kde.chateau.organ', 'Organ', '120,100,440,440'),
         font=('Italiana', 400, 15, 'italiana', 'Italiana-Regular.ttf'),
         wm_font='Italiana,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Champagne and ivory, gilt and walnut, an art-deco poster, a masked ball and a fairground organ.',
         deco_desc='A champagne title band over the gilt pipes of a fairground organ; gilt-framed oval mirror buttons, the close tinted rose',
         lnf_desc='A country-house weekend before the war, where everyone is in love with the wrong person.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=5, rtop=3, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='chateau', sub='the guests are arriving', style='dots', letter=12, weight='Font.Normal', size=62),
         icon_cols=[GILTC, TEALC, ROSEC, WALNUT])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
