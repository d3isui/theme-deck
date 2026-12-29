"""Redclay — a 1936 epic of the American South through the Civil War and after, kept to its landscape and its headstrong
heroine's resolve: red Georgia earth, a lone oak black against a burning orange sky, magnolias and wisteria, a ballgown
cut from green velvet curtains, and a city burning on the skyline. Dark 'Sunset'
by default (molten orange sky and black silhouette), light 'Magnolia' (cream blossom, leaf green and red earth)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CLAY, EMBERR, MAGW, VELVET, SILR = (170, 70, 40), (240, 130, 50), (246, 238, 220), (40, 90, 60), (24, 14, 12)

SUNSET = variant('Redclay', 'sunset', 'Sunset (dark)', True,
    win=(36, 18, 14), view=(22, 10, 8), surf=(50, 26, 20), text=(250, 228, 204), muted=(190, 140, 110),
    accent=EMBERR, selbg=(130, 56, 26), link=(250, 190, 130), visited=(230, 170, 180), pos=(170, 200, 130), neu=(250, 200, 90), neg=(250, 100, 70),
    line=(0, 0, 0), solid='#24120e', title_on=(255, 232, 206), title_off=(140, 90, 70), shadow=(0, 0, 0), band=(150, 60, 26), sil=SILR)
MAG = variant('Redclay', 'magnolia', 'Magnolia (light)', False,
    win=(246, 240, 226), view=(252, 248, 238), surf=(234, 224, 204), text=(50, 30, 24), muted=(130, 104, 90),
    accent=CLAY, selbg=(120, 50, 30), link=(50, 90, 70), visited=(110, 60, 80), pos=VELVET, neu=(190, 140, 40), neg=(180, 50, 30),
    line=(232, 220, 200), solid='#f2e8d4', title_on=(50, 30, 24), title_off=(172, 152, 136), shadow=(70, 40, 20), band=(244, 232, 212), sil=(80, 60, 50))
V = (SUNSET, MAG)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a red-earth horizon along the foot of the band, a spreading oak in black silhouette standing on it every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.4
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 2.4, 2.4, hexp(CLAY if not P['dark'] else SILR, a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        cx = b + 12
        out.append(rect(cx - 0.8, yb - 8, 1.6, 6, hexp(P['sil'], a)))
        out += [circ(cx - 4, yb - 9, 3.4, P['sil'], a), circ(cx + 3.6, yb - 9.6, 3.8, P['sil'], a), circ(cx - 0.4, yb - 12.4, 3.6, P['sil'], a), circ(cx + 6.4, yb - 7.4, 2.2, P['sil'], a), circ(cx - 7, yb - 7, 2, P['sil'], a)]
    return out

def btn(P, kind, st, bw, bh):
    """magnolia blossoms: cream cupped petals round a green heart; the close blossom blushes red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    pet = (220, 120, 100) if kind == 'close' else MAGW
    if hov: pet = mix(pet, (255, 220, 200), 0.4)
    petals = ''.join(f'<ellipse cx="{cx + 4 * math.cos(k * 2 * math.pi / 5 - 1.57):.2f}" cy="{cy + 4 * math.sin(k * 2 * math.pi / 5 - 1.57):.2f}" rx="3.6" ry="2.4" transform="rotate({k * 72 - 90} {cx + 4 * math.cos(k * 2 * math.pi / 5 - 1.57):.2f} {cy + 4 * math.sin(k * 2 * math.pi / 5 - 1.57):.2f})" style="fill:{hx(pet)};fill-opacity:{op:.2f};stroke:{hx(mix(pet, (0, 0, 0), 0.2))};stroke-width:0.5"/>' for k in range(5))
    return petals + circ(cx, cy, 2.2, (110, 130, 70), op) + glyph(kind, cx, cy, 1.2, (40, 30, 20), op, 1)

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 12, y + 10, 4, EMBERR, 0.6), circ(x + w_ - 12, y + 10, 2.4, (255, 200, 120), 0.9)] if n == 'topright' else []

S = dict(name='Redclay', slug='redclay', default='sunset', aliases='dark=sunset light=magnolia', variants=V,
         widget=('org.kde.redclay.horizon', 'Skyline', '120,100,460,440'),
         font=('Berkshire Swash', 400, 15, 'berkshireswash', 'BerkshireSwash-Regular.ttf'),
         wm_font='Berkshire Swash,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Red Georgia earth, a lone oak black against a burning orange sky, magnolias and a gown cut from velvet curtains.',
         deco_desc='A burnt-orange title band with a red-earth horizon along its foot and a spreading oak silhouette every 24 px; magnolia buttons',
         lnf_desc='A sweeping Southern epic kept to its landscape: red earth, a lone oak against a burning sky and magnolias.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=16),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(CLAY, 2, 0.95), (EMBERR, 1, 0.8)]),
         task=focus_task(EMBERR, VELVET, r=4), pop_r=4, panel_r=4,
         splash=dict(title='Redclay', sub='red earth under a burning sky', style='dots', letter=2, weight='Font.Normal', size=70),
         icon_cols=[CLAY, EMBERR, MAGW, VELVET])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
