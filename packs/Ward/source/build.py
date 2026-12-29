"""Ward — a 1960s state hospital ward: pale institutional green walls, a glassed-in nurses' station, little paper cups on a
tray at medication time, a schedule on a clipboard, music piped over a speaker, a card game in the day room and a heavy
console by the window that someone will one day lift. Light 'Dayroom' by default (mint green and white), dark 'Lightsout'
(the ward after the lamps go down)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
MINT, CUPW, STEELW, NURSE, CHARTW = (176, 212, 190), (250, 250, 246), (130, 140, 138), (170, 50, 50), (60, 90, 120)

DAY = variant('Ward', 'dayroom', 'Dayroom (light)', False,
    win=(226, 238, 230), view=(244, 249, 246), surf=(210, 226, 216), text=(28, 40, 34), muted=(96, 116, 106),
    accent=(50, 120, 96), selbg=(40, 90, 72), link=(30, 100, 120), visited=(110, 70, 110), pos=(50, 120, 70), neu=(170, 130, 30), neg=NURSE,
    line=(196, 214, 204), solid='#d4e6da', title_on=(28, 40, 34), title_off=(140, 160, 150), shadow=(20, 50, 36), band=(200, 224, 210), tile=(176, 204, 188))
NIGHT = variant('Ward', 'lightsout', 'Lightsout (dark)', True,
    win=(20, 30, 28), view=(12, 19, 18), surf=(30, 44, 40), text=(206, 228, 216), muted=(120, 150, 138),
    accent=(110, 190, 160), selbg=(40, 84, 70), link=(140, 200, 210), visited=(190, 160, 200), pos=(130, 200, 150), neu=(220, 190, 100), neg=(230, 100, 90),
    line=(0, 0, 0), solid='#121c1a', title_on=(214, 234, 222), title_off=(90, 114, 104), shadow=(0, 0, 0), band=(24, 38, 34), tile=(40, 62, 56))
V = (DAY, NIGHT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of wall tile along the foot of the band — grout lines every 12 px — with a little white paper cup on every
    other tile's sill"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT
    grout = mix(P['tile'], (0, 0, 0) if not P['dark'] else WHITE, 0.25)
    out = [band_rect(n, bx0, by0, bw, yb - 7, 7, hexp(P['tile'], a)), band_rect(n, bx0, by0, bw, yb - 8, 1, hexp(grout, a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for dx in (0, 12):
            if base + dx >= x0 and base + dx + 0.8 <= x1: out.append(rect(base + dx, yb - 7, 0.8, 7, hexp(grout, a)))
        cx = base + 18
        if cx - 3 < x0 or cx + 3 > x1: continue
        out.append(pth(f'M{cx - 2.6:.2f},{yb - 13:.2f} L{cx + 2.6:.2f},{yb - 13:.2f} L{cx + 1.8:.2f},{yb - 8:.2f} L{cx - 1.8:.2f},{yb - 8:.2f} Z', fill=CUPW, op=a, stroke=STEELW, sw=0.5, sop=0.6 * a))
    return out

def btn(P, kind, st, bw, bh):
    """square push buttons in a steel plate, like a nurse-call panel; close is red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    face = NURSE if kind == 'close' else (236, 236, 228)
    if hov: face = mix(face, WHITE, 0.3) if kind == 'close' else (255, 255, 250)
    dy = 1 if prs else 0
    return (rr(cx - 8.6, cy - 8.6, 17.2, 17.2, 2, STEELW, op) + circ(cx - 6.6, cy - 6.6, 0.7, (80, 86, 84), op) + circ(cx + 6.6, cy + 6.6, 0.7, (80, 86, 84), op)
            + rr(cx - 5.6, cy - 5.6 + dy, 11.2, 11.2, 1.6, mix(face, (0, 0, 0), 0.2), op) + rr(cx - 5.6, cy - 6.4 + dy, 11.2, 11.2, 1.6, face, op)
            + glyph(kind, cx, cy - 0.8 + dy, 2.2, WHITE if kind == 'close' else (40, 50, 46), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topleft': return []
    return [rect(x + 10, y + 6, 18, 2, hexp(STEELW, 0.8)), rr(x + 14, y + 4, 10, 4, 1, STEELW, 0.8)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 4 if n == 'topleft' else 0; i1 = 4 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(P['tile'], 1)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(STEELW, 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 4, 4), r=2, fill=hexp(P['accent'], 0.14), extra=pill_extra(side, hexp(P['accent']), 3, 0))
    return None

S = dict(name='Ward', slug='ward', default='dayroom', aliases='light=dayroom dark=lightsout', variants=V,
         widget=('org.kde.ward.station', 'Station', '120,100,460,440'),
         font=('Archivo Narrow', 600, 14, 'archivonarrow', 'ArchivoNarrow[wght].ttf'),
         wm_font='Archivo Narrow,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A 1960s hospital ward: mint-green tile, a glassed-in station, paper cups on a tray and music over a speaker.',
         deco_desc='A pale-green title band over a strip of wall tile with a paper cup on the sill every 24 px; nurse-call push buttons',
         lnf_desc='A 1960s state hospital ward: institutional green, a nurses\' station and a schedule on a clipboard.',
         geo=dict(title_edge=(5, 14), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='WARD', sub='lights out at nine', style='blocks', letter=14, weight='Font.DemiBold', size=70),
         icon_cols=[MINT, CUPW, STEELW, NURSE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
