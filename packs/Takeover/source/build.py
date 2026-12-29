"""Takeover — a cartoon alien's secret base under a suburban house: black and violet gloom, hot magenta with a toxic
green outline glow, bolted lavender tech, antennas with glowing tips and tubes of fizzing purple goo.
Dark 'Hive' and light 'Disguise' (the pastel cover story upstairs)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
MAG, TOX, LAVM, GOO, INKC = (230, 30, 140), (60, 230, 70), (190, 170, 220), (150, 50, 220), (10, 6, 14)
HIVE = dict(key='hive', label='Hive (dark)', id='TakeoverHive', name='Takeover Hive', plasma='TakeoverHive',
    win=(18, 10, 24), view=(10, 6, 14), surf=(34, 20, 44), header=(26, 14, 34), text=(244, 236, 250), muted=(176, 156, 196),
    accent=MAG, selbg=MAG, seltext=(255, 255, 255), link=(120, 240, 120), visited=(220, 170, 250), pos=TOX,
    neu=(240, 210, 90), neg=(255, 70, 90), hover=MAG, comp_bg=(236, 230, 246), comp_text=INKC, icons='breeze-dark',
    solid='#120a18', line=LAVM)
DISGUISE = dict(key='disguise', label='Disguise (light)', id='TakeoverDisguise', name='Takeover Disguise', plasma='TakeoverDisguise',
    win=(238, 232, 246), view=(248, 245, 252), surf=(222, 212, 238), header=(230, 222, 244), text=INKC, muted=(100, 80, 120),
    accent=(200, 10, 120), selbg=(200, 10, 120), seltext=(255, 255, 255), link=(20, 130, 40), visited=(110, 50, 150), pos=(20, 130, 40),
    neu=(170, 110, 0), neg=(200, 20, 50), hover=(200, 10, 120), comp_bg=(18, 10, 24), comp_text=(244, 236, 250), icons='breeze',
    solid='#b8a6d8', line=(80, 50, 110))
VARIANTS = (HIVE, DISGUISE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is HIVE:
        ansi = [((50, 34, 62), (122, 104, 140)), ((255, 70, 120), (255, 140, 176)), ((60, 230, 70), (150, 246, 150)), ((240, 210, 90), (250, 232, 160)),
                ((120, 120, 250), (176, 176, 255)), ((230, 30, 140), (250, 120, 196)), ((60, 210, 210), (150, 236, 236)), ((226, 216, 236), (255, 255, 255))]
    else:
        ansi = [((10, 6, 14), (100, 80, 120)), ((200, 20, 50), (226, 56, 80)), ((20, 130, 40), (40, 156, 60)), ((160, 110, 0), (190, 140, 10)),
                ((50, 50, 190), (80, 80, 216)), ((190, 10, 120), (216, 50, 150)), ((0, 120, 130), (20, 146, 156)), ((196, 186, 210), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

CP = 32
def circuit(dark):
    """faint circuit traces repeating every 32 px across the middle"""
    col = MAG if dark else GOO
    a = 0.14 if dark else 0.12
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [f'<path d="M{x},{y + 8} L{x + 10},{y + 8} L{x + 16},{y + 14} L{x + 32},{y + 14} M{x + 20},{y + 32} L{x + 20},{y + 24} L{x + 26},{y + 18}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.2"/>',
                f'<circle cx="{x + 26}" cy="{y + 18}" r="1.8" style="fill:{hx(col)};fill-opacity:{a * 1.6}"/>']
    return ex
def bolts(n, x, y, w_, h_, col, a=1.0):
    pos = {'topleft': (9, 9), 'topright': (w_ - 9, 9), 'bottomleft': (9, h_ - 9), 'bottomright': (w_ - 9, h_ - 9)}.get(n)
    if not pos: return []
    cx, cy = x + pos[0], y + pos[1]
    return [f'<circle cx="{cx}" cy="{cy}" r="3" style="fill:{hx(col)};fill-opacity:{a}"/>', f'<path d="M{cx - 2},{cy} L{cx + 2},{cy}" style="stroke:{hx(INKC)};stroke-opacity:{a * 0.7};stroke-width:1"/>']
def antenna(x, y, h, a=1.0):
    return [rect(x - 1, y - h, 2, h, hexp(LAVM, a)), f'<circle cx="{x}" cy="{y - h}" r="4.5" style="fill:{hx(MAG)};fill-opacity:{0.3 * a}"/>',
            f'<circle cx="{x}" cy="{y - h}" r="3" style="fill:{hx(MAG)};fill-opacity:{a}"/>', f'<circle cx="{x - 1}" cy="{y - h - 1}" r="1" style="fill:#ffffff;fill-opacity:{0.8 * a}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is HIVE
    L = hexp(P['line'], 0.95)
    glow = lambda r: (lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 3, hexp(TOX, 0.6 if dark else 0.5)))
    BC = LAVM if dark else (120, 96, 150)
    box = lambda r, b, m: dict(borders=(b,) * 4, C=CP, tile_center=True, r=r, fill=cls('Background', 0.96), line=L, lw=2.5, margins=m,
                               extra=chain(circuit(dark), glow(r), lambda n, x, y, w_, h_: bolts(n, x, y, w_, h_, BC)),
                               shadow=(18, r, 0.55 if dark else 0.22, 4, (60, 0, 80)))
    return dict(
        dialog=box(8, 20, (22, 22, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(8, 8, 0, 0), fill=cls('Background', 0.96), line=L, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: bolts(n, x, y, w_, h_, BC) + ([rect(x, y + h_ - 3, w_, 3, hexp(MAG))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 8, 8), fill=cls('Background', 0.96), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(MAG))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(16, 12, 16, 12), C=CP, tile_center=True, r=8, fill=cls('Background', 0.95), line=L, lw=2, margins=(16, 5, 16, 5),
                   extra=chain(circuit(dark), glow(8)), shadow=(14, 8, 0.5 if dark else 0.2, 3, (60, 0, 80))),
        tooltip=dict(borders=(10, 10, 10, 10), r=5, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(10, 22, (26, 26, 26, 24)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=4, fill=cls('Highlight', 0.18)), focus=dict(r=4, line=hexp(TOX), lw=1.5),
                      selected=dict(r=4, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app glows magenta with a toxic-green rim
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=7, fill=hexp(MAG, 0.32), line=hexp(TOX, 0.9), lw=1.5),
            'hover': dict(borders=task_borders(side, 10, 9), r=7, fill=hexp(MAG, 0.16)),
            'attention': dict(borders=task_borders(side, 10, 9), r=7, fill=hexp(TOX, 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(LAVM, 0.7), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Bolted lavender frames, a toxic glow and circuit traces.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is HIVE
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=3, TLW=24 + 48, TRW=24 + 14, BH=32 + 3 + 12, rtop=8,
             shadow=(24, 0.6 if dark else 0.24, 0.16 if dark else 0.08, 4, TOX if dark else (60, 0, 80)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (8 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (8 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 5, x1 - x0, 2, hexp(TOX, 0.8 * a)), rect(x0, by0 + TT - 3, x1 - x0, 3, hexp(MAG, a))]
        if nn == 'topleft':
            out += antenna(bx0 + 18, by0 + TT - 6, 18, a) + antenna(bx0 + 34, by0 + TT - 6, 13, a)
            out.append(rect(bx0 + 12, by0 + TT - 9, 28, 4, hexp(LAVM, a)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.95 if act else 0.35), rtop=8, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        # glossy lenses in lavender sockets: magenta to close, toxic green for the rest
        col = MAG if kind == 'close' else (TOX if kind in ('maximize', 'restore') else GOO)
        r = 6.5 if (hov or prs) else 5.5
        out = [f'<circle cx="{cx}" cy="{cy}" r="8.5" style="fill:{hx(LAVM if dark else (120, 96, 150))};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{op if (hov or prs) else 0.55 * op}"/>',
               f'<ellipse cx="{cx - 1.5}" cy="{cy - 2}" rx="2.4" ry="1.6" style="fill:#ffffff;fill-opacity:{0.75 * op}"/>']
        if hov or prs: out.insert(0, f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:{hx(col)};fill-opacity:0.3"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (60, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Antennas with glowing tips by the title over magenta and toxic rules; lens buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.takeover.{P['key']}.desktop", P['name'], 'Alien lab: black and violet, magenta, toxic green, bolted lavender tech.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(MAG if P is HIVE else (200, 10, 120)), hx(TOX), 'TAKEOVER', 'the invasion is loading', 'Rubik Glitch', 'bar', letter=4, size=64))

install_widget(HERE, PKG, 'org.kde.takeover.scanner')
write_env(ROOT, 'Takeover', 'takeover', VARIANTS, 'hive', 'dark=hive light=disguise',
          lambda P: P['plasma'], widgets='org.kde.takeover.scanner@120,100,460,460',
          extra={'WM_FONT': 'Noto Sans,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
