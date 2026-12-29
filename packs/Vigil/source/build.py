"""Vigil — a kitsch roadside shrine at night: gilded frames, a halo of gold rays with pink and cyan sparks, hot-pink
hibiscus, green filigree, purple damask behind it all. Dark 'Midnight' (black velvet) and light 'Candle' (wax cream)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
GOLD, PINKF, CYAN, LEAF, PLUM = (232, 190, 50), (244, 70, 120), (60, 200, 232), (60, 150, 70), (92, 40, 104)
MID = dict(key='midnight', label='Midnight (dark)', id='VigilMidnight', name='Vigil Midnight', plasma='VigilMidnight',
    win=(16, 11, 16), view=(10, 7, 10), surf=(32, 21, 34), header=(26, 16, 28), text=(250, 236, 214), muted=(182, 152, 142),
    accent=GOLD, selbg=(236, 58, 118), seltext=(255, 255, 255), link=(70, 204, 236), visited=(250, 130, 176), pos=(100, 200, 100),
    neu=(240, 196, 50), neg=(240, 64, 64), hover=(236, 58, 118), comp_bg=(250, 242, 226), comp_text=(40, 20, 20), icons='breeze-dark',
    solid='#0e0a0e', gold=GOLD)
CANDLE = dict(key='candle', label='Candle (light)', id='VigilCandle', name='Vigil Candle', plasma='VigilCandle',
    win=(250, 242, 226), view=(255, 250, 240), surf=(240, 228, 206), header=(246, 230, 200), text=(42, 20, 22), muted=(122, 92, 82),
    accent=(196, 146, 18), selbg=(216, 40, 100), seltext=(255, 255, 255), link=(0, 128, 160), visited=(150, 40, 100), pos=(50, 128, 60),
    neu=(196, 136, 0), neg=(200, 40, 40), hover=(216, 40, 100), comp_bg=(16, 11, 16), comp_text=(250, 236, 214), icons='breeze',
    solid='#f1e6d0', gold=(196, 150, 30))
VARIANTS = (MID, CANDLE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is MID:
        ansi = [((40, 28, 42), (120, 100, 116)), ((240, 64, 64), (255, 120, 110)), ((100, 200, 100), (150, 226, 140)), ((240, 196, 50), (250, 220, 120)),
                ((100, 150, 240), (150, 186, 250)), ((236, 58, 118), (250, 130, 170)), ((70, 204, 236), (150, 230, 246)), ((226, 212, 196), (255, 250, 240))]
    else:
        ansi = [((42, 20, 22), (122, 92, 82)), ((190, 36, 36), (220, 70, 66)), ((44, 118, 52), (66, 146, 70)), ((170, 116, 0), (200, 146, 20)),
                ((40, 76, 150), (66, 104, 180)), ((196, 30, 96), (222, 70, 130)), ((0, 116, 140), (0, 146, 170)), ((204, 190, 170), (255, 252, 244))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ ornaments
def hibiscus(cx, cy, r, a=1.0, leaves=False):
    """five round petals, a darker throat and a gold stamen (and two leaves behind it)"""
    out = []
    if leaves:
        for ang in (-0.5, 2.6):
            lx, ly = cx + r * 0.95 * math.cos(ang), cy + r * 0.95 * math.sin(ang)
            pts = []
            for k in range(16):   # a leaf: an ellipse turned along its angle, as a plain polygon so it can be clipped
                t = 2 * math.pi * k / 16; ex_, ey_ = r * 0.55 * math.cos(t), r * 0.28 * math.sin(t)
                pts.append(f'{lx + ex_ * math.cos(ang) - ey_ * math.sin(ang):.2f},{ly + ex_ * math.sin(ang) + ey_ * math.cos(ang):.2f}')
            out.append(f'<polygon points="{" ".join(pts)}" style="fill:{hx(LEAF)};fill-opacity:{a}"/>')
    for i in range(5):
        ang = -math.pi / 2 + i * 2 * math.pi / 5
        out.append(f'<circle cx="{cx + r * 0.5 * math.cos(ang):.2f}" cy="{cy + r * 0.5 * math.sin(ang):.2f}" r="{r * 0.5:.2f}" style="fill:{hx(PINKF)};fill-opacity:{a}"/>')
    out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.32:.2f}" style="fill:{hx((180, 30, 70))};fill-opacity:{a}"/>')
    out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.13:.2f}" style="fill:{hx((255, 220, 80))};fill-opacity:{a}"/>')
    return out
def rays(cx, cy, r0, r1, n, a=1.0, sparks=True):
    """a halo: gold rays, every third one a pink or cyan spark"""
    out = []
    for i in range(n):
        ang = 2 * math.pi * i / n
        col = (PINKF if i % 6 == 0 else CYAN) if (sparks and i % 3 == 0) else GOLD
        rr = r1 if i % 2 == 0 else r0 + (r1 - r0) * 0.6
        out.append(f'<path d="M{cx + r0 * math.cos(ang):.2f},{cy + r0 * math.sin(ang):.2f} L{cx + rr * math.cos(ang):.2f},{cy + rr * math.sin(ang):.2f}" '
                   f'style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.3;stroke-linecap:round"/>')
    return out
DP = 24
def damask(rgb, a):
    """a faint lattice of diamonds with a dot in each (centre piece, tiled)"""
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        h = DP / 2
        return [f'<path d="M{x + h},{y} L{x + DP},{y + h} L{x + h},{y + DP} L{x},{y + h} Z" style="fill:none;stroke:{hx(rgb)};stroke-opacity:{a};stroke-width:1"/>',
                f'<circle cx="{x + h}" cy="{y + h}" r="1.6" style="fill:{hx(rgb)};fill-opacity:{a * 1.3:.2f}"/>']
    return ex
def corner_flowers(r=7.5, corners=('topleft', 'bottomright'), inset=10):
    def ex(n, x, y, w_, h_):
        if n not in corners: return []
        cx = x + inset if 'left' in n else x + w_ - inset
        cy = y + inset if n.startswith('top') else y + h_ - inset
        return hibiscus(cx, cy, r, leaves=True)
    return ex

# ------------------------------------------------------------------ plasma styles: gilded frames, hibiscus corners, damask
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is MID
    G = hexp(P['gold'])
    DAM = damask(PLUM if dark else (200, 170, 120), 0.35 if dark else 0.22)
    frame_ = lambda r, b, m, flowers=True: dict(borders=(b,) * 4, C=DP, tile_center=True, r=r, fill=cls('Background', 0.97), line=G, lw=2, margins=m,
                                                extra=chain(DAM, lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 4, hexp(P['gold'], 0.55)),
                                                            corner_flowers() if flowers else None),
                                                shadow=(18, r, 0.5 if dark else 0.2, 4, (30, 10, 20)))
    return dict(
        dialog=frame_(8, 18, (20, 20, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(8, 8, 0, 0), fill=cls('Background', 0.96), line=G, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, G)] if n.startswith('bottom') else [], margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 8, 8), fill=cls('Background', 0.96), line=G, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, G)] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(frame_(10, 16, (18, 5, 18, 5)), extra=chain(DAM, lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, 10, 4, hexp(P['gold'], 0.55)),
                                                                   corner_flowers(6, ('topleft', 'bottomleft', 'topright', 'bottomright'), 8))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.97), line=G, lw=1.5, margins=(12, 7, 12, 7)),
        widget=frame_(10, 20, (24, 24, 24, 22)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=4, fill=cls('Highlight', 0.15)), focus=dict(r=4, line=cls('Highlight'), lw=1),
                      selected=dict(r=4, fill=cls('Highlight', 0.38)), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.48))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(P['gold'], 0.16), line=hexp(P['gold'], 0.8), lw=1.2,
                          extra=pill_extra(side, hexp(PINKF), 2.5, 3)),
            'hover': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(P['gold'], 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=6, fill=cls('NeutralText', 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(P['gold'], 0.5), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Gilded frames, hibiscus in the corners, damask behind.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a halo burst and a hibiscus on the left; gold medallion buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is MID
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 12, BH=32 + 2 + 12, rtop=8,
             shadow=(24, 0.55 if dark else 0.22, 0.1, 6, (30, 10, 20)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (8 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (8 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 5, x1 - x0, 1, hexp(P['gold'], 0.7 * a)), rect(x0, by0 + TT - 2.5, x1 - x0, 1.6, hexp(P['gold'], a))]
        if nn == 'topleft':
            cx, cy = bx0 + 22, by0 + TT / 2 - 2
            out += rays(cx, cy, 8, 15, 24, a)
            out.append(f'<circle cx="{cx}" cy="{cy}" r="7" style="fill:none;stroke:{hx(P["gold"])};stroke-opacity:{a};stroke-width:1.6"/>')
            out += hibiscus(cx, cy, 8, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['gold'], 1 if act else 0.4), rtop=8, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        fill = PINKF if kind == 'close' else (LEAF if kind in ('maximize', 'restore') else CYAN)
        G = {'close': f'M{cx-2.8},{cy-2.8} L{cx+2.8},{cy+2.8} M{cx+2.8},{cy-2.8} L{cx-2.8},{cy+2.8}', 'maximize': f'M{cx},{cy-3.2} L{cx},{cy+3.2} M{cx-3.2},{cy} L{cx+3.2},{cy}',
             'restore': f'M{cx-3.2},{cy} L{cx+3.2},{cy}', 'minimize': f'M{cx-3.2},{cy} L{cx+3.2},{cy}'}.get(kind)
        out = []
        if hov or prs: out += rays(cx, cy, 8.5, 11.5, 16, 1, sparks=False)
        out.append(f'<circle cx="{cx}" cy="{cy}" r="7.5" style="fill:{hx(fill)};fill-opacity:{(0.95 if (hov or prs) else 0.0)};stroke:{hx(P["gold"])};stroke-opacity:{op};stroke-width:1.8"/>')
        if not (hov or prs): out.append(f'<circle cx="{cx}" cy="{cy}" r="3" style="fill:{hx(fill)};fill-opacity:{op}"/>')
        elif G: out.append(f'<path d="{G}" style="fill:none;stroke:#ffffff;stroke-width:1.8;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(26, 26))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'), rc_layout(g, (6, 6), (16, 16), 26, 26, 26, 2, (60, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A halo burst and a hibiscus by the title, gold rules; medallion buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.vigil.{P['key']}.desktop", P['name'], 'A kitsch shrine: gold halos, hibiscus and damask.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['gold']), hx(PINKF), 'VIGIL', 'lighting the candles', 'Rubik Dirt', 'dots', letter=8, size=58))

install_widget(HERE, PKG, 'org.kde.vigil.candle')
write_env(ROOT, 'Vigil', 'vigil', VARIANTS, 'midnight', 'dark=midnight light=candle night=midnight day=candle',
          lambda P: P['plasma'], widgets='org.kde.vigil.candle@120,100,400,520',
          extra={'WM_FONT': 'Rubik Dirt,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
