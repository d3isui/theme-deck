"""Loam — a soil survey in the field: humus, umber and sand, a surveyor's ruler along the top of every popup, the soil
horizons along the bottom, a red survey flag and a slab-serif field notebook. Brown is the least-used colour in the
deck; this one is the real ground. Dark 'Humus' and light 'Sand'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
HUMUS, UMBER, CLAY, SAND, MOSS, IRON, CHALK = (46, 32, 22), (110, 76, 48), (160, 112, 72), (206, 178, 134), (120, 166, 64), (184, 74, 40), (240, 232, 216)
HUM = dict(key='humus', label='Humus (dark)', id='LoamHumus', name='Loam Humus', plasma='LoamHumus',
    win=(42, 32, 24), view=(32, 24, 18), surf=(58, 45, 34), header=(50, 38, 29), text=(238, 226, 208), muted=(172, 154, 132),
    accent=(214, 174, 122), selbg=(134, 92, 56), seltext=(255, 255, 255), link=(170, 206, 120), visited=(220, 160, 140), pos=(160, 206, 110),
    neu=(226, 180, 90), neg=(236, 120, 90), hover=(134, 92, 56), comp_bg=CHALK, comp_text=(32, 24, 18), icons='breeze-dark',
    solid='#3b2c20', line=(18, 12, 8))
SANDV = dict(key='sand', label='Sand (light)', id='LoamSand', name='Loam Sand', plasma='LoamSand',
    win=(242, 234, 220), view=(250, 246, 238), surf=(230, 220, 202), header=(236, 228, 212), text=(50, 38, 28), muted=(122, 104, 84),
    accent=(120, 80, 46), selbg=(126, 86, 50), seltext=(255, 255, 255), link=(60, 110, 40), visited=(140, 60, 50), pos=(70, 120, 40),
    neu=(150, 104, 30), neg=(170, 60, 40), hover=(126, 86, 50), comp_bg=(42, 32, 24), comp_text=(242, 234, 220), icons='breeze',
    solid='#82644a', line=(112, 88, 64))
VARIANTS = (HUM, SANDV)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is HUM:
        ansi = [((70, 56, 44), (130, 114, 96)), ((236, 120, 90), (246, 166, 140)), ((160, 206, 110), (200, 228, 160)), ((226, 180, 90), (240, 210, 150)),
                ((130, 160, 210), (176, 196, 230)), ((206, 150, 170), (230, 190, 204)), ((120, 190, 170), (170, 220, 206)), ((224, 212, 192), (255, 255, 255))]
    else:
        ansi = [((50, 38, 28), (122, 104, 84)), ((170, 60, 40), (196, 90, 66)), ((70, 120, 40), (96, 146, 60)), ((150, 104, 30), (176, 130, 50)),
                ((50, 90, 150), (80, 120, 176)), ((140, 70, 100), (166, 100, 126)), ((40, 120, 110), (60, 146, 136)), ((196, 186, 170), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
def ruler(x, y, w_, col, a=1.0, x_origin=0):
    """a surveyor's ruler: a line with ticks every 4 px, a longer one every 12 and every 24 (period 24, so tiles join)"""
    out = [rect(x, y, w_, 1, hexp(col, a))]
    k = math.ceil((x - x_origin) / 4) * 4 + x_origin
    while k < x + w_ - 0.01:
        p = round(k - x_origin) % 24
        hh = 6 if p == 0 else (4 if p == 12 else 2)
        out.append(rect(k, y + 1, 1, hh, hexp(col, a * (1 if hh > 2 else 0.7)))); k += 4
    return out
def strata(x, y, w_, a=1.0, dark=True, th=2.0, gap=0.4):
    """the soil horizons in section: humus over umber over sand"""
    cols = [UMBER, CLAY, SAND] if dark else [HUMUS, UMBER, CLAY]
    return [rect(x, y + i * (th + gap), w_, th, hexp(c, a)) for i, c in enumerate(cols)]
