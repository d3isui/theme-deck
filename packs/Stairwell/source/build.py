"""Stairwell — a film poster about a house built on two levels: a glass-and-concrete modernist home on a clipped
lawn, black censor bars across faces, wide classical capitals, and a staircase that only goes down.
Light 'Garden' (the lawn, the glass, the afternoon) and dark 'Basement' (the half-buried flat below)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
BAR, LAWN, GLASS, CONC, BULB = (10, 10, 12), (86, 140, 62), (64, 140, 140), (176, 180, 176), (236, 196, 110)
GARDEN = dict(key='garden', label='Garden (light)', id='StairwellGarden', name='Stairwell Garden', plasma='StairwellGarden',
    win=(238, 240, 236), view=(250, 251, 249), surf=(224, 228, 222), header=(230, 234, 228), text=(26, 32, 30), muted=(96, 106, 100),
    accent=(52, 120, 60), selbg=(52, 120, 60), seltext=(255, 255, 255), link=(30, 110, 120), visited=(110, 70, 130), pos=(40, 120, 50),
    neu=(170, 120, 0), neg=(190, 40, 36), hover=(52, 120, 60), comp_bg=(22, 26, 22), comp_text=(232, 236, 230), icons='breeze',
    solid='#5a8c44', line=(46, 52, 50))
BASEMENT = dict(key='basement', label='Basement (dark)', id='StairwellBasement', name='Stairwell Basement', plasma='StairwellBasement',
    win=(24, 28, 24), view=(16, 19, 16), surf=(36, 42, 36), header=(30, 35, 30), text=(226, 230, 220), muted=(146, 154, 140),
    accent=BULB, selbg=(200, 160, 80), seltext=(20, 22, 18), link=(130, 200, 196), visited=(190, 160, 210), pos=(140, 200, 110),
    neu=BULB, neg=(230, 90, 70), hover=(200, 160, 80), comp_bg=(238, 240, 236), comp_text=(26, 32, 30), icons='breeze-dark',
    solid='#1c211c', line=CONC)
VARIANTS = (GARDEN, BASEMENT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is BASEMENT:
        ansi = [((50, 56, 50), (116, 124, 112)), ((230, 96, 76), (246, 146, 126)), ((140, 200, 110), (182, 226, 160)), ((236, 196, 110), (248, 222, 160)),
                ((110, 156, 200), (160, 194, 226)), ((180, 140, 200), (210, 180, 226)), ((110, 196, 190), (160, 224, 218)), ((214, 218, 208), (250, 250, 246))]
    else:
        ansi = [((26, 32, 30), (96, 106, 100)), ((180, 40, 36), (206, 70, 60)), ((40, 120, 50), (60, 146, 70)), ((160, 110, 0), (190, 140, 20)),
                ((40, 90, 150), (66, 116, 180)), ((120, 60, 130), (150, 90, 160)), ((20, 120, 124), (40, 146, 150)), ((190, 194, 188), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def steps(x, y, n, sw, sh, paint):
    """a staircase going down to the right: n steps of sw x sh, as one solid profile"""
    d = f'M{x},{y}'
    for i in range(n): d += f' L{x + sw * (i + 1)},{y + sh * i} L{x + sw * (i + 1)},{y + sh * (i + 1)}'
    d += f' L{x},{y + sh * n} Z'
    return path(d, paint)
def censor(x, y, w_, h=4, a=1.0): return rect(x, y, w_, h, hexp(BAR, a))

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is BASEMENT
    L = hexp(P['line'], 0.75 if dark else 0.85)
    STEP = hexp(CONC if dark else (150, 156, 150), 0.35 if dark else 0.55)
    def ex(n, x, y, w_, h_):   # a glass line inside the top, a censor bar top-left, a stair down bottom-right
        out = []
        if n == 'top': out.append(rect(x, y + h_ - 4, w_, 1, hexp(GLASS, 0.5)))
        if n == 'topleft': out.append(censor(x + 6, y + 6, w_ - 6, 4))
        if n == 'bottomright': out.append(steps(x + w_ - 15, y + h_ - 15, 3, 3.5, 3.5, STEP))
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.97), line=L, lw=1, margins=m, extra=ex,
                               shadow=(18, r, 0.45 if dark else 0.18, 6, (10, 20, 10)))
    return dict(
        dialog=box(2, 18, (20, 20, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(2, 2, 0, 0), fill=cls('Background', 0.96), line=L, lw=1, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ([censor(x + 6, y + 6, w_ - 6, 4)] if n == 'topleft' else []) + ([rect(x, y + h_ - 1, w_, 1, L)] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 2, 2), fill=cls('Background', 0.96), line=L, lw=1, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, L)] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), r=2, fill=cls('Background', 0.96), line=L, lw=1, margins=(14, 4, 14, 4),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 1, hexp(GLASS, 0.45))] if n == 'bottom' else [], shadow=(12, 2, 0.4 if dark else 0.15, 3, (10, 20, 10))),
        tooltip=dict(borders=(10, 10, 10, 10), r=2, fill=cls('Background', 0.97), line=L, lw=1, margins=(12, 7, 12, 7)),
        widget=box(2, 20, (24, 24, 24, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=1, fill=cls('Highlight', 0.14)), focus=dict(r=1, line=cls('Highlight'), lw=1),
                      selected=dict(r=1, fill=cls('Highlight', 0.34)), **{'selected+hover': dict(r=1, fill=cls('Highlight', 0.44))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app gets a censor bar laid over its edge
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=1, fill=cls('Highlight', 0.14), extra=pill_extra(side, hexp(BAR if not dark else BULB), 4, 2)),
            'hover': dict(borders=task_borders(side, 10, 9), r=1, fill=cls('Highlight', 0.1)),
            'attention': dict(borders=task_borders(side, 10, 9), r=1, fill=cls('NeutralText', 0.35)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, cls('Text', 0.35), 2, 2)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Concrete hairlines, a censor bar and a stair going down.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is BASEMENT
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 44, TRW=24 + 12, BH=32 + 1 + 12, rtop=2,
             shadow=(24, 0.5 if dark else 0.2, 0.06, 8, (10, 20, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 1, bw, 1, hexp(P['line'], 0.6 * a)))
            out.append(rect(bx0, by0 + TT - 4, bw, 1.5, hexp(GLASS, 0.45 * a)))
        if nn == 'topleft':
            out.append(censor(bx0 + 10, by0 + 12, 34, 7, a))
        if nn == 'topright':
            out.append(steps(bx0 + bw - 34, by0 + 9, 4, 4, 4, hexp(CONC if dark else (150, 156, 150), 0.6 * a)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.7 if act else 0.3), rtop=2, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = (190, 40, 36) if kind == 'close' and (hov or prs) else (LAWN if not dark else BULB)
        # a flat stepping stone; pointing at it lays a black bar across
        out = [f'<rect x="{cx - 7}" y="{cy - 5}" width="14" height="10" style="fill:{hx(col)};fill-opacity:{op * (1 if (hov or prs) else 0.75)}"/>']
        if hov or prs: out.append(f'<rect x="{cx - 9}" y="{cy - 1.5}" width="18" height="3" style="fill:{hx(BAR)}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 4, (48, 48)))
    aurorae_meta(AU, P['id'], P['name'], 'A censor bar by the title, a stair at the right; stepping-stone buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.stairwell.{P['key']}.desktop", P['name'], 'Glass, concrete, a lawn, censor bars and a stair going down.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx((250, 250, 248) if P is GARDEN else P['text']), hx(BAR if P is GARDEN else BULB), 'STAIRWELL', 'mind the steps', 'Marcellus', 'bar', letter=12, size=60))

install_widget(HERE, PKG, 'org.kde.stairwell.stairs')
write_env(ROOT, 'Stairwell', 'stairwell', VARIANTS, 'garden', 'light=garden dark=basement day=garden night=basement',
          lambda P: P['plasma'], widgets='org.kde.stairwell.stairs@120,100,460,440',
          extra={'WM_FONT': 'Marcellus,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
