"""Wyvern — a painted cover of an alien cavern: violet rock, a huge acid-green moon, a winged beast and blazing
fire-coloured lettering. Dark 'Lair' (the cavern at night) and light 'Moonrise' (the moon filling the sky)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ACID, EMBER, FLAME, VIOLET, INKC = (186, 236, 60), (240, 110, 30), (255, 214, 60), (96, 52, 140), (16, 8, 26)
LAIR = dict(key='lair', label='Lair (dark)', id='WyvernLair', name='Wyvern Lair', plasma='WyvernLair',
    win=(24, 15, 36), view=(15, 9, 24), surf=(40, 26, 58), header=(30, 19, 46), text=(238, 230, 252), muted=(162, 142, 192),
    accent=ACID, selbg=EMBER, seltext=(255, 255, 255), link=ACID, visited=(230, 150, 240), pos=(150, 230, 90),
    neu=FLAME, neg=(244, 64, 60), hover=EMBER, comp_bg=(236, 242, 214), comp_text=(30, 16, 44), icons='breeze-dark',
    solid='#1a1028', line=VIOLET)
MOON = dict(key='moonrise', label='Moonrise (light)', id='WyvernMoonrise', name='Wyvern Moonrise', plasma='WyvernMoonrise',
    win=(238, 244, 216), view=(249, 252, 238), surf=(222, 234, 192), header=(226, 238, 180), text=(32, 16, 46), muted=(100, 86, 122),
    accent=(110, 60, 160), selbg=(204, 82, 20), seltext=(255, 255, 255), link=(72, 110, 18), visited=(140, 50, 150), pos=(60, 120, 30),
    neu=(190, 130, 0), neg=(200, 40, 40), hover=(204, 82, 20), comp_bg=(24, 15, 36), comp_text=(238, 230, 252), icons='breeze',
    solid='#d6e86e', line=(110, 60, 160))
VARIANTS = (LAIR, MOON)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is LAIR:
        ansi = [((48, 34, 68), (120, 104, 150)), ((244, 70, 60), (255, 130, 110)), ((170, 232, 70), (206, 246, 140)), ((255, 200, 60), (255, 226, 140)),
                ((120, 130, 250), (170, 176, 255)), ((206, 110, 240), (230, 166, 250)), ((80, 220, 200), (150, 240, 226)), ((226, 218, 240), (255, 255, 255))]
    else:
        ansi = [((32, 16, 46), (100, 86, 122)), ((190, 40, 30), (220, 70, 56)), ((60, 120, 20), (86, 150, 36)), ((170, 110, 0), (200, 140, 20)),
                ((60, 70, 180), (90, 100, 210)), ((130, 50, 170), (160, 80, 200)), ((20, 120, 110), (40, 150, 136)), ((200, 200, 180), (255, 255, 250))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
WP = 16
def wing_scallops(paint, depth=5, pieces=('bottom',)):
    """the trailing edge of a bat wing: a membrane band with a scalloped lower edge (one scallop per 16 px)"""
    def ex(n, x, y, w_, h_):
        if n not in pieces: return []
        base = y + h_ - 3
        return [path(f'M{x},{base - depth - 3} L{x + WP},{base - depth - 3} L{x + WP},{base} Q{x + WP / 2},{base - depth} {x},{base} Z', paint)]
    return ex
def moon(cx, cy, r, a=1.0, dark=True):
    """an acid moon with a soft halo and a few dark craters"""
    out = [f'<circle cx="{cx}" cy="{cy}" r="{r * 1.45:.2f}" style="fill:{hx(ACID)};fill-opacity:{0.14 * a}"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{r * 1.2:.2f}" style="fill:{hx(ACID)};fill-opacity:{0.22 * a}"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx((214, 246, 120))};fill-opacity:{a}"/>']
    for dx, dy, rr in ((-0.3, -0.2, 0.22), (0.25, 0.3, 0.16), (0.35, -0.35, 0.1)):
        out.append(f'<circle cx="{cx + dx * r:.2f}" cy="{cy + dy * r:.2f}" r="{rr * r:.2f}" style="fill:{hx((150, 196, 60))};fill-opacity:{a}"/>')
    return out
def orb(cx, cy, r, core, mid, rim, a=1.0):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(rim)};fill-opacity:{a}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.72:.2f}" style="fill:{hx(mid)};fill-opacity:{a}"/>',
            f'<circle cx="{cx - r * 0.15:.2f}" cy="{cy - r * 0.15:.2f}" r="{r * 0.38:.2f}" style="fill:{hx(core)};fill-opacity:{a}"/>']

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is LAIR
    L = hexp(P['line'], 0.9)
    MEM = hexp(VIOLET if dark else (150, 110, 190), 0.55 if dark else 0.35)
    glowline = lambda r: (lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 3, hexp(ACID if dark else (120, 160, 30), 0.55)))
    box = lambda r, b, m: dict(borders=(b,) * 4, C=WP, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m,
                               extra=chain(glowline(r), wing_scallops(MEM)), shadow=(18, r, 0.5 if dark else 0.22, 4, (40, 10, 60)))
    return dict(
        dialog=box(10, 18, (20, 18, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(10, 10, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, hexp(EMBER))] if n.startswith('bottom') else [], margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 10, 10), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, hexp(EMBER))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(box(10, 14, (14, 5, 14, 8)), extra=chain(glowline(10), wing_scallops(MEM, 4))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(12, 20, (24, 22, 24, 24)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=5, fill=cls('Highlight', 0.16)), focus=dict(r=5, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=5, fill=cls('Highlight', 0.4)), **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.5))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # a plasma charge glowing under the active app
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=7, fill=hexp(EMBER, 0.18), extra=pill_extra(side, hexp(FLAME), 3, 3, glow=[(0.35, 0, 7), (0.2, 0, 11)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=7, fill=hexp(ACID, 0.14)),
            'attention': dict(borders=task_borders(side, 10, 9), r=7, fill=hexp(EMBER, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(ACID if dark else P['line'], 0.5), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Violet rock, an acid glow and a scalloped wing edge.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: the moon by the title, an ember rule; plasma-orb buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is LAIR
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 14, BH=32 + 2 + 12, rtop=10,
             shadow=(26, 0.55 if dark else 0.24, 0.0 if dark else 0.08, 0 if dark else 6, (100, 140, 30) if dark else (40, 10, 60)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (8 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (8 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 4, x1 - x0, 2, hexp(EMBER, a)), rect(x0, by0 + TT - 2, x1 - x0, 1.2, hexp(FLAME, 0.7 * a))]
        if nn == 'topleft':
            out += moon(bx0 + 22, by0 + TT / 2 - 2, 9, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=10, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        if kind == 'close': c = ((255, 250, 210), FLAME, (226, 60, 30))
        else: c = ((240, 255, 200), (200, 240, 90), (110, 160, 30))
        r = 8 if (hov or prs) else 6.5
        out = []
        if hov or prs: out.append(f'<circle cx="{cx}" cy="{cy}" r="{r + 3}" style="fill:{hx(c[1])};fill-opacity:0.3"/>')
        out += orb(cx, cy, r, *c, a=op)
        G = {'close': f'M{cx-2.6},{cy-2.6} L{cx+2.6},{cy+2.6} M{cx+2.6},{cy-2.6} L{cx-2.6},{cy+2.6}', 'maximize': f'M{cx},{cy-3} L{cx},{cy+3} M{cx-3},{cy} L{cx+3},{cy}',
             'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}'}.get(kind)
        if (hov or prs) and G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(INKC)};stroke-width:1.8;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'An acid moon by the title and an ember rule; plasma-orb buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.wyvern.{P['key']}.desktop", P['name'], 'Violet cavern, acid moon and fire lettering.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(FLAME if P is LAIR else P['text']), hx(EMBER), 'WYVERN', 'into the lair', 'Passion One', 'bar', letter=6, size=72))

install_widget(HERE, PKG, 'org.kde.wyvern.moonwatch')
write_env(ROOT, 'Wyvern', 'wyvern', VARIANTS, 'lair', 'dark=lair light=moonrise night=lair day=moonrise',
          lambda P: P['plasma'], widgets='org.kde.wyvern.moonwatch@120,100,440,460',
          extra={'WM_FONT': 'Passion One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
