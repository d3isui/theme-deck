"""Lamplight — an old horror poster: a black night street, one lamp pouring a cone of cream light through fog onto a
house, wrought-iron railings, and heavy lilac capitals overhead. Dark 'Midnight' and light 'Fog'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
LILAC, LAMP, IRON, MIST = (176, 166, 222), (246, 236, 190), (16, 20, 18), (200, 206, 194)
MIDNIGHT = dict(key='midnight', label='Midnight (dark)', id='LamplightMidnight', name='Lamplight Midnight', plasma='LamplightMidnight',
    win=(14, 16, 16), view=(8, 10, 10), surf=(26, 30, 28), header=(20, 23, 22), text=(232, 230, 220), muted=(146, 148, 138),
    accent=LILAC, selbg=(150, 138, 210), seltext=(12, 12, 16), link=(200, 190, 240), visited=(210, 170, 200), pos=(150, 200, 130),
    neu=LAMP, neg=(220, 90, 80), hover=(150, 138, 210), comp_bg=(234, 236, 228), comp_text=(18, 20, 20), icons='breeze-dark',
    solid='#0c0f0e', line=(70, 76, 72))
FOG = dict(key='fog', label='Fog (light)', id='LamplightFog', name='Lamplight Fog', plasma='LamplightFog',
    win=(232, 234, 226), view=(244, 245, 240), surf=(218, 222, 212), header=(224, 228, 218), text=(20, 22, 26), muted=(96, 100, 100),
    accent=(100, 86, 170), selbg=(110, 96, 180), seltext=(255, 255, 255), link=(70, 60, 150), visited=(120, 60, 120), pos=(40, 110, 50),
    neu=(150, 110, 0), neg=(180, 40, 36), hover=(110, 96, 180), comp_bg=(14, 16, 16), comp_text=(232, 230, 220), icons='breeze',
    solid='#c8cec2', line=(120, 124, 120))
VARIANTS = (MIDNIGHT, FOG)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is MIDNIGHT:
        ansi = [((40, 44, 42), (110, 114, 108)), ((220, 96, 86), (240, 146, 136)), ((150, 200, 130), (190, 226, 170)), ((236, 220, 150), (248, 238, 196)),
                ((130, 150, 210), (176, 190, 236)), ((176, 166, 222), (210, 202, 242)), ((120, 190, 180), (170, 220, 210)), ((214, 212, 202), (250, 248, 240))]
    else:
        ansi = [((20, 22, 26), (96, 100, 100)), ((180, 40, 36), (206, 70, 60)), ((40, 110, 50), (60, 136, 70)), ((150, 110, 0), (180, 140, 20)),
                ((40, 70, 150), (66, 96, 180)), ((100, 80, 170), (130, 110, 196)), ((20, 110, 110), (40, 136, 136)), ((180, 184, 176), (255, 255, 250))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

FP = 8
def railing(n, x, y, w_, h_, col, a=1.0, hgt=9):
    """wrought-iron pickets with spear tips standing along the bottom edge, one every 8 px"""
    if n != 'bottom': return []
    base = y + h_ - 4
    out = [rect(x, base - 1.5, w_, 1.5, hexp(col, a)), rect(x, base - hgt + 3, w_, 1, hexp(col, a * 0.8))]
    k = x
    while k < x + w_:
        out.append(rect(k + 3.25, base - hgt, 1.5, hgt, hexp(col, a)))
        out.append(path(f'M{k + 4},{base - hgt - 3} L{k + 5.6},{base - hgt + 0.5} L{k + 2.4},{base - hgt + 0.5} Z', hexp(col, a)))
        k += FP
    return out
def lamp(cx, cy, a=1.0, r=7, dark=True):
    """a glowing lamp head in its own halo"""
    halo = LAMP if dark else (250, 244, 214)
    return [f'<circle cx="{cx}" cy="{cy}" r="{r * 2.4:.2f}" style="fill:{hx(halo)};fill-opacity:{0.1 * a}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r * 1.6:.2f}" style="fill:{hx(halo)};fill-opacity:{0.2 * a}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(LAMP)};fill-opacity:{a}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is MIDNIGHT
    L = hexp(P['line'], 0.9)
    RC = (64, 70, 66) if dark else (70, 74, 72)
    def corner_lamp(n, x, y, w_, h_):
        if n == 'topleft': return [f'<circle cx="{x + 10}" cy="{y + 10}" r="9" style="fill:{hx(LAMP)};fill-opacity:{0.16 if dark else 0.4}"/>', f'<circle cx="{x + 10}" cy="{y + 10}" r="3" style="fill:{hx(LAMP if dark else (200, 180, 90))}"/>']
        return []
    box = lambda r, b, m: dict(borders=(b, b, b, b + 6), C=FP, r=r, fill=cls('Background', 0.97), line=L, lw=1, margins=m,
                               extra=chain(lambda n, x, y, w_, h_: railing(n, x, y, w_, h_, RC, 0.9), corner_lamp),
                               shadow=(18, r, 0.6 if dark else 0.2, 5, (0, 0, 0)))
    return dict(
        dialog=box(3, 18, (20, 20, 20, 24)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(3, 3, 0, 0), fill=cls('Background', 0.96), line=L, lw=1, line_sides='ltr',
                                extra=chain(corner_lamp, lambda n, x, y, w_, h_: [rect(x, y + h_ - 1.5, w_, 1.5, hexp(LILAC, 0.8))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 22), C=FP, r=(0, 0, 3, 3), fill=cls('Background', 0.96), line=L, lw=1, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 1.5, hexp(LILAC, 0.8))] if n.startswith('top') else []) + railing(n, x, y, w_, h_, RC, 0.9), margins=(18, 14, 18, 24))),
        panel=dict(borders=(14, 10, 14, 10), r=3, fill=cls('Background', 0.95), line=L, lw=1, margins=(14, 4, 14, 4),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 1, hexp(LILAC, 0.35))] if n == 'top' else [], shadow=(12, 3, 0.5 if dark else 0.15, 2, (0, 0, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=3, fill=cls('Background', 0.97), line=L, lw=1, margins=(12, 7, 12, 7)),
        widget=box(3, 20, (24, 24, 24, 30)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.15)), focus=dict(r=2, line=cls('Highlight'), lw=1),
                      selected=dict(r=2, fill=cls('Highlight', 0.38)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.48))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app stands in a pool of lamplight
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(LAMP, 0.16 if dark else 0.5), extra=pill_extra(side, hexp(LAMP if dark else (150, 120, 40)), 3, 2, glow=[(0.3, 0, 8)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(LAMP, 0.08 if dark else 0.3)),
            'attention': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(LILAC, 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(LILAC, 0.5), 2, 2)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Iron railings, a lamp in the corner and lilac rules.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is MIDNIGHT
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 48, TRW=24 + 12, BH=32 + 1 + 12, rtop=3,
             shadow=(26, 0.65 if dark else 0.22, 0.05, 8, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 2, bw, 1.5, hexp(LILAC, 0.8 * a)))
        if nn == 'topleft':   # the lamp: a post, an arm and a glowing head with a cone of light falling right
            out.append(path(f'M{bx0 + 22},{by0 + 13} L{bx0 + 60},{by0 + TT - 3} L{bx0 + 30},{by0 + TT - 3} Z', hexp(LAMP, (0.14 if dark else 0.35) * a)))
            out += lamp(bx0 + 22, by0 + 13, a, 5, dark)
            out.append(rect(bx0 + 21, by0 + 17, 2, TT - 20, hexp(IRON if not dark else (90, 96, 92), a)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.9 if act else 0.35), rtop=3, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        # a house window: four panes, lit when you point at it (close glows red)
        lit = (240, 110, 90) if kind == 'close' else LAMP
        frame = (90, 96, 92) if dark else (70, 74, 72)
        out = [f'<rect x="{cx - 6}" y="{cy - 7}" width="12" height="14" style="fill:{hx(lit) if (hov or prs) else "none"};fill-opacity:{op};stroke:{hx(frame if not (hov or prs) else lit)};stroke-opacity:{op};stroke-width:1.5"/>',
               f'<path d="M{cx},{cy - 7} L{cx},{cy + 7} M{cx - 6},{cy} L{cx + 6},{cy}" style="stroke:{hx(frame if not (hov or prs) else IRON)};stroke-opacity:{op};stroke-width:1.2"/>']
        if hov or prs: out.insert(0, f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:{hx(lit)};fill-opacity:0.22"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 24))
    aurorae_rc(AU, P['id'], rc_general(LILAC if dark else (100, 86, 170), P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 24, 22, 24, 4, (68, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A streetlamp pouring light by the title; lit-window buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.lamplight.{P['key']}.desktop", P['name'], 'A black street, one lamp in the fog, iron railings and lilac capitals.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(LILAC if P is MIDNIGHT else (100, 86, 170)), hx(LAMP if P is MIDNIGHT else IRON), 'LAMPLIGHT', 'someone is at the door', 'Abril Fatface', 'bar', letter=2, size=72))

install_widget(HERE, PKG, 'org.kde.lamplight.street')
write_env(ROOT, 'Lamplight', 'lamplight', VARIANTS, 'midnight', 'dark=midnight light=fog night=midnight day=fog',
          lambda P: P['plasma'], widgets='org.kde.lamplight.street@120,100,460,480',
          extra={'WM_FONT': 'Abril Fatface,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
