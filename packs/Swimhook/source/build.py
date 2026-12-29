"""Swimhook — a 1991 grunge breakthrough with an underwater sleeve: a sunlit swimming pool seen from below, rippling light
nets across deep blue water, bubbles going up and a striped swim ring floating overhead; loud-quiet-loud
guitars and teenage boredom. Dark 'Deepend' by default (deep pool blue and caustic light), light 'Shallows' (bright aqua
and white tile)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
DEEP, AQUA, CAUSTIC, NOTEG, HOOK = (10, 60, 130), (60, 170, 220), (200, 236, 255), (150, 190, 140), (180, 186, 196)

DEEPV = variant('Swimhook', 'deepend', 'Deepend (dark)', True,
    win=(10, 30, 54), view=(5, 18, 34), surf=(16, 44, 76), text=(222, 238, 250), muted=(120, 160, 196),
    accent=AQUA, selbg=(20, 80, 140), link=(150, 210, 250), visited=(180, 170, 240), pos=(130, 220, 170), neu=(240, 210, 100), neg=(250, 100, 100),
    line=(0, 0, 0), solid='#08203a', title_on=(232, 244, 252), title_off=(80, 114, 150), shadow=(0, 0, 0), band=(12, 40, 72), ripple=CAUSTIC)
SHAL = variant('Swimhook', 'shallows', 'Shallows (light)', False,
    win=(226, 242, 248), view=(240, 250, 252), surf=(208, 232, 242), text=(12, 40, 64), muted=(90, 130, 156),
    accent=(20, 110, 180), selbg=(20, 80, 130), link=(20, 100, 170), visited=(90, 70, 150), pos=(30, 140, 100), neu=(190, 140, 30), neg=(200, 60, 60),
    line=(204, 228, 238), solid='#d8eef6', title_on=(12, 40, 64), title_off=(130, 164, 186), shadow=(10, 40, 70), band=(214, 238, 248), ripple=(40, 140, 200))
V = (DEEPV, SHAL)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a rippling waterline along the foot of the band with bubbles rising from it"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.3
    yb = by0 + TT - 3
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 3:.2f},{yb - 1.6:.2f} {b + 6:.2f},{yb:.2f} T{b + 12:.2f},{yb:.2f} T{b + 18:.2f},{yb:.2f} T{b + 24:.2f},{yb:.2f}', stroke=P['ripple'], sw=1, sop=0.85 * a))
        for dx, dy, r in ((5, 4, 1.4), (7, 8, 0.9), (17, 5, 1.1), (16, 10, 0.7)):
            out.append(circ(b + dx, yb - dy, r, None, a, stroke=P['ripple'], sw=0.6, sop=0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """big round air bubbles with a bright highlight; the close bubble is tinted red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    rim = (240, 110, 110) if kind == 'close' else P['ripple']
    if hov: rim = mix(rim, WHITE, 0.4)
    return (circ(cx, cy, 7.6, rim, op * 0.15) + circ(cx, cy, 7.6, None, op, stroke=rim, sw=1.4, sop=op)
            + pth(f'M{cx - 4.6:.2f},{cy - 1:.2f} A5,5 0 0,1 {cx - 0.6:.2f},{cy - 5:.2f}', stroke=WHITE, sw=1.2, sop=op * 0.8) + glyph(kind, cx, cy, 1.8, rim, op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 12, 2.4, None, 0.9, stroke=P['ripple'], sw=0.8, sop=0.85), circ(x + w_ - 13, y + 6, 1.4, None, 0.9, stroke=P['ripple'], sw=0.7, sop=0.85)] if n == 'topright' else []

S = dict(name='Swimhook', slug='swimhook', default='deepend', aliases='dark=deepend light=shallows', variants=V,
         widget=('org.kde.swimhook.pool', 'Pool', '120,100,460,440'),
         font=('Hanken Grotesk', 700, 14, 'hankengrotesk', 'HankenGrotesk[wght].ttf'),
         wm_font='Hanken Grotesk,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A sunlit swimming pool seen from below: rippling light nets on deep blue, bubbles, and a striped swim ring overhead.',
         deco_desc='A pool-blue title band with a rippling waterline along its foot and bubbles rising; air-bubble buttons',
         lnf_desc='A 1991 grunge breakthrough: a pool seen from underwater, caustic light and bubbles rising.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('ripple', 1, 0.9), (AQUA, 2, 0.8)]),
         task=focus_task('ripple', AQUA, r=6), pop_r=6, panel_r=6,
         splash=dict(title='swimhook', sub='sunlight on the pool floor', style='bar', letter=4, weight='Font.Bold', size=60),
         icon_cols=[DEEP, AQUA, CAUSTIC, NOTEG])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
