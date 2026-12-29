"""Scrawl — a mid-90s rain-soaked detective thriller: it never stops raining on a grimy city, desk lamps in a squad room,
hundreds of tiny handwritten notebooks, a title sequence of scratched film and jittering type, and a long drive out to the
pylons in the desert. Dark 'Casefile' by default (grime olive-black and scratchy off-white), light 'Notebook' (yellowed
ruled paper and blue-black ink)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GRIME, BONE, RUSTS, LAMP, INKS = (36, 38, 30), (222, 214, 190), (140, 60, 40), (220, 190, 110), (30, 36, 60)

CASE = variant('Scrawl', 'casefile', 'Casefile (dark)', True,
    win=(28, 29, 24), view=(18, 19, 15), surf=(40, 41, 34), text=(222, 214, 192), muted=(140, 134, 116),
    accent=LAMP, selbg=(90, 70, 40), link=(210, 190, 140), visited=(190, 150, 140), pos=(150, 170, 110), neu=(210, 180, 90), neg=(200, 90, 70),
    line=(0, 0, 0), solid='#1a1b16', title_on=(226, 218, 196), title_off=(100, 98, 86), shadow=(0, 0, 0), band=(24, 25, 20), mark=BONE)
NOTE = variant('Scrawl', 'notebook', 'Notebook (light)', False,
    win=(238, 230, 204), view=(246, 240, 220), surf=(226, 216, 186), text=(30, 34, 52), muted=(110, 106, 96),
    accent=(60, 70, 120), selbg=(50, 56, 90), link=(40, 60, 130), visited=(110, 60, 80), pos=(70, 110, 60), neu=(170, 120, 30), neg=RUSTS,
    line=(214, 204, 172), solid='#ece2c4', title_on=(30, 34, 52), title_off=(160, 152, 130), shadow=(60, 50, 30), band=(240, 232, 206), mark=INKS)
V = (CASE, NOTE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

# one 24 px cell of hand-scratched marks: short wobbly strokes and a struck-through tally
SCR = ('M6,-7 L6.5,-1', 'M9,-7.2 L9.3,-1.2', 'M12,-7 L11.7,-1', 'M15,-6.8 L15.3,-1.4', 'M4.4,-2.4 L17,-6')
def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """scratchy hand-made marks — tallies struck through, a squiggle — scraped along the foot of the title band"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.3
    yb = by0 + TT - 2
    out = [band_rect(n, bx0, by0, bw, yb + 0.6, 0.6, hexp(P['mark'], 0.35 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        if base < x0 or base + 24 > x1: continue
        out.append(pth(_shift(base, yb), stroke=P['mark'], sw=1.1, sop=0.8 * a))
    return out

def _shift(bx, by):
    out = []
    for s in SCR:
        toks = s.replace('M', ' M ').replace('L', ' L ').replace('Q', ' Q ').split()
        for tk in toks:
            if ',' in tk:
                x, y = tk.split(','); out.append(f'{bx + float(x):.2f},{by + float(y):.2f}')
            else: out.append(tk)
    return ' '.join(out)

def btn(P, kind, st, bw, bh):
    """pushpins pressed into a board — a bone-white head, the close a rust-red one"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    head = RUSTS if kind == 'close' else (BONE if P['dark'] else (60, 68, 110))
    if hov: head = mix(head, WHITE, 0.25)
    return (circ(cx + 1.4, cy + 1.6, 7.6, (0, 0, 0), op * 0.3) + circ(cx, cy, 7.6, mix(head, (0, 0, 0), 0.3), op) + circ(cx - 0.4, cy - 0.6, 6.4, head, op)
            + circ(cx - 2.4, cy - 2.6, 1.6, WHITE, op * 0.4) + glyph(kind, cx - 0.4, cy - 0.6, 2, (20, 20, 18) if kind != 'close' and P['dark'] else (240, 234, 220), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 30:.2f},{y + 10:.2f} L{x + w_ - 12:.2f},{y + 8:.2f} M{x + w_ - 28:.2f},{y + 13:.2f} L{x + w_ - 16:.2f},{y + 12:.2f}', stroke=P['mark'], sw=0.9, sop=0.6)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 4 if n == 'topleft' else 0; i1 = 4 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['mark'], 0.6)), rect(x + i0 + 3, y + 3, w_ - i0 - i1 - 6, 0.6, hexp(P['mark'], 0.3))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 4, 4), r=1, fill=hexp(P['mark'], 0.12), extra=pill_extra(side, hexp(P['accent']), 2, 0))
    return None

S = dict(name='Scrawl', slug='scrawl', default='casefile', aliases='dark=casefile light=notebook', variants=V,
         widget=('org.kde.scrawl.notebook', 'Notebook', '120,100,460,440'),
         font=('Caveat', 600, 16, 'caveat', 'Caveat[wght].ttf'),
         wm_font='Caveat,13,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A grimy city where it never stops raining, desk lamps in a squad room and notebooks filled in tiny handwriting.',
         deco_desc='A grime-dark title band with a struck-through tally of four scratched along its foot every 24 px; pushpin buttons',
         lnf_desc='A mid-90s rain-soaked detective thriller: grime, desk lamps, scratched film and handwritten notebooks.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=1, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='scrawl', sub='it is still raining', style='dots', letter=2, weight='Font.DemiBold', size=72),
         icon_cols=[BONE, RUSTS, LAMP, GRIME])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
