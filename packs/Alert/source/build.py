"""Alert — a lone infiltrator slipping into an island weapons base through the snow: the ink-wash brushwork of the
box art in cool greys, a cyan radar with vision cones, cold steel, and one red exclamation when you're seen.
Dark 'Stealth' by default (night-blue steel and snow), light 'Ink' (rice paper and sumi brushwork)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SUMI, RADAR, SEEN, CAUTION, SNOW, STEELB = (28, 28, 32), (90, 220, 230), (220, 30, 36), (240, 200, 60), (230, 236, 240), (60, 76, 96)

STEALTH = variant('Alert', 'stealth', 'Stealth (dark)', True,
    win=(20, 26, 34), view=(12, 16, 22), surf=(30, 38, 50), text=(220, 228, 236), muted=(130, 146, 162),
    accent=RADAR, selbg=(40, 70, 100), link=(140, 210, 240), visited=(200, 160, 220), pos=(120, 210, 150), neu=CAUTION, neg=SEEN,
    line=(0, 0, 0), solid='#141c26', title_on=(226, 236, 246), title_off=(100, 114, 130), shadow=(0, 0, 6), band=(26, 34, 44), brush=(150, 168, 186))
INK = variant('Alert', 'ink', 'Ink (light)', False,
    win=(228, 228, 224), view=(240, 240, 236), surf=(214, 214, 208), text=SUMI, muted=(106, 106, 104),
    accent=SEEN, selbg=(60, 64, 72), link=(40, 70, 110), visited=(110, 60, 80), pos=(50, 110, 70), neu=(170, 120, 20), neg=SEEN,
    line=(170, 170, 166), solid='#9a9c9e', title_on=SUMI, title_off=(156, 156, 152), shadow=(20, 20, 24), band=(220, 220, 216), brush=SUMI)
V = (STEALTH, INK)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a dry ink-brush stroke along the foot: a band that thickens and thins every 24 px, with bristle gaps"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 4
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    out = []
    for base in range(int(k0), int(x1) + 24, 24):
        l, r = max(x0, base), min(x1, base + 24)
        if r - l < 0.5: continue
        def th(x): return 1.4 + 1.2 * (0.5 + 0.5 * math.sin((x - origin) / 24 * 2 * math.pi))
        top = f'M{l:.2f},{y - th(l):.2f} Q{(l + r) / 2:.2f},{y - th((l + r) / 2) - 0.4:.2f} {r:.2f},{y - th(r):.2f}'
        out.append(pth(top + f' L{r:.2f},{y + th(r) * 0.7:.2f} Q{(l + r) / 2:.2f},{y + th((l + r) / 2) * 0.7:.2f} {l:.2f},{y + th(l) * 0.7:.2f} Z', fill=P['brush'], op=0.85 * a))
        for gx, gw in ((base + 5, 3), (base + 15, 2)):
            if x0 <= gx and gx + gw <= x1:
                out.append(rect(gx, y - 0.3, gw, 0.7, hexp(P['band'], a)))
    return out

def btn(P, kind, st, bw, bh):
    """ink-brush rings, like a sumi enso; close turns alert red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = SEEN if kind == 'close' else P['brush']
    if hov: col = mix(col, WHITE if P['dark'] else (0, 0, 0), 0.25)
    out = []
    if hov or prs: out.append(circ(cx, cy, 8, col, op * 0.18))
    out.append(f'<path d="M{cx + 2:.2f},{cy - 7.6:.2f} A7.6,7.6 0 1,1 {cx - 4.6:.2f},{cy - 6:.2f}" '
               f'style="fill:none;stroke:{hx(col)};stroke-width:2.2;stroke-linecap:round;stroke-opacity:{op:.2f}"/>')
    out.append(glyph(kind, cx, cy, 2.0, col, op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small red exclamation tick in the top-right corner of popups"""
    if n != 'topright': return []
    return [rect(x + w_ - 13, y + 5, 2.4, 7, hexp(SEEN, 0.9)), rect(x + w_ - 13, y + 13.5, 2.4, 2.4, hexp(SEEN, 0.9))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.4, hexp(P['brush'], 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(RADAR if P['dark'] else STEELB, 0.14), extra=pill_extra(side, hexp(RADAR if P['dark'] else SEEN), 2, 1))
    return None

S = dict(name='Alert', slug='alert', default='stealth', aliases='dark=stealth light=ink', variants=V,
         widget=('org.kde.alert.radar', 'Radar', '120,100,460,440'),
         font=('B612 Mono', 400, 12, 'b612mono', 'B612Mono-Regular.ttf'),
         wm_font='B612 Mono,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Ink-wash brushwork in cool greys, a cyan radar with vision cones and one red exclamation.',
         deco_desc='A cool title band over a dry ink-brush stroke; brushed enso ring buttons, the close in alert red',
         lnf_desc='A lone infiltrator in an island base in the snow: ink brushwork, a cyan radar and a red alert.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=13),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='alert', sub='keep out of sight', style='bar', letter=14, weight='Font.Normal', size=60),
         icon_cols=[RADAR, SEEN, STEELB, SNOW])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
