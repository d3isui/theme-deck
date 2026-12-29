"""Blockfaded — a 1994 Queens rap debut, ten tracks of nearly perfect street poetry: a faded sepia sleeve where a boyhood
photo is printed over identical brick tower blocks, a bridge in the haze, cassette tapes, project courtyards, park benches
and a young narrator watching everything. Light 'Sepia' by default (faded brown photo tones), dark 'Courtyard lights'
(the towers at night, windows lit)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SEPIA, BRICKB, HAZE2, LITB, TAPE2 = (170, 130, 90), (120, 80, 56), (226, 210, 186), (250, 210, 120), (40, 36, 34)

SEPV = variant('Blockfaded', 'sepia', 'Sepia (light)', False,
    win=(236, 226, 208), view=(246, 240, 228), surf=(222, 208, 184), text=(50, 36, 24), muted=(124, 104, 84),
    accent=(140, 90, 50), selbg=(100, 70, 46), link=(80, 80, 110), visited=(110, 70, 80), pos=(90, 110, 60), neu=(180, 130, 40), neg=(170, 60, 40),
    line=(222, 210, 188), solid='#e8dcc6', title_on=(50, 36, 24), title_off=(166, 150, 128), shadow=(60, 40, 20), band=(228, 214, 190), tower=BRICKB, window=(200, 180, 150))
NIGHTBL = variant('Blockfaded', 'courtyard', 'Courtyard lights (dark)', True,
    win=(30, 24, 20), view=(19, 15, 12), surf=(43, 35, 29), text=(240, 228, 210), muted=(160, 140, 120),
    accent=LITB, selbg=(100, 70, 40), link=(230, 200, 160), visited=(210, 170, 170), pos=(170, 200, 140), neu=LITB, neg=(240, 100, 80),
    line=(0, 0, 0), solid='#1e1814', title_on=(246, 234, 216), title_off=(112, 96, 80), shadow=(0, 0, 0), band=(36, 29, 24), tower=(70, 50, 38), window=LITB)
V = (SEPV, NIGHTBL)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a row of identical brick tower blocks along the foot of the band, each with two columns of small windows"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        out.append(rect(b + 2, yb - 11, 8, 11, hexp(P['tower'], a)))
        for r in range(4):
            for c in range(2):
                out.append(rect(b + 3.4 + c * 3.4, yb - 10 + r * 2.6, 1.6, 1.4, hexp(P['window'], 0.85 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """brass subway tokens with a cut-out centre; close is a red token"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = (180, 60, 40) if kind == 'close' else (190, 150, 80)
    if hov: col = mix(col, WHITE, 0.3)
    return (circ(cx, cy, 8, mix(col, (0, 0, 0), 0.25), op) + circ(cx, cy, 7, col, op) + circ(cx, cy, 5, None, op, stroke=mix(col, (0, 0, 0), 0.3), sw=0.6, sop=op)
            + glyph(kind, cx, cy, 1.8, (40, 26, 16), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 16, y + 4, 6, 10, hexp(P['tower'], 0.9)), rect(x + w_ - 15, y + 6, 1.4, 1.4, hexp(P['window'], 0.9)), rect(x + w_ - 12.6, y + 9, 1.4, 1.4, hexp(P['window'], 0.9))] if n == 'topright' else []

S = dict(name='Blockfaded', slug='blockfaded', default='sepia', aliases='light=sepia dark=courtyard', variants=V,
         widget=('org.kde.blockfaded.projects', 'Projects', '120,100,460,440'),
         font=('Schibsted Grotesk', 700, 14, 'schibsted', 'SchibstedGrotesk[wght].ttf'),
         wm_font='Schibsted Grotesk,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A faded sepia photo printed over identical brick tower blocks, a bridge in the haze, cassettes and park benches.',
         deco_desc='A faded-sepia title band with a row of identical brick tower blocks along its foot; brass subway-token buttons',
         lnf_desc='A 1994 Queens rap debut: faded sepia, identical brick towers, a bridge in the haze and cassette tapes.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('tower', 2, 0.95), ('window', 1, 0.8)]),
         task=focus_task('tower', 'window', r=2), pop_r=2, panel_r=2,
         splash=dict(title='BLOCKFADED', sub='everything seen from the bench', style='bar', letter=4, weight='Font.Bold', size=54),
         icon_cols=[SEPIA, BRICKB, HAZE2, LITB])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
