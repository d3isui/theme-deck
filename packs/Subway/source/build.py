"""Subway — the city underground: white subway tile with mosaic trim, black station signs with a white pinstripe,
coloured route bullets for window buttons, and an arrivals board for your system. Light 'Tile' and dark 'Tunnel'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
R_RED, R_GREEN, R_YELLOW, R_BLUE, R_ORANGE, R_PURPLE, R_GREY = (238, 53, 46), (0, 147, 60), (252, 204, 10), (0, 57, 166), (255, 99, 25), (185, 51, 173), (128, 129, 131)
TILE = dict(key='tile', label='Tile (light)', id='SubwayTile', name='Subway Tile', plasma='SubwayTile',
    win=(246, 246, 242), view=(255, 255, 253), surf=(234, 234, 228), header=(240, 240, 235), text=(20, 20, 20), muted=(108, 108, 102),
    accent=R_BLUE, selbg=R_BLUE, seltext=(255, 255, 255), link=R_BLUE, visited=(128, 40, 140), pos=R_GREEN,
    neu=(214, 150, 0), neg=R_RED, hover=R_BLUE, comp_bg=(18, 18, 18), comp_text=(240, 240, 236), icons='breeze',
    solid='#ebe9e1', trim=((0, 87, 120), (88, 160, 180)))
TUNNEL = dict(key='tunnel', label='Tunnel (dark)', id='SubwayTunnel', name='Subway Tunnel', plasma='SubwayTunnel',
    win=(20, 20, 20), view=(12, 12, 12), surf=(34, 34, 34), header=(16, 16, 16), text=(242, 242, 238), muted=(150, 150, 146),
    accent=R_YELLOW, selbg=R_YELLOW, seltext=(16, 16, 16), link=(110, 160, 255), visited=(200, 140, 220), pos=(60, 200, 110),
    neu=R_YELLOW, neg=(255, 99, 80), hover=R_YELLOW, comp_bg=(246, 246, 242), comp_text=(20, 20, 20), icons='breeze-dark',
    solid='#141414', trim=((150, 120, 40), (90, 70, 24)))
VARIANTS = (TILE, TUNNEL)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is TUNNEL:
        ansi = [((40, 40, 40), (128, 129, 131)), ((238, 53, 46), (255, 110, 100)), ((0, 170, 70), (80, 210, 120)), ((252, 204, 10), (255, 225, 100)),
                ((60, 110, 230), (120, 160, 255)), ((185, 51, 173), (220, 110, 210)), ((0, 170, 190), (90, 210, 225)), ((210, 210, 206), (255, 255, 255))]
    else:
        ansi = [((20, 20, 20), (108, 108, 102)), ((210, 40, 36), (238, 53, 46)), ((0, 130, 54), (0, 160, 70)), ((170, 120, 0), (205, 150, 0)),
                ((0, 57, 166), (40, 96, 200)), ((160, 40, 150), (185, 51, 173)), ((0, 120, 140), (30, 150, 170)), ((196, 196, 190), (255, 255, 253))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: tile walls with mosaic trim / station signs
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
INNER = {'t': 'b', 'b': 't', 'l': 'r', 'r': 'l'}
def mosaic(P, x, y, w_, horiz=True, h_=None):
    """two rows of 4px tesserae in alternating trim colours (period 8, so tiled edges line up)"""
    a, b = P['trim']; out = []
    if horiz:
        for k in range(0, int(w_), 4):
            i = k // 4
            out += [rect(x + k, y, 4, 4, hexp(a if i % 2 == 0 else b)), rect(x + k, y + 4, 4, 4, hexp(b if i % 2 == 0 else a))]
    else:
        for k in range(0, int(h_), 4):
            i = k // 4
            out += [rect(x, y + k, 4, 4, hexp(a if i % 2 == 0 else b)), rect(x + 4, y + k, 4, 4, hexp(b if i % 2 == 0 else a))]
    return out
def bar_for(P, face):
    """face: the side of the bar facing the screen ('t','b','l','r'); Tile puts mosaic trim there, Tunnel a pinstripe on the outer side"""
    tile = P is TILE
    def ex(n, x, y, w_, h_):
        out = []
        if tile:
            if face == 'b' and n == 'bottom': out += mosaic(P, x, y + h_ - 9, w_)
            if face == 't' and n == 'top': out += mosaic(P, x, y + 1, w_)
            if face == 'r' and n == 'right': out += mosaic(P, x + w_ - 9, y, 0, False, h_)
            if face == 'l' and n == 'left': out += mosaic(P, x + 1, y, 0, False, h_)
        else:   # the sign's white pinstripe, on the side facing the room (the screen edge side is hidden on a full bar)
            W_ = hexp((255, 255, 255))
            if face == 'b' and n == 'bottom': out.append(rect(x, y + h_ - 6, w_, 2, W_))
            if face == 't' and n == 'top': out.append(rect(x, y + 4, w_, 2, W_))
            if face == 'r' and n == 'right': out.append(rect(x + w_ - 6, y, 2, h_, W_))
            if face == 'l' and n == 'left': out.append(rect(x + 4, y, 2, h_, W_))
        return out
    B = {'t': (8, 10, 8, 6), 'b': (8, 6, 8, 10), 'l': (10, 8, 6, 8), 'r': (6, 8, 10, 8)}[face]
    M = {'t': (10, 9, 10, 4), 'b': (10, 4, 10, 9), 'l': (9, 10, 4, 10), 'r': (4, 10, 9, 10)}[face]
    return dict(borders=B, r=0, fill=cls('Background', 0.99), line=INK(0.15), lw=1, extra=ex, margins=M, shadow=(10, 0, 0.25, 2, (0, 0, 0)))
def look_for(P):
    tile = P is TILE
    def topband(n, x, y, w_, h_):
        if tile: return mosaic(P, x, y + 2, w_) if n == 'top' else []
        return [rect(x, y + 4, w_, 2, hexp((255, 255, 255)))] if n == 'top' else []
    card = lambda m: dict(borders=(12, 12, 12, 8), r=0, fill=cls('Background', 0.99), line=INK(0.15), lw=1, margins=m, extra=topband,
                          shadow=(14, 0, 0.3, 4, (0, 0, 0)))
    return dict(
        dialog=card((16, 18, 16, 16)),
        header=dict(header=dict(borders=(12, 12, 12, 2), r=0, fill=cls('Background', 0.99), line=INK(0.15), lw=1, line_sides='ltr', margins=(16, 18, 16, 12), extra=topband),
                    footer=dict(borders=(8, 2, 8, 8), r=0, fill=cls('Background', 0.99), line=INK(0.15), lw=1, line_sides='lbr', margins=(16, 12, 16, 16))),
        panel=bar_for(P, 'b'), panel_by_loc={'north': bar_for(P, 'b'), 'south': bar_for(P, 't'), 'west': bar_for(P, 'r'), 'east': bar_for(P, 'l'), '': bar_for(P, 't')},
        tooltip=dict(borders=(4, 4, 4, 4), r=0, fill=cls('Background', 0.99), line=INK(0.2), lw=1, margins=(10, 6, 10, 6)),
        widget=card((20, 22, 20, 18)),
        viewitem=dict(borders=(3, 3, 3, 3), margins=(8, 4, 8, 4),
                      hover=dict(r=0, fill=INK(0.07)), focus=dict(r=0, line=cls('Highlight'), lw=1),
                      selected=dict(r=0, fill=cls('Highlight', 0.9)), **{'selected+hover': dict(r=0, fill=cls('Highlight'))}),
        task_pad=(4, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 8)),
            'focus': dict(borders=task_borders(side, 10, 8), fill=INK(0.05), extra=pill_extra(INNER[side], cls('Highlight'), 4, 2)),
            'hover': dict(borders=task_borders(side, 10, 8), fill=INK(0.07)),
            'attention': dict(borders=task_borders(side, 10, 8), fill=cls('NegativeText', 0.3), extra=pill_extra(INNER[side], cls('NegativeText'), 4, 2)),
            'minimized': dict(borders=task_borders(side, 10, 8), extra=pill_extra(INNER[side], INK(0.3), 2, 2)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Subway tile with mosaic trim, or black station signs with a white pinstripe.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a tiled wall or a station sign; route-bullet buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    tile = P is TILE
    TT = 38
    g = dict(PL=18, PR=18, PT=12, PB=26, TT=TT, BORD=1, TLW=18 + 12, TRW=18 + 12, BH=26 + 1 + 6, rtop=0, C=48,
             shadow=(18, 0.6 if not tile else 0.26, 0.3 if not tile else 0.12, 5, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, tile=tile):
        nn = n[4:] if n.startswith('max-') else n
        out = []
        if nn not in ('topleft', 'top', 'topright'): return out
        a = 1 if active else 0.5
        if tile:   # 3x6 tiles in a running bond, three courses tall, then the mosaic trim
            for row in range(3):
                yy = by0 + row * 10
                out.append(rect(bx0, yy + 9.5, bw, 0.8, hexp(P['text'], 0.10 * a)))
                off = 0 if row % 2 == 0 else 12
                for k in range(-24, int(bw) + 24, 24):
                    xx = bx0 + k + off
                    if bx0 <= xx <= bx0 + bw: out.append(rect(xx, yy, 0.8, 10, hexp(P['text'], 0.10 * a)))
            if active:
                ta, tb = P['trim']
                for k in range(0, int(bw), 4):
                    i = (k // 4)
                    out += [rect(bx0 + k, by0 + 30, 4, 4, hexp(ta if i % 2 == 0 else tb, a)), rect(bx0 + k, by0 + 34, 4, 4, hexp(tb if i % 2 == 0 else ta, a))]
        else:
            x0 = bx0 + (1 if nn == 'topleft' and not n.startswith('max-') else 0)
            x1 = bx0 + bw - (1 if nn == 'topright' and not n.startswith('max-') else 0)
            out.append(rect(x0, by0 + 5, x1 - x0, 2, hexp((255, 255, 255), 0.95 * a)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['text'], 0.25 if act else 0.12), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, tile=tile):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = {'close': R_RED, 'maximize': R_GREEN, 'restore': R_GREEN, 'minimize': R_YELLOW}.get(kind, R_GREY)
        if prs: col = mix(col, (0, 0, 0), 0.2)
        ink = '#141414' if kind == 'minimize' else '#ffffff'
        G = {'close': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy+3.5} M{cx+3.5},{cy-3.5} L{cx-3.5},{cy+3.5}', 'minimize': f'M{cx-4},{cy} L{cx+4},{cy}',
             'maximize': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+3.5} L{cx-3.5},{cy+3.5} Z', 'restore': f'M{cx-4},{cy+2} L{cx},{cy-2} L{cx+4},{cy+2}',
             'keepabove': f'M{cx-3.5},{cy+2} L{cx},{cy-2} L{cx+3.5},{cy+2}', 'keepbelow': f'M{cx-3.5},{cy-2} L{cx},{cy+2} L{cx+3.5},{cy-2}',
             'alldesktops': f'M{cx-1.5},{cy} L{cx+1.5},{cy}', 'shade': f'M{cx-3.5},{cy-2} L{cx+3.5},{cy-2}',
             'help': f'M{cx},{cy+3.5} L{cx},{cy+4} M{cx},{cy+1.5} L{cx},{cy} L{cx+2.5},{cy-2} L{cx},{cy-4} L{cx-2.5},{cy-2.5}'}[kind]
        out = []
        if hov or prs: out.append(f'<circle cx="{cx}" cy="{cy}" r="{bw/2-0.8}" style="fill:none;stroke:{hx(P["text"])};stroke-width:1.4"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{bw/2-3.2}" style="fill:{hx(col)};fill-opacity:{op}"/>')
        out.append(f'<path d="{G}" style="fill:none;stroke:{ink};stroke-opacity:{op};stroke-width:1.9;stroke-linecap:square"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'),
               rc_layout(g, (5, 9), (12, 12), 24, 24, 24, 5, (12, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'Subway tile or a station sign; route-bullet buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.subway.{P['key']}.desktop", P['name'], 'Subway tile, station signs and route bullets.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml('#141414', '#f2f2ee', hx(R_YELLOW), 'subway', 'stand clear of the closing doors', 'Public Sans', 'dots', letter=1, weight='Font.Bold', size=54))

install_widget(HERE, PKG, 'org.kde.subway.arrivals')
write_env(ROOT, 'Subway', 'subway', VARIANTS, 'tile', 'light=tile dark=tunnel day=tile night=tunnel sign=tunnel', lambda P: P['plasma'],
          widgets='org.kde.subway.arrivals@110,100,480,400',
          extra={'WM_FONT': 'Public Sans,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
