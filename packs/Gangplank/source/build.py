"""Gangplank — the deck of a pirate galleon at sunset: weathered plank wood with nail heads, twisted rope
rigging round every edge, gold doubloons and a sky going yellow to orange. Light 'Sunset' and dark 'Hold'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
WOOD, WOOD2, WOODD, ROPE, ROPED, COIN, COIND, SUN = (150, 96, 52), (126, 78, 40), (70, 42, 22), (214, 178, 112), (150, 116, 62), (255, 204, 40), (196, 132, 10), (255, 150, 40)
SUNSET = dict(key='sunset', label='Sunset (light)', id='GangplankSunset', name='Gangplank Sunset', plasma='GangplankSunset',
    win=(250, 236, 204), view=(255, 247, 228), surf=(240, 220, 180), header=(244, 226, 188), text=(52, 30, 14), muted=(124, 92, 60),
    accent=(190, 90, 20), selbg=(200, 96, 24), seltext=(255, 255, 255), link=(150, 70, 10), visited=(120, 60, 110), pos=(40, 120, 40),
    neu=(180, 120, 0), neg=(190, 40, 30), hover=(200, 96, 24), comp_bg=(46, 28, 16), comp_text=(250, 236, 204), icons='breeze',
    solid='#f6b04a', line=WOODD)
HOLD = dict(key='hold', label='Hold (dark)', id='GangplankHold', name='Gangplank Hold', plasma='GangplankHold',
    win=(42, 26, 16), view=(30, 18, 10), surf=(60, 38, 22), header=(52, 32, 18), text=(250, 232, 196), muted=(184, 152, 112),
    accent=COIN, selbg=(226, 160, 30), seltext=(36, 20, 8), link=(255, 180, 90), visited=(220, 160, 200), pos=(140, 210, 100),
    neu=COIN, neg=(240, 90, 60), hover=(226, 160, 30), comp_bg=(250, 236, 204), comp_text=(52, 30, 14), icons='breeze-dark',
    solid='#2a1a10', line=ROPE)
VARIANTS = (SUNSET, HOLD)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is HOLD:
        ansi = [((70, 48, 30), (140, 112, 80)), ((240, 96, 66), (255, 150, 120)), ((150, 210, 100), (190, 230, 150)), ((255, 204, 40), (255, 226, 130)),
                ((110, 160, 210), (160, 196, 230)), ((210, 130, 170), (230, 170, 200)), ((100, 200, 180), (160, 226, 210)), ((236, 220, 190), (255, 250, 236))]
    else:
        ansi = [((52, 30, 14), (124, 92, 60)), ((180, 40, 30), (210, 70, 50)), ((40, 110, 40), (60, 140, 60)), ((160, 100, 0), (190, 130, 10)),
                ((30, 80, 150), (60, 110, 180)), ((130, 50, 110), (160, 80, 140)), ((20, 110, 100), (40, 140, 126)), ((200, 180, 150), (255, 250, 236))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ rope, planks, coins
RP = 8
def rope_edge(n, x, y, w_, h_, inset=4, th=6, a=1.0):
    """a twisted rope run along the outer edge: a tan band with slanted dark twists every 8 px"""
    out = []
    def run_h(x0, x1, yy):
        out.append(rect(x0, yy, x1 - x0, th, hexp(ROPE, a)))
        k = x0
        while k < x1:
            out.append(path(f'M{k},{yy + th} L{k + 3},{yy} L{k + 5},{yy} L{k + 2},{yy + th} Z', hexp(ROPED, a)))
            k += RP
    def run_v(xx, y0, y1):
        out.append(rect(xx, y0, th, y1 - y0, hexp(ROPE, a)))
        k = y0
        while k < y1:
            out.append(path(f'M{xx},{k + 3} L{xx + th},{k} L{xx + th},{k + 2} L{xx},{k + 5} Z', hexp(ROPED, a)))
            k += RP
    if n == 'top': run_h(x, x + w_, y + inset)
    elif n == 'bottom': run_h(x, x + w_, y + h_ - inset - th)
    elif n == 'left': run_v(x + inset, y, y + h_)
    elif n == 'right': run_v(x + w_ - inset - th, y, y + h_)
    return out
def rope_corner(n, x, y, w_, h_, inset=4, th=6, a=1.0):
    """at each corner the rope wraps round a little brass ring"""
    cx = x + inset + th / 2 if 'left' in n else x + w_ - inset - th / 2
    cy = y + inset + th / 2 if n.startswith('top') else y + h_ - inset - th / 2
    if n not in ('topleft', 'topright', 'bottomleft', 'bottomright'): return []
    out = []
    # join the runs into the corner
    if 'left' in n: out.append(rect(cx, cy - th / 2, w_ - (cx - x), th, hexp(ROPE, a)))
    else: out.append(rect(x, cy - th / 2, cx - x, th, hexp(ROPE, a)))
    if n.startswith('top'): out.append(rect(cx - th / 2, cy, th, h_ - (cy - y), hexp(ROPE, a)))
    else: out.append(rect(cx - th / 2, y, th, cy - y, hexp(ROPE, a)))
    out += [f'<circle cx="{cx}" cy="{cy}" r="{th * 0.95:.2f}" style="fill:{hx(COIND)};fill-opacity:{a}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{th * 0.95:.2f}" style="fill:none;stroke:{hx(COIN)};stroke-opacity:{a};stroke-width:1.6"/>']
    return out
def rope(n, x, y, w_, h_): return rope_edge(n, x, y, w_, h_) + rope_corner(n, x, y, w_, h_)
PH = 24   # plank height; the centre tile repeats every 48 px across, 24 down
def planks(dark):
    seam, grain, nail = (hexp((0, 0, 0), 0.28 if dark else 0.2), hexp(WOODD if not dark else (0, 0, 0), 0.2), f'fill:{hx((60, 40, 24) if not dark else (140, 110, 70))};fill-opacity:0.55')
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [rect(x, y + PH - 1.5, w_, 1.5, seam), rect(x + 30, y, 1.5, PH, seam),
                path(f'M{x},{y + 7} Q{x + 12},{y + 5} {x + 24},{y + 8} T{x + 48},{y + 7} L{x + 48},{y + 8} Q{x + 36},{y + 9} {x + 24},{y + 9} T{x},{y + 8} Z', grain),
                path(f'M{x},{y + 15} Q{x + 16},{y + 17} {x + 30},{y + 14} L{x + 30},{y + 15} Q{x + 16},{y + 18} {x},{y + 16} Z', grain),
                f'<circle cx="{x + 27}" cy="{y + 4}" r="1.3" style="{nail}"/>', f'<circle cx="{x + 27}" cy="{y + PH - 5}" r="1.3" style="{nail}"/>']
    return ex
def coin(cx, cy, r, a=1.0):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(COIND)};fill-opacity:{a}"/>',
            f'<circle cx="{cx - 0.6}" cy="{cy - 0.6}" r="{r * 0.86:.2f}" style="fill:{hx(COIN)};fill-opacity:{a}"/>',
            f'<circle cx="{cx - 0.6}" cy="{cy - 0.6}" r="{r * 0.55:.2f}" style="fill:none;stroke:{hx(COIND)};stroke-opacity:{a};stroke-width:{max(0.8, r * 0.14):.2f}"/>']

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is HOLD
    L = hexp(WOODD if not dark else (20, 10, 4), 1)
    box = lambda r, b, m: dict(borders=(b,) * 4, C=RP * 2, tile_center=True, r=r, fill=cls('Background', 0.98), line=L, lw=1.5, margins=m,
                               extra=chain(planks(dark), rope), shadow=(18, r, 0.5 if dark else 0.28, 5, (40, 20, 6)))
    return dict(
        dialog=box(6, 18, (22, 20, 22, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(6, 6, 0, 0), fill=cls('Background', 0.97), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 3, hexp(WOOD2))] if n.startswith('bottom') else [], margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 6, 6), fill=cls('Background', 0.97), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(WOOD2))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=box(6, 16, (18, 6, 18, 6)),
        tooltip=dict(borders=(10, 10, 10, 10), r=5, fill=cls('Background', 0.98), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(6, 20, (26, 24, 26, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=3, fill=cls('Highlight', 0.16)), focus=dict(r=3, line=cls('Highlight'), lw=1.2),
                      selected=dict(r=3, fill=cls('Highlight', 0.38)), **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.48))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app gets a gold coin-coloured plate and a brass rail
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(COIN, 0.3 if dark else 0.45), line=hexp(COIND), lw=1.5,
                          extra=pill_extra(side, hexp(COIND), 3, 3)),
            'hover': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(COIN, 0.16 if dark else 0.25)),
            'attention': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(SUN, 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(ROPE if dark else WOODD, 0.6), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Deck planks with nail heads, rope round every edge.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a plank title bar with a coin stack; coin buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is HOLD
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=3, TLW=24 + 46, TRW=24 + 12, BH=32 + 3 + 12, rtop=6,
             shadow=(24, 0.55 if dark else 0.3, 0.1, 6, (40, 20, 6)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 4, bw, 4, hexp(ROPE, a))]
            k = 0
            while k < bw:
                out.append(path(f'M{bx0 + k},{by0 + TT} L{bx0 + k + 3},{by0 + TT - 4} L{bx0 + k + 5},{by0 + TT - 4} L{bx0 + k + 2},{by0 + TT} Z', hexp(ROPED, a)))
                k += RP
            if active:   # wood seams in the title strip
                for sx in range(30, int(bw), 72):
                    out.append(rect(bx0 + sx, by0 + 3, 1.2, TT - 8, hexp((0, 0, 0), 0.18)))
        if nn == 'topleft':
            for i in range(4): out += coin(bx0 + 30, by0 + TT - 9 - i * 4, 7, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(WOODD if not dark else (16, 8, 2), 1 if act else 0.45), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT, P=P, dark=dark: ([], hexp((WOOD if not dark else WOODD) if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        r = 8.5 if (hov or prs) else 7.5
        out = coin(cx, cy, r, op)
        if kind == 'close': out.append(f'<circle cx="{cx - 0.6}" cy="{cy - 0.6}" r="{r * 0.4:.2f}" style="fill:{hx((190, 40, 30))};fill-opacity:{op}"/>')
        G = {'close': f'M{cx-2.4},{cy-2.4} L{cx+2.4},{cy+2.4} M{cx+2.4},{cy-2.4} L{cx-2.4},{cy+2.4}', 'maximize': f'M{cx},{cy-3} L{cx},{cy+3} M{cx-3},{cy} L{cx+3},{cy}',
             'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}'}.get(kind)
        if (hov or prs) and G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx((60, 30, 6) if kind != "close" else (255, 240, 200))};stroke-width:1.8;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    rc = rc_general((255, 240, 210) if P is SUNSET else P['text'], (200, 170, 130) if P is SUNSET else P['muted'], 'Left')
    aurorae_rc(AU, P['id'], rc, rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 4, (50, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A plank title bar over a rope rail and a coin stack; doubloon buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.gangplank.{P['key']}.desktop", P['name'], 'Deck planks, rope rigging, gold doubloons and a sunset.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(WOODD if P is SUNSET else COIN), hx(SUN if P is HOLD else (150, 70, 10)), 'GANGPLANK', 'hoisting the sails', 'Rye', 'bar', letter=4, size=60))

install_widget(HERE, PKG, 'org.kde.gangplank.treasure')
write_env(ROOT, 'Gangplank', 'gangplank', VARIANTS, 'sunset', 'light=sunset dark=hold day=sunset night=hold',
          lambda P: P['plasma'], widgets='org.kde.gangplank.treasure@120,100,480,440',
          extra={'WM_FONT': 'Rye,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
