"""Skyport — a retro-futurist airship terminal a thousand years on: a mustard sky, sepia hulls, copper rings and
crosshairs, art-deco rules. Light 'Amber' (noon haze over the docks) and dark 'Dusk' (the hull lights at night)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
COPPER, BRASS = (222, 128, 48), (196, 160, 90)
AMBER = dict(key='amber', label='Amber (light)', id='SkyportAmber', name='Skyport Amber', plasma='SkyportAmber',
    win=(240, 224, 176), view=(250, 242, 216), surf=(229, 208, 152), header=(232, 204, 120), text=(40, 28, 12), muted=(118, 96, 60),
    accent=(206, 112, 34), selbg=(206, 112, 34), seltext=(255, 250, 238), link=(150, 78, 18), visited=(130, 70, 100), pos=(84, 118, 36),
    neu=(196, 136, 16), neg=(178, 48, 28), hover=(206, 112, 34), comp_bg=(38, 29, 18), comp_text=(240, 220, 160), icons='breeze',
    solid='#d9b24a')
DUSK = dict(key='dusk', label='Dusk (dark)', id='SkyportDusk', name='Skyport Dusk', plasma='SkyportDusk',
    win=(38, 29, 18), view=(27, 20, 12), surf=(54, 42, 26), header=(48, 36, 20), text=(242, 222, 164), muted=(170, 146, 104),
    accent=(234, 146, 58), selbg=(234, 146, 58), seltext=(30, 20, 8), link=(240, 192, 92), visited=(220, 150, 170), pos=(164, 194, 92),
    neu=(240, 192, 70), neg=(232, 94, 62), hover=(234, 146, 58), comp_bg=(240, 224, 176), comp_text=(40, 28, 12), icons='breeze-dark',
    solid='#3a2c18')
VARIANTS = (AMBER, DUSK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is DUSK:
        ansi = [((60, 46, 30), (130, 110, 80)), ((226, 96, 64), (244, 140, 100)), ((164, 190, 92), (196, 216, 130)), ((236, 186, 74), (250, 214, 130)),
                ((120, 150, 190), (160, 186, 220)), ((206, 130, 160), (230, 170, 196)), ((120, 186, 170), (160, 214, 200)), ((226, 208, 160), (255, 244, 210))]
    else:
        ansi = [((40, 28, 12), (118, 96, 60)), ((176, 52, 28), (206, 82, 50)), ((84, 116, 30), (110, 146, 50)), ((170, 112, 0), (204, 140, 20)),
                ((50, 84, 140), (76, 112, 170)), ((140, 60, 100), (170, 86, 130)), ((30, 112, 110), (50, 142, 136)), ((200, 184, 140), (255, 248, 226))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: hull pills with deco seams, double-ruled cards
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def seams(n, x, y, w_, h_):
    """hull seams: a copper rule just inside the top edge and a faint one inside the bottom, straight runs only"""
    if n in ('top', 'bottom'):
        yy = y + 4 if n == 'top' else y + h_ - 5
        return [rect(x, yy, w_, 1, cls('Highlight', 0.55 if n == 'top' else 0.3))]
    return []
def rivets(n, x, y, w_, h_):
    """two rivets in each upper corner of a card"""
    if n == 'topleft': return [f'<circle cx="{x + 9}" cy="{y + 9}" r="1.6" class="ColorScheme-Highlight" style="fill:currentColor;fill-opacity:0.8"/>']
    if n == 'topright': return [f'<circle cx="{x + w_ - 9}" cy="{y + 9}" r="1.6" class="ColorScheme-Highlight" style="fill:currentColor;fill-opacity:0.8"/>']
    return []
def look_for(P):
    dark = P is DUSK
    card = lambda r, m: dict(borders=(16, 16, 16, 16), r=r, fill=cls('Background', 0.98), line=INK(0.28), lw=1, margins=m,
                             extra=chain(lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 4, cls('Highlight', 0.5)), rivets),
                             shadow=(20, r, 0.4 if dark else 0.2, 5, (40, 24, 6)))
    return dict(
        dialog=card(6, (18, 18, 18, 18)),
        header=dict(header=dict(borders=(14, 14, 14, 3), r=(6, 6, 0, 0), fill=cls('Background', 0.96), line=INK(0.28), line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 1, w_, 1, cls('Highlight', 0.6))] if n.startswith('bottom') else [],
                                margins=(16, 16, 16, 12)),
                    footer=dict(borders=(14, 3, 14, 14), r=(0, 0, 6, 6), fill=cls('Background', 0.96), line=INK(0.28), line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, cls('Highlight', 0.6))] if n.startswith('top') else [],
                                margins=(16, 12, 16, 16))),
        panel=dict(borders=(20, 10, 20, 10), r=10, fill=cls('Background', 0.96), line=INK(0.3), lw=1, margins=(16, 5, 16, 5), extra=seams,
                   shadow=(16, 10, 0.4 if dark else 0.22, 4, (40, 24, 6))),
        tooltip=dict(borders=(10, 10, 10, 10), r=4, fill=cls('Background', 0.97), line=INK(0.3), margins=(12, 7, 12, 7),
                     extra=lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, 4, 3, cls('Highlight', 0.4))),
        widget=card(8, (22, 22, 22, 20)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=4, fill=cls('Highlight', 0.15)), focus=dict(r=4, line=cls('Highlight'), lw=1),
                      selected=dict(r=4, fill=cls('Highlight', 0.38)), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.48))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=6, fill=cls('Highlight', 0.16), extra=pill_extra(side, cls('Highlight'), 2, 3)),
            'hover': dict(borders=task_borders(side, 10, 9), r=6, fill=cls('Highlight', 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=6, fill=cls('NeutralText', 0.38)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, INK(0.3), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Sepia hulls with copper deco seams and rivets.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a mustard title band, two rings on a crosshair; ring buttons
def rings(cx, cy, col, line, a):
    out = [f'<path d="M{cx - 16},{cy} L{cx + 26},{cy} M{cx + 4},{cy - 14} L{cx + 4},{cy + 14}" style="fill:none;stroke:{hx(line)};stroke-opacity:{0.6 * a};stroke-width:1"/>']
    for dx in (0, 9):
        out.append(f'<circle cx="{cx + dx}" cy="{cy}" r="8" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:2.2"/>')
    return out
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is DUSK
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 54, TRW=24 + 12, BH=32 + 1 + 12, rtop=6,
             shadow=(24, 0.5 if dark else 0.24, 0.1, 7, (40, 24, 6)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            x0 = bx0 + (6 if nn == 'topleft' and not n.startswith('max-') else 0); x1 = bx0 + bw - (6 if nn == 'topright' and not n.startswith('max-') else 0)
            out += [rect(x0, by0 + TT - 5, x1 - x0, 1, hexp(COPPER, a)), rect(x0, by0 + TT - 2, x1 - x0, 1, hexp(P['text'], 0.35 * a))]
        if nn == 'topleft':
            out += rings(bx0 + 32, by0 + TT / 2 - 2, COPPER, P['text'], a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['text'], 0.3 if act else 0.15), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        col = COPPER if kind == 'close' else (P['text'] if not dark else BRASS)
        G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'maximize': f'M{cx-3.5},{cy+2} L{cx},{cy-2} L{cx+3.5},{cy+2}',
             'restore': f'M{cx-3.5},{cy} L{cx+3.5},{cy}', 'minimize': f'M{cx-3.5},{cy-2} L{cx},{cy+2} L{cx+3.5},{cy-2}'}.get(kind)
        out = [f'<path d="M{cx},{cy-10} L{cx},{cy-8.5} M{cx},{cy+8.5} L{cx},{cy+10}" style="fill:none;stroke:{hx(col)};stroke-opacity:{0.5*op};stroke-width:1"/>']
        if hov or prs:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="8" style="fill:{hx(col)};fill-opacity:{0.85 if prs else 1}"/>')
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(P["win"] if not dark else (30, 20, 8))};stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round"/>')
        else:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="7" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.8"/>')
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'), rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 4, (60, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A mustard title band with copper rings on a crosshair; ring buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.skyport.{P['key']}.desktop", P['name'], 'Retro-futurist airship docks in sepia and copper.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['text'] if P is AMBER else (242, 222, 164)), hx(COPPER), 'SKYPORT', 'now boarding', 'Limelight', 'bar', letter=8, size=54))

install_widget(HERE, PKG, 'org.kde.skyport.horizon')
write_env(ROOT, 'Skyport', 'skyport', VARIANTS, 'amber', 'light=amber dark=dusk day=amber night=dusk',
          lambda P: P['plasma'], widgets='org.kde.skyport.horizon@120,100,400,440',
          extra={'WM_FONT': 'Limelight,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
