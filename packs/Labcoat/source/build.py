"""Labcoat — a boy genius's secret laboratory: icy blues, a crisp white lab coat, purple rubber gloves, a yellow plaque
with green-outlined lettering, chunky round-bezel monitors, floor tiles and test tubes of bright red liquid.
Light 'Lab' and dark 'Night Shift'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ICE, LABB, GLOVE, PLAQ, GOOG, TUBE, INKC = (196, 224, 244), (90, 150, 206), (124, 60, 176), (252, 228, 40), (140, 204, 60), (214, 40, 40), (16, 20, 30)
LAB = dict(key='lab', label='Lab (light)', id='LabcoatLab', name='Labcoat Lab', plasma='LabcoatLab',
    win=(244, 250, 254), view=(255, 255, 255), surf=(222, 236, 248), header=(232, 242, 250), text=INKC, muted=(84, 104, 130),
    accent=GLOVE, selbg=LABB, seltext=(255, 255, 255), link=(30, 90, 170), visited=(110, 60, 160), pos=(60, 140, 30),
    neu=(190, 140, 0), neg=TUBE, hover=LABB, comp_bg=(18, 30, 52), comp_text=(232, 242, 250), icons='breeze',
    solid='#c4e0f4', line=INKC)
NIGHT = dict(key='nightshift', label='Night Shift (dark)', id='LabcoatNightShift', name='Labcoat Night Shift', plasma='LabcoatNightShift',
    win=(18, 30, 52), view=(10, 20, 38), surf=(28, 46, 76), header=(24, 38, 64), text=(232, 242, 250), muted=(150, 176, 206),
    accent=PLAQ, selbg=(80, 140, 210), seltext=(255, 255, 255), link=(150, 210, 255), visited=(200, 170, 240), pos=GOOG,
    neu=PLAQ, neg=(255, 90, 80), hover=(80, 140, 210), comp_bg=(244, 250, 254), comp_text=INKC, icons='breeze-dark',
    solid='#122034', line=ICE)
VARIANTS = (LAB, NIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((44, 62, 94), (114, 134, 166)), ((255, 96, 90), (255, 150, 140)), ((140, 204, 60), (186, 230, 130)), ((252, 228, 40), (255, 240, 140)),
                ((100, 160, 240), (160, 200, 250)), ((170, 110, 230), (206, 166, 244)), ((80, 210, 220), (150, 236, 240)), ((214, 226, 240), (255, 255, 255))]
    else:
        ansi = [((16, 20, 30), (84, 104, 130)), ((200, 30, 30), (226, 60, 56)), ((60, 140, 30), (80, 166, 50)), ((180, 130, 0), (206, 160, 10)),
                ((30, 90, 170), (60, 120, 200)), ((124, 60, 176), (154, 90, 206)), ((0, 120, 150), (20, 146, 176)), ((186, 200, 214), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

TP = 24
def tiles(dark):
    """lab floor tiles: a fine grid every 24 px across the middle"""
    col, a = (LABB, 0.16) if not dark else (ICE, 0.08)
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [rect(x, y, w_, 1, hexp(col, a)), rect(x, y, 1, h_, hexp(col, a))]
    return ex
def tube(x, y, h, fill, a=1.0, ink=INKC):
    """a test tube in a rack with coloured liquid"""
    return [f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" style="fill:#ffffff;fill-opacity:{0.7 * a};stroke:{hx(ink)};stroke-opacity:{a};stroke-width:1.1"/>',
            f'<rect x="{x + 0.8}" y="{y + h * 0.45:.2f}" width="3.4" height="{h * 0.55 - 0.8:.2f}" rx="1.7" style="fill:{hx(fill)};fill-opacity:{a}"/>']
def plaque(x, y, w_, h, a=1.0):
    """the yellow plaque with a notched top and green trim"""
    return [path(f'M{x},{y + 4} L{x + w_ * 0.3},{y + 4} L{x + w_ * 0.36},{y} L{x + w_},{y} L{x + w_},{y + h} L{x},{y + h} Z', hexp(PLAQ, a)),
            f'<path d="M{x},{y + 4} L{x + w_ * 0.3},{y + 4} L{x + w_ * 0.36},{y} L{x + w_},{y} L{x + w_},{y + h} L{x},{y + h} Z" style="fill:none;stroke:{hx(INKC)};stroke-opacity:{a};stroke-width:1.4"/>',
            rect(x + 4, y + h * 0.45, w_ - 8, 2.4, hexp(GOOG, a)), rect(x + 4, y + h * 0.72, w_ * 0.6, 2.4, hexp(INKC, 0.8 * a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is NIGHT
    L = hexp(INKC if not dark else (6, 10, 20), 1)
    BEZ = hexp((170, 200, 226) if not dark else (60, 90, 130), 1)
    def ex(n, x, y, w_, h_):
        if n == 'bottomright': return tube(x + w_ - 20, y + h_ - 22, 14, TUBE) + tube(x + w_ - 13, y + h_ - 22, 14, GOOG)
        return []
    box = lambda r, b, m: dict(borders=(b,) * 4, C=TP, tile_center=True, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m,
                               extra=chain(tiles(dark), lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 5, BEZ), ex),
                               shadow=(14, r, 0.5 if dark else 0.2, 5, (10, 30, 60)))
    return dict(
        dialog=box(14, 22, (24, 24, 24, 24)),
        header=dict(header=dict(borders=(18, 18, 18, 3), r=(14, 14, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 3, hexp(PLAQ))] if n.startswith('bottom') else [], margins=(20, 20, 20, 14)),
                    footer=dict(borders=(18, 3, 18, 18), r=(0, 0, 14, 14), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(PLAQ))] if n.startswith('top') else [], margins=(20, 14, 20, 20))),
        panel=dict(borders=(18, 12, 18, 12), r=14, fill=cls('Background', 0.96), line=L, lw=2, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, 14, 4, BEZ), shadow=(12, 14, 0.45 if dark else 0.18, 3, (10, 30, 60))),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=hexp(PLAQ), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(16, 24, (28, 28, 28, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.18)), focus=dict(r=6, line=hexp(GLOVE), lw=1.5),
                      selected=dict(r=6, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app sits on a yellow plaque with a glove-purple bar
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(PLAQ, 0.5 if not dark else 0.3), line=hexp(INKC if not dark else PLAQ, 0.8), lw=1.2, extra=pill_extra(side, hexp(GLOVE), 3, 3)),
            'hover': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(PLAQ, 0.25 if not dark else 0.15)),
            'attention': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(TUBE, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(LABB, 0.8), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Round monitor bezels, floor tiles and test tubes.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NIGHT
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 14, BH=32 + 2 + 14, rtop=14,
             shadow=(22, 0.5 if dark else 0.22, 0.06, 6, (10, 30, 60)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (14 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (14 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 3, x1 - x0, 3, hexp(PLAQ, a)), rect(x0, by0 + TT - 5, x1 - x0, 1.5, hexp(GOOG, 0.8 * a))]
        if nn == 'topleft':
            out += plaque(bx0 + 14, by0 + 9, 30, 18, a)
            out += tube(bx0 + 48, by0 + 10, 18, TUBE, a, P['line'] if dark else INKC) + tube(bx0 + 55, by0 + 10, 18, GOOG, a, P['line'] if dark else INKC)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(INKC if not dark else (6, 10, 20), 1 if act else 0.4), rtop=14, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # chunky console buttons in a round bezel
        col = TUBE if kind == 'close' else (GOOG if kind in ('maximize', 'restore') else LABB)
        out = [f'<circle cx="{cx}" cy="{cy}" r="8.5" style="fill:{hx((170, 200, 226) if not dark else (60, 90, 130))};fill-opacity:{op};stroke:{hx(INKC)};stroke-opacity:{op};stroke-width:1.4"/>',
               f'<circle cx="{cx}" cy="{cy + (0.8 if prs else 0)}" r="{5.5 if (hov or prs) else 5}" style="fill:{hx(col)};fill-opacity:{op if (hov or prs) else 0.75 * op};stroke:{hx(INKC)};stroke-opacity:{op};stroke-width:1.2"/>',
               f'<circle cx="{cx - 1.8}" cy="{cy - 1.8}" r="1.5" style="fill:#ffffff;fill-opacity:{0.8 * op}"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (8, 8), (18, 18), 22, 22, 22, 4, (66, 18)))
    aurorae_meta(AU, P['id'], P['name'], 'A yellow plaque and test tubes by the title; console buttons in round bezels')

for P in VARIANTS:
    lnf(PKG, f"org.kde.labcoat.{P['key']}.desktop", P['name'], 'Icy lab blues, a white coat, purple gloves, a yellow plaque and test tubes.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(GLOVE if P is LAB else PLAQ), hx(GOOG), 'LABCOAT', 'experiment in progress', 'Freckle Face', 'bar', letter=4, size=72))

install_widget(HERE, PKG, 'org.kde.labcoat.experiment')
write_env(ROOT, 'Labcoat', 'labcoat', VARIANTS, 'lab', 'light=lab dark=nightshift night=nightshift day=lab',
          lambda P: P['plasma'], widgets='org.kde.labcoat.experiment@120,100,460,460',
          extra={'WM_FONT': 'Freckle Face,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
