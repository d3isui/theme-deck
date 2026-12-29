"""Fogbound — a small country town on a foggy night, where the old TV comes on by itself: hazard yellow and black,
test-card colour bars, houndstooth, CRT corners and knob buttons. Light 'Daytime' (yellow haze) and dark 'Static'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
YEL, INKC = (255, 214, 0), (16, 14, 10)
BARS = [(226, 226, 226), (240, 220, 0), (0, 210, 230), (0, 200, 60), (230, 40, 200), (230, 30, 40), (30, 60, 230)]
DAY = dict(key='daytime', label='Daytime (light)', id='FogboundDaytime', name='Fogbound Daytime', plasma='FogboundDaytime',
    win=(252, 248, 230), view=(255, 255, 248), surf=(246, 236, 196), header=(252, 238, 170), text=INKC, muted=(110, 100, 70),
    accent=(232, 186, 0), selbg=(240, 190, 0), seltext=INKC, link=(30, 90, 200), visited=(150, 50, 140), pos=(40, 130, 50),
    neu=(200, 140, 0), neg=(220, 40, 40), hover=(240, 190, 0), comp_bg=(18, 17, 14), comp_text=(255, 244, 200), icons='breeze',
    solid='#ffd800', line=INKC)
STATIC = dict(key='static', label='Static (dark)', id='FogboundStatic', name='Fogbound Static', plasma='FogboundStatic',
    win=(18, 17, 14), view=(10, 10, 8), surf=(32, 30, 24), header=(26, 24, 18), text=(255, 244, 200), muted=(170, 160, 120),
    accent=YEL, selbg=YEL, seltext=INKC, link=(110, 200, 255), visited=(230, 140, 220), pos=(110, 210, 110),
    neu=YEL, neg=(255, 80, 70), hover=YEL, comp_bg=(252, 248, 230), comp_text=INKC, icons='breeze-dark',
    solid='#121110', line=YEL)
VARIANTS = (DAY, STATIC)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is STATIC:
        ansi = [((40, 38, 30), (112, 106, 86)), ((255, 80, 70), (255, 130, 120)), ((110, 210, 110), (160, 230, 150)), ((255, 214, 0), (255, 232, 110)),
                ((80, 150, 255), (140, 190, 255)), ((230, 90, 210), (246, 150, 230)), ((0, 210, 230), (120, 236, 246)), ((226, 218, 190), (255, 252, 236))]
    else:
        ansi = [((16, 14, 10), (110, 100, 70)), ((200, 30, 30), (226, 60, 56)), ((30, 120, 40), (50, 150, 60)), ((170, 120, 0), (200, 150, 0)),
                ((30, 80, 190), (60, 110, 216)), ((170, 30, 150), (200, 60, 180)), ((0, 120, 140), (0, 150, 170)), ((196, 190, 170), (255, 255, 248))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
BP = 28   # colour bars repeat: seven 4 px bars
def colour_bars(yoff, h, pieces=('top',)):
    def ex(n, x, y, w_, h_):
        if n not in pieces: return []
        yy = y + yoff if n == 'top' else y + h_ - yoff - h
        return [rect(x + 4 * i, yy, 4, h, hexp(BARS[i])) for i in range(7)]
    return ex
def houndstooth(rgb, a, cell=7):
    """a houndstooth check, one tooth per 7 px cell (centre piece, tiled on the 28 px repeat)"""
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        out = []
        for i in range(BP // cell):
            for j in range(BP // cell):
                if (i + j) % 2: continue
                cx, cy, c = x + i * cell, y + j * cell, cell
                out.append(path(f'M{cx},{cy} L{cx + c / 2},{cy} L{cx + c},{cy + c / 2} L{cx + c},{cy + c} L{cx + c / 2},{cy + c} L{cx},{cy + c / 2} Z', hexp(rgb, a)))
        return out
    return ex

# ------------------------------------------------------------------ plasma styles: CRT-rounded boxes with a colour-bar strip
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is STATIC
    L = hexp(P['line'])
    HT = houndstooth(P['text'], 0.05 if dark else 0.05)
    box = lambda r, b, m: dict(borders=(b,) * 4, C=BP, tile_center=True, r=r, fill=cls('Background', 0.97), line=L, lw=3, margins=m,
                               extra=chain(HT, colour_bars(5, 3)), shadow=(16, r, 0.5 if dark else 0.22, 4, (40, 30, 0)))
    return dict(
        dialog=box(12, 16, (18, 20, 18, 18)),
        header=dict(header=dict(borders=(16, 16, 16, 3), C=BP, r=(12, 12, 0, 0), fill=cls('Background', 0.96), line=L, lw=3, line_sides='ltr',
                                extra=chain(colour_bars(5, 3), lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 3, L)] if n.startswith('bottom') else []), margins=(18, 20, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 12, 12), fill=cls('Background', 0.96), line=L, lw=3, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, L)] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=box(12, 14, (14, 6, 14, 4)),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(16, 18, (22, 24, 22, 20)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=5, fill=cls('Highlight', 0.22)), focus=dict(r=5, line=cls('Highlight'), lw=2),
                      selected=dict(r=5, fill=cls('Highlight', 0.55)), **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.65))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(YEL, 0.85 if not dark else 0.3), line=hexp(INKC if not dark else YEL), lw=2),
            'hover': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(YEL, 0.35 if not dark else 0.15)),
            'attention': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(BARS[4], 0.4), line=hexp(BARS[4]), lw=2),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, cls('Text', 0.35), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'CRT-rounded boxes, a colour-bar strip and faint houndstooth.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: colour bars by the title; TV knob buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is STATIC
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=3, TLW=24 + 48, TRW=24 + 14, BH=32 + 3 + 12, rtop=12,
             shadow=(24, 0.55 if dark else 0.24, 0.1, 6, (40, 30, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 3, bw, 3, hexp(P['line'], a)))
        if nn == 'topleft':
            x0 = bx0 + 10
            for i, c in enumerate(BARS):
                out.append(rect(x0 + 4.5 * i, by0 + 8, 4.5, TT - 18, hexp(c, a)))
            out.append(rect(x0, by0 + TT - 10, 31.5, 3, hexp((20, 20, 20), a)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        knob = YEL if (hov or prs) else ((60, 58, 50) if dark else (232, 226, 206))
        ang = {'close': 45, 'maximize': -45, 'restore': -45, 'minimize': 180}.get(kind, 0) + (30 if prs else 0)
        a = math.radians(ang - 90)
        out = [f'<circle cx="{cx}" cy="{cy}" r="8.5" style="fill:{hx(knob)};fill-opacity:{op};stroke:{hx(INKC if not dark else YEL)};stroke-opacity:{op};stroke-width:2"/>',
               f'<path d="M{cx},{cy} L{cx + 6.5 * math.cos(a):.2f},{cy + 6.5 * math.sin(a):.2f}" style="fill:none;stroke:{hx(INKC if (hov or prs or not dark) else YEL)};stroke-opacity:{op};stroke-width:2.4;stroke-linecap:round"/>']
        if kind == 'close': out.append(f'<circle cx="{cx}" cy="{cy}" r="2.2" style="fill:{hx(BARS[5])};fill-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Test-card colour bars by the title; TV knob buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.fogbound.{P['key']}.desktop", P['name'], 'Yellow fog, black, colour bars and houndstooth.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(INKC if P is DAY else YEL), hx(BARS[2]), 'FOGBOUND', 'tuning in', 'Archivo Black', 'blocks', letter=6, size=56))

install_widget(HERE, PKG, 'org.kde.fogbound.lateshow')
write_env(ROOT, 'Fogbound', 'fogbound', VARIANTS, 'daytime', 'light=daytime dark=static day=daytime night=static',
          lambda P: P['plasma'], widgets='org.kde.fogbound.lateshow@120,100,440,460',
          extra={'WM_FONT': 'Archivo Black,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