def flag(x, y, s=1.0, a=1.0):
    """a survey flag: a thin stake with a red pennant"""
    return [rect(x, y, 1.4 * s, 16 * s, hexp(UMBER, a)), path(f'M{x + 1.4 * s:.2f},{y:.2f} L{x + 11 * s:.2f},{y + 3.5 * s:.2f} L{x + 1.4 * s:.2f},{y + 7 * s:.2f} Z', hexp(IRON, a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is HUM
    L = hexp(P['line'], 1)
    RUL = SAND if dark else UMBER
    def ex(n, x, y, w_, h_):   # popups: a ruler along the top, a survey flag in the top-right corner, the soil horizons along the bottom
        out = []
        if n == 'top': out += ruler(x, y + 6, w_, RUL, 0.8, x_origin=x)
        if n == 'topleft': out += ruler(x + 10, y + 6, w_ - 10, RUL, 0.8, x_origin=x + w_)
        if n == 'topright': out += ruler(x, y + 6, w_ - 10, RUL, 0.8, x_origin=x) + flag(x + w_ - 14, y + 4, 0.9)
        if n == 'bottom': out += strata(x, y + h_ - 11, w_, 0.9, dark)
        if n == 'bottomleft': out += strata(x + 9, y + h_ - 11, w_ - 9, 0.9, dark)
        if n == 'bottomright': out += strata(x, y + h_ - 11, w_ - 9, 0.9, dark)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.97), line=L, lw=1.4, margins=m, extra=ex,
                               shadow=(16, r, 0.6 if dark else 0.24, 5, (30, 20, 10)))
    def panel_ex(n, x, y, w_, h_):   # the horizons in fine lines along the bar's bottom edge, under the icons' margin
        if n == 'bottom': return strata(x, y + h_ - 6, w_, 0.8, dark, th=1.2, gap=0.6)
        if n == 'bottomleft': return strata(x + 4, y + h_ - 6, w_ - 4, 0.8, dark, th=1.2, gap=0.6)
        if n == 'bottomright': return strata(x, y + h_ - 6, w_ - 4, 0.8, dark, th=1.2, gap=0.6)
        return []
    return dict(
        dialog=box(5, 24, (22, 24, 22, 24)),
        header=dict(header=dict(borders=(16, 18, 16, 3), C=24, r=(5, 5, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.4, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else ([rect(x, y + h_ - 2, w_, 1, hexp(RUL, 0.6))] if n.startswith('bottom') else []),
                                margins=(18, 22, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=24, r=(0, 0, 5, 5), fill=cls('Background', 0.96), line=L, lw=1.4, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('bottom') else ([rect(x, y, w_, 1, hexp(RUL, 0.6))] if n.startswith('top') else []),
                                margins=(18, 14, 18, 20))),
        panel=dict(borders=(12, 6, 12, 10), C=24, r=3, fill=cls('Background', 0.96), line=L, lw=1.4, margins=(12, 4, 12, 9), extra=panel_ex,
                   shadow=(12, 3, 0.55 if dark else 0.2, 3, (30, 20, 10))),
        tooltip=dict(borders=(10, 10, 10, 10), r=4, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(6, 26, (26, 28, 26, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=3, fill=cls('Highlight', 0.18)), focus=dict(r=3, line=hexp(RUL), lw=1.4),
                      selected=dict(r=3, fill=cls('Highlight', 0.55)), **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.65))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app: a sand wash with a moss-green line beneath, like a sprout on the surface
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(SAND, 0.2 if dark else 0.42), line=hexp(RUL, 0.6), lw=1, extra=pill_extra(side, hexp(MOSS), 3, 4)),
            'hover': dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(SAND, 0.12 if dark else 0.26)),
            'attention': dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(IRON, 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(RUL, 0.6), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Humus, umber and sand: a surveyor\'s ruler, the soil horizons and a red survey flag.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a soil-dark title band with the horizons under it and a survey flag; pebble buttons
TITLE_ON = (240, 230, 212)
TITLE_OFF = {'humus': (160, 142, 120), 'sand': (238, 228, 210)}
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is HUM
    TT = 36
    BAND = (64, 47, 34) if dark else (110, 80, 54)
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 14, BH=32 + 2 + 12, rtop=5,
             shadow=(22, 0.6 if dark else 0.28, 0.08, 6, (30, 20, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (5 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (5 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 7.2 + i * 2.4, x1 - x0, 2, hexp(c, a)) for i, c in enumerate((CLAY, SAND, MOSS))]
        if nn == 'topleft':
            out += flag(bx0 + 14, by0 + 7, 1.1, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=5, extras=extras,
                       title_fill=lambda active, by0, TT, BAND=BAND, dark=dark: ([], hexp(BAND if active else ((56, 44, 34) if dark else (150, 128, 104)))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 1
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = IRON if kind == 'close' else (MOSS if kind in ('maximize', 'restore') else SAND)
        rx, ry = (8.6, 6.8) if (hov or prs) else (8, 6.2)
        return '\n'.join([f'<ellipse cx="{cx}" cy="{cy + 0.8}" rx="{rx}" ry="{ry}" style="fill:{hx(HUMUS)};fill-opacity:{op * 0.6:.2f}"/>',
                          f'<ellipse cx="{cx}" cy="{cy}" rx="{rx - 0.6:.2f}" ry="{ry - 0.6:.2f}" style="fill:{hx(col)};fill-opacity:{op}"/>',
                          f'<ellipse cx="{cx - 2.4:.2f}" cy="{cy - 2.2:.2f}" rx="2.6" ry="1.4" style="fill:#ffffff;fill-opacity:{op * 0.4:.2f}"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF[P['key']], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (48, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A soil-dark title band with the horizons under it and a survey flag; pebble buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.loam.{P['key']}.desktop", P['name'], 'A soil survey: humus, umber and sand, a surveyor\'s ruler, the horizons and a field notebook.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(CHALK), hx(MOSS), 'Loam', 'breaking ground', 'Zilla Slab', 'blocks', letter=2, weight='Font.DemiBold', size=78))

install_widget(HERE, PKG, 'org.kde.loam.core')
write_env(ROOT, 'Loam', 'loam', VARIANTS, 'humus', 'dark=humus light=sand',
          lambda P: P['plasma'], widgets='org.kde.loam.core@120,100,440,400',
          extra={'WM_FONT': 'Zilla Slab,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
