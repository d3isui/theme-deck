"""Covehouse — a 1938 gothic romance: a shy young second wife brought home to a great grey house above the sea on the
Cornish coast, a long drive through banks of blood-red rhododendrons, sea mist, a boathouse in the cove, a cold housekeeper,
a dead first wife's monogram on everything and a red glow on the sky at the end. Light 'Seamist' by default (mist grey-blue
and rhododendron crimson), dark 'Nightdrive' (moonlit drive and a glow on the horizon)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
RHODO, LEAFC, MIST, GRANITE, SEAC = (170, 26, 46), (50, 74, 56), (200, 208, 212), (120, 124, 128), (70, 110, 130)

SEAM = variant('Covehouse', 'seamist', 'Seamist (light)', False,
    win=(228, 232, 234), view=(242, 244, 245), surf=(212, 218, 222), text=(28, 32, 38), muted=(100, 108, 116),
    accent=RHODO, selbg=(60, 70, 80), link=(50, 90, 120), visited=(120, 60, 80), pos=(60, 110, 80), neu=(170, 130, 50), neg=RHODO,
    line=(208, 214, 218), solid='#dce2e4', title_on=(28, 32, 38), title_off=(146, 154, 160), shadow=(20, 30, 40), band=(220, 226, 230), wave=SEAC)
NDRIVE = variant('Covehouse', 'nightdrive', 'Nightdrive (dark)', True,
    win=(20, 24, 30), view=(12, 14, 18), surf=(30, 34, 42), text=(226, 230, 236), muted=(130, 138, 150),
    accent=(220, 80, 90), selbg=(90, 30, 40), link=(170, 190, 210), visited=(210, 160, 180), pos=(140, 190, 160), neu=(220, 180, 100), neg=(240, 90, 90),
    line=(0, 0, 0), solid='#12161c', title_on=(232, 236, 242), title_off=(84, 92, 104), shadow=(0, 0, 0), band=(24, 28, 36), wave=(90, 120, 140))
V = (SEAM, NDRIVE)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a slow sea swell rolling along the foot of the band, with a crimson rhododendron bloom every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 4
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 6:.2f},{yb - 3:.2f} {b + 12:.2f},{yb:.2f} T{b + 24:.2f},{yb:.2f}', stroke=P['wave'], sw=1, sop=0.85 * a))
        out.append(pth(f'M{b:.2f},{yb + 2.6:.2f} Q{b + 6:.2f},{yb - 0.4:.2f} {b + 12:.2f},{yb + 2.6:.2f} T{b + 24:.2f},{yb + 2.6:.2f}', stroke=P['wave'], sw=0.7, sop=0.5 * a))
        cx, cy = b + 18, yb - 6
        out += [circ(cx + 2.2 * math.cos(k * 1.256), cy + 2.2 * math.sin(k * 1.256), 1.6, RHODO, a) for k in range(5)] + [circ(cx, cy, 0.7, (250, 220, 200), a)]
    return out

def btn(P, kind, st, bw, bh):
    """clusters of crimson rhododendron blossom in a ring of dark leaves; minimise and maximise are mist-pale"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = RHODO if kind == 'close' else ((214, 170, 180) if not P['dark'] else (150, 110, 130))
    if hov: col = mix(col, WHITE, 0.25)
    leaves = ''.join(f'<ellipse cx="{cx + 6 * math.cos(k * math.pi / 3):.2f}" cy="{cy + 6 * math.sin(k * math.pi / 3):.2f}" rx="3" ry="1.6" transform="rotate({k * 60} {cx + 6 * math.cos(k * math.pi / 3):.2f} {cy + 6 * math.sin(k * math.pi / 3):.2f})" style="fill:{hx(LEAFC)};fill-opacity:{op:.2f}"/>' for k in range(6))
    blooms = ''.join(circ(cx + 2.4 * math.cos(k * 1.256), cy + 2.4 * math.sin(k * 1.256), 2.8, col, op) for k in range(5))
    return leaves + blooms + glyph(kind, cx, cy, 1.6, (250, 240, 236), op, 1.2)

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10 + 2 * math.cos(k * 1.256), y + 9 + 2 * math.sin(k * 1.256), 1.4, RHODO, 0.9) for k in range(5)] if n == 'topright' else []

S = dict(name='Covehouse', slug='covehouse', default='seamist', aliases='light=seamist dark=nightdrive', variants=V,
         widget=('org.kde.covehouse.drive', 'Drive', '120,100,460,440'),
         font=('Elsie', 400, 15, 'elsie', 'Elsie-Regular.ttf'),
         wm_font='Elsie,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A great grey house above the sea, a long drive through blood-red rhododendrons, sea mist and a boathouse in the cove.',
         deco_desc='A mist-grey title band with a slow sea swell along its foot and a crimson rhododendron bloom every 24 px; blossom buttons',
         lnf_desc='A 1938 gothic romance on the Cornish coast: sea mist, a grey house and banks of crimson rhododendrons.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('wave', 1, 0.9), (RHODO, 1, 0.9)]),
         task=focus_task('wave', RHODO, r=4), pop_r=4, panel_r=4,
         splash=dict(title='Covehouse', sub='the drive winds on through the trees', style='dots', letter=3, weight='Font.Normal', size=68),
         icon_cols=[RHODO, LEAFC, MIST, SEAC])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
