"""Uplink — a 2000s CG cartoon about kids who log into a virtual world: electric-blue data towers, white circuit
schematics glowing on everything, a bright ring of light, translucent holograms and scan lines.
Dark 'Virtual' and light 'Whiteout'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ELEC, NAVY, CYW, GLOW, PINKH, INKC = (24, 84, 226), (6, 16, 56), (130, 200, 255), (236, 246, 255), (250, 150, 190), (8, 14, 40)
VIRT = dict(key='virtual', label='Virtual (dark)', id='UplinkVirtual', name='Uplink Virtual', plasma='UplinkVirtual',
    win=(8, 22, 70), view=(4, 14, 50), surf=(16, 38, 100), header=(12, 30, 86), text=GLOW, muted=(150, 180, 230),
    accent=CYW, selbg=(40, 110, 240), seltext=(255, 255, 255), link=CYW, visited=(210, 180, 250), pos=(110, 230, 200),
    neu=(250, 220, 110), neg=(255, 100, 120), hover=(40, 110, 240), comp_bg=GLOW, comp_text=INKC, icons='breeze-dark',
    solid='#1446b4', line=(90, 150, 240))
WHITE = dict(key='whiteout', label='Whiteout (light)', id='UplinkWhiteout', name='Uplink Whiteout', plasma='UplinkWhiteout',
    win=(236, 244, 255), view=(248, 252, 255), surf=(214, 228, 250), header=(224, 236, 252), text=INKC, muted=(70, 96, 150),
    accent=ELEC, selbg=ELEC, seltext=(255, 255, 255), link=(20, 70, 200), visited=(100, 60, 160), pos=(10, 130, 110),
    neu=(170, 120, 0), neg=(200, 30, 60), hover=ELEC, comp_bg=(8, 22, 70), comp_text=GLOW, icons='breeze',
    solid='#bcd6fa', line=(70, 120, 210))
VARIANTS = (VIRT, WHITE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is VIRT:
        ansi = [((30, 50, 110), (100, 126, 180)), ((255, 110, 130), (255, 160, 176)), ((110, 230, 200), (170, 244, 226)), ((250, 220, 110), (252, 238, 170)),
                ((110, 170, 255), (170, 210, 255)), ((210, 150, 250), (230, 196, 255)), ((90, 220, 250), (170, 240, 255)), ((214, 226, 246), (255, 255, 255))]
    else:
        ansi = [((8, 14, 40), (70, 96, 150)), ((200, 30, 60), (226, 66, 90)), ((10, 130, 110), (30, 156, 136)), ((170, 120, 0), (200, 150, 10)),
                ((24, 84, 226), (60, 116, 240)), ((120, 60, 170), (150, 90, 200)), ((0, 120, 170), (20, 146, 196)), ((180, 194, 216), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

CP = 48
def schematic(dark):
    """white circuit-diagram lines across the middle: traces, a chip and nodes, one cell per 48 px"""
    col, a = (GLOW, 0.13) if dark else (ELEC, 0.12)
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        st = f'fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.1'
        return [f'<path d="M{x},{y + 12} L{x + 14},{y + 12} L{x + 14},{y + 30} L{x + 22},{y + 30} M{x + 34},{y + 30} L{x + 48},{y + 30} M{x + 28},{y} L{x + 28},{y + 24} M{x + 28},{y + 36} L{x + 28},{y + 48}" style="{st}"/>',
                f'<rect x="{x + 22}" y="{y + 24}" width="12" height="12" style="{st}"/>',
                f'<circle cx="{x + 14}" cy="{y + 12}" r="2" style="fill:{hx(col)};fill-opacity:{a * 1.5}"/>', f'<circle cx="{x + 40}" cy="{y + 30}" r="1.6" style="fill:{hx(col)};fill-opacity:{a * 1.5}"/>']
    return ex
def ring(cx, cy, r, a=1.0, col=GLOW):
    """a glowing ring of light"""
    return [f'<circle cx="{cx}" cy="{cy}" r="{r * 1.5:.2f}" style="fill:{hx(CYW)};fill-opacity:{0.18 * a}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:none;stroke:{hx(CYW)};stroke-opacity:{0.5 * a};stroke-width:{r * 0.5:.2f}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{r * 0.22:.2f}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is VIRT
    L = hexp(P['line'], 0.95)
    glow = lambda r: (lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 3, hexp(CYW if dark else ELEC, 0.45 if dark else 0.3)))
    def ex(n, x, y, w_, h_):
        if n == 'topright': return ring(x + w_ - 12, y + 12, 4)
        return []
    box = lambda r, b, m: dict(borders=(b,) * 4, C=CP, tile_center=True, r=r, fill=cls('Background', 0.94), line=L, lw=1.5, margins=m,
                               extra=chain(schematic(dark), glow(r), ex), shadow=(20, r, 0.55 if dark else 0.22, 4, (0, 30, 120)))
    return dict(
        dialog=box(4, 20, (22, 22, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(4, 4, 0, 0), fill=cls('Background', 0.95), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(CYW if dark else ELEC))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 4, 4), fill=cls('Background', 0.95), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, hexp(CYW if dark else ELEC))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), C=CP, tile_center=True, r=3, fill=cls('Background', 0.92), line=L, lw=1.2, margins=(14, 4, 14, 4),
                   extra=glow(3), shadow=(14, 3, 0.5 if dark else 0.2, 2, (0, 30, 120))),
        tooltip=dict(borders=(10, 10, 10, 10), r=3, fill=cls('Background', 0.96), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(5, 22, (26, 26, 26, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.18)), focus=dict(r=2, line=hexp(CYW), lw=1.2),
                      selected=dict(r=2, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is lit like a data tower
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(CYW, 0.22 if dark else 0.3), line=hexp(GLOW if dark else ELEC, 0.7), lw=1, extra=pill_extra(side, hexp(GLOW if dark else ELEC), 2.5, 0, glow=[(0.4, 0, 6)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(CYW, 0.12 if dark else 0.18)),
            'attention': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(PINKH, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(CYW, 0.6), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Glowing circuit schematics, a cyan inner glow and a ring of light.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is VIRT
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 40, TRW=24 + 12, BH=32 + 1 + 12, rtop=4,
             shadow=(26, 0.6 if dark else 0.24, 0.16 if dark else 0.08, 4, CYW if dark else (0, 30, 120)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 2, bw, 2, hexp(CYW if dark else ELEC, a))]
            for k in range(0, int(bw), 6): out.append(rect(bx0 + k, by0 + TT - 6, 3, 1, hexp(GLOW if dark else ELEC, 0.35 * a)))
        if nn == 'topleft':
            out += ring(bx0 + 22, by0 + TT / 2 - 1, 7, a, GLOW if dark else (255, 255, 255))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.95 if act else 0.35), rtop=4, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # data blocks: rounded cyan cells that light up white (pink for close)
        col = PINKH if kind == 'close' else (CYW if dark else ELEC)
        lit = hov or prs
        out = [f'<rect x="{cx - 7}" y="{cy - 7}" width="14" height="14" rx="3" style="fill:{hx(GLOW) if lit else "none"};fill-opacity:{0.9 if lit else 0};stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.8"/>',
               f'<rect x="{cx - 2.5}" y="{cy - 2.5}" width="5" height="5" rx="1" style="fill:{hx(col)};fill-opacity:{op}"/>']
        if lit: out.insert(0, f'<rect x="{cx - 10}" y="{cy - 10}" width="20" height="20" rx="5" style="fill:{hx(CYW)};fill-opacity:0.3"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A ring of light by the title over a scanline rule; glowing data-block buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.uplink.{P['key']}.desktop", P['name'], 'Electric-blue data towers, white circuit schematics and a ring of light.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(GLOW), hx(CYW), 'UPLINK', 'establishing uplink', 'Orbitron', 'bar', letter=10, weight='Font.Bold', size=56))

install_widget(HERE, PKG, 'org.kde.uplink.sync')
write_env(ROOT, 'Uplink', 'uplink', VARIANTS, 'virtual', 'dark=virtual light=whiteout',
          lambda P: P['plasma'], widgets='org.kde.uplink.sync@120,100,460,440',
          extra={'WM_FONT': 'Orbitron,10,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
