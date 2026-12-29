"""Northlight — a fantasy trilogy that begins in an Oxford of honey-coloured stone and runs north into the Arctic: aurora
curtains over the ice, a brass truth-telling instrument ringed with tiny symbols, airships and witches' cloud-pine, and a
city glimpsed through the lights. Dark 'Aurora' by default (polar night, green and violet lights), light 'Scholars'
(honey stone, brass and oxblood leather)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
AURG, AURV, BRASSN, HONEY, OXB = (90, 230, 160), (150, 110, 220), (200, 160, 80), (220, 190, 130), (110, 40, 36)

AUR = variant('Northlight', 'aurora', 'Aurora (dark)', True,
    win=(12, 18, 30), view=(6, 10, 18), surf=(20, 28, 44), text=(226, 236, 240), muted=(130, 150, 170),
    accent=AURG, selbg=(40, 70, 90), link=(150, 220, 230), visited=(190, 160, 230), pos=AURG, neu=(230, 210, 110), neg=(240, 110, 110),
    line=(0, 0, 0), solid='#0a1020', title_on=(232, 242, 246), title_off=(80, 96, 120), shadow=(0, 0, 0), band=(14, 20, 34), rib=AURG)
SCHOL = variant('Northlight', 'scholars', 'Scholars (light)', False,
    win=(240, 230, 208), view=(248, 242, 228), surf=(228, 214, 186), text=(50, 34, 24), muted=(130, 108, 84),
    accent=OXB, selbg=(100, 50, 36), link=(60, 80, 120), visited=(110, 60, 90), pos=(80, 110, 60), neu=(190, 140, 40), neg=(170, 50, 40),
    line=(224, 210, 182), solid='#eadcbe', title_on=(50, 34, 24), title_off=(170, 154, 128), shadow=(70, 40, 20), band=(236, 222, 192), rib=BRASSN)
V = (AUR, SCHOL)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a ribbon of northern light rippling along the foot of the band: two thin waves, green over violet"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.3
    yb = by0 + TT - 5
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 6:.2f},{yb - 4:.2f} {b + 12:.2f},{yb:.2f} T{b + 24:.2f},{yb:.2f}', stroke=P['rib'], sw=1.2, sop=0.85 * a))
        out.append(pth(f'M{b:.2f},{yb + 2.4:.2f} Q{b + 6:.2f},{yb + 5:.2f} {b + 12:.2f},{yb + 2.4:.2f} T{b + 24:.2f},{yb + 2.4:.2f}', stroke=AURV if P['dark'] else OXB, sw=0.9, sop=0.6 * a))
    return out

def btn(P, kind, st, bw, bh):
    """small brass dials with a tick ring and a fine needle; close has an oxblood face"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    face = OXB if kind == 'close' else (246, 238, 220)
    rim = mix(BRASSN, WHITE, 0.3) if hov else BRASSN
    ticks = ''.join(rect(cx + 6.2 * math.cos(k * math.pi / 6) - 0.4, cy + 6.2 * math.sin(k * math.pi / 6) - 0.4, 0.8, 0.8, hexp(mix(rim, (0, 0, 0), 0.4), op)) for k in range(12))
    return circ(cx, cy, 8.4, rim, op) + circ(cx, cy, 7, face, op) + ticks + glyph(kind, cx, cy, 2, (40, 30, 20) if kind != 'close' else (246, 238, 220), op, 1.3)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 20:.2f},{y + 12:.2f} Q{x + w_ - 15:.2f},{y + 6:.2f} {x + w_ - 10:.2f},{y + 12:.2f}', stroke=P['rib'], sw=1.4, sop=0.8)]

S = dict(name='Northlight', slug='northlight', default='aurora', aliases='dark=aurora light=scholars', variants=V,
         widget=('org.kde.northlight.instrument', 'Instrument', '120,100,460,440'),
         font=('Spectral', 500, 15, 'spectral', 'Spectral-Medium.ttf'),
         wm_font='Spectral,12,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Aurora curtains over Arctic ice, a brass instrument ringed with tiny symbols and an old city of honey stone.',
         deco_desc='A polar-night title band with a ribbon of northern light rippling along its foot; small brass-dial buttons',
         lnf_desc='A fantasy trilogy that runs from honey-stone spires to the Arctic: aurora, brass and airships.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('rib', 2, 0.9), (AURV, 1, 0.6)]),
         task=focus_task('rib', BRASSN, r=6), pop_r=6, panel_r=6,
         splash=dict(title='Northlight', sub='a city behind the lights', style='dots', letter=4, weight='Font.Medium', size=66),
         icon_cols=[AURG, AURV, BRASSN, OXB])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
