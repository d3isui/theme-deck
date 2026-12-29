"""Verdigris — old copper gone green: art-nouveau ironwork in teal patina, polished copper edges and whiplash curls.
Teal is the rarest accent in the deck, so it leads here, with copper as its warm partner. Dark 'Patina' and light 'Celadon'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
TEAL, TEALD, TEALL, COPPER, COPPERL, COPPERD, CREAM = (52, 168, 150), (24, 112, 100), (140, 214, 196), (196, 114, 66), (232, 164, 112), (128, 66, 34), (236, 240, 230)
PATINA = dict(key='patina', label='Patina (dark)', id='VerdigrisPatina', name='Verdigris Patina', plasma='VerdigrisPatina',
    win=(20, 42, 40), view=(14, 32, 31), surf=(30, 58, 55), header=(24, 50, 47), text=(222, 236, 228), muted=(134, 170, 160),
    accent=TEALL, selbg=(30, 128, 114), seltext=(255, 255, 255), link=TEALL, visited=(214, 170, 200), pos=(130, 210, 140),
    neu=COPPERL, neg=(240, 110, 96), hover=(30, 128, 114), comp_bg=CREAM, comp_text=(14, 32, 31), icons='breeze-dark',
    solid='#1f403c', line=(10, 22, 21))
CELADON = dict(key='celadon', label='Celadon (light)', id='VerdigrisCeladon', name='Verdigris Celadon', plasma='VerdigrisCeladon',
    win=(230, 240, 234), view=(246, 250, 247), surf=(214, 230, 222), header=(222, 236, 229), text=(18, 46, 42), muted=(90, 122, 114),
    accent=TEALD, selbg=(22, 120, 106), seltext=(255, 255, 255), link=(16, 110, 120), visited=(120, 60, 110), pos=(40, 130, 60),
    neu=COPPERD, neg=(180, 50, 40), hover=(22, 120, 106), comp_bg=(20, 42, 40), comp_text=(230, 240, 234), icons='breeze',
    solid='#5e9a8f', line=COPPERD)
VARIANTS = (PATINA, CELADON)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PATINA:
        ansi = [((40, 66, 62), (110, 140, 132)), ((240, 110, 96), (250, 160, 148)), ((130, 210, 140), (180, 236, 186)), ((232, 164, 112), (246, 200, 160)),
                ((90, 160, 220), (150, 200, 240)), ((200, 140, 190), (226, 180, 216)), ((60, 196, 176), (140, 226, 210)), ((214, 226, 220), (255, 255, 255))]
    else:
        ansi = [((18, 46, 42), (90, 122, 114)), ((180, 50, 40), (206, 80, 66)), ((40, 130, 60), (60, 156, 80)), ((150, 84, 30), (176, 110, 50)),
                ((30, 90, 170), (56, 120, 196)), ((130, 60, 120), (160, 90, 150)), ((16, 120, 106), (30, 150, 132)), ((180, 196, 190), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
def whiplash(x, y, s, col, a=1.0, flip=False, sw=1.6):
    """an art-nouveau whiplash curl: a long S-curve ending in a tight spiral, drawn from (x, y) along the edge"""
    f = -1 if flip else 1
    X = lambda v: x + f * v * s
    Y = lambda v: y + v * s
    d = (f'M{X(0):.2f},{Y(0):.2f} C{X(10):.2f},{Y(-2):.2f} {X(14):.2f},{Y(8):.2f} {X(9):.2f},{Y(11):.2f} '
         f'C{X(5):.2f},{Y(13):.2f} {X(3):.2f},{Y(8):.2f} {X(6):.2f},{Y(6.5):.2f} C{X(8):.2f},{Y(5.5):.2f} {X(9.5):.2f},{Y(8):.2f} {X(8):.2f},{Y(9):.2f}')
    return [f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{sw};stroke-linecap:round"/>']
def leaf(cx, cy, r, col, a=1.0, ang=0):
    """a small pointed leaf (the terminal on the curls)"""
    c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    P_ = lambda u, v: f'{cx + u * c - v * s_:.2f},{cy + u * s_ + v * c:.2f}'
    return [f'<path d="M{P_(-r, 0)} Q{P_(0, -r * 0.7)} {P_(r, 0)} Q{P_(0, r * 0.7)} {P_(-r, 0)} Z" style="fill:{hx(col)};fill-opacity:{a}"/>']
def copper_rule(x, y, w_, a=1.0):
    """polished copper: a bright line over a darker one"""
    return [rect(x, y, w_, 1.4, hexp(COPPERL, a)), rect(x, y + 1.4, w_, 1.2, hexp(COPPERD, a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is PATINA
    L = hexp(P['line'], 1)
    CURL = TEAL if dark else TEALD
    def ex(n, x, y, w_, h_):   # popups and widgets: copper along the top, a whiplash curl with a leaf in each top corner
        out = []
        if n == 'top': out += copper_rule(x, y + 6, w_)
        if n == 'topleft': out += copper_rule(x + 22, y + 6, w_ - 22) + whiplash(x + 6, y + 8, 1.1, CURL) + leaf(x + 20, y + 7.5, 3.2, COPPER, 1, -10)
        if n == 'topright': out += copper_rule(x, y + 6, w_ - 22) + whiplash(x + w_ - 6, y + 8, 1.1, CURL, flip=True) + leaf(x + w_ - 20, y + 7.5, 3.2, COPPER, 1, 10)
        if n == 'bottom': out += [rect(x, y + h_ - 7, w_, 1, hexp(CURL, 0.6))]
        if n == 'bottomleft': out += [rect(x + 10, y + h_ - 7, w_ - 10, 1, hexp(CURL, 0.6))] + leaf(x + 8, y + h_ - 7, 2.4, CURL, 0.8)
        if n == 'bottomright': out += [rect(x, y + h_ - 7, w_ - 10, 1, hexp(CURL, 0.6))] + leaf(x + w_ - 8, y + h_ - 7, 2.4, CURL, 0.8)
        return out
    def panel_ex(n, x, y, w_, h_):   # a copper rule along the top edge and a copper leaf in each end cap
        if n == 'top': return copper_rule(x, y + 2, w_)
        if n == 'topleft': return copper_rule(x + 8, y + 2, w_ - 8) + leaf(x + 8, y + h_ - 3, 2.6, COPPER, 1, -35)
        if n == 'topright': return copper_rule(x, y + 2, w_ - 8) + leaf(x + w_ - 8, y + h_ - 3, 2.6, COPPER, 1, 35)
        return []
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.97), line=L, lw=1.4, margins=m, extra=ex,
                               shadow=(16, r, 0.55 if dark else 0.22, 5, (6, 30, 28)))
    return dict(
        dialog=box(8, 24, (22, 24, 22, 22)),
        header=dict(header=dict(borders=(16, 18, 16, 3), C=24, r=(8, 8, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.4, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else ([rect(x, y + h_ - 2, w_, 1, hexp(COPPER, 0.8))] if n.startswith('bottom') else []),
                                margins=(18, 22, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), C=24, r=(0, 0, 8, 8), fill=cls('Background', 0.96), line=L, lw=1.4, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, hexp(COPPER, 0.8))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        # the bar stays calm: a copper rule along its top edge and a small leaf in each end cap, nothing behind the icons
        panel=dict(borders=(16, 8, 16, 8), r=8, fill=cls('Background', 0.95), line=L, lw=1.4, margins=(16, 4, 16, 4),
                   extra=panel_ex,
                   shadow=(12, 8, 0.5 if dark else 0.2, 3, (6, 30, 28))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7),
                     extra=lambda n, x, y, w_, h_: [rect(x, y + 2, w_, 1, hexp(COPPER, 0.9))] if n == 'top' else []),
        widget=box(10, 26, (26, 28, 26, 24)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=5, fill=cls('Highlight', 0.18)), focus=dict(r=5, line=hexp(COPPER), lw=1.4),
                      selected=dict(r=5, fill=cls('Highlight', 0.5)), **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.6))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app sits on a patina wash with a copper bar beneath
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=6, fill=hexp(TEAL, 0.28 if dark else 0.22), line=hexp(TEAL if dark else TEALD, 0.8), lw=1.2, extra=pill_extra(side, hexp(COPPER), 3, 4)),
            'hover': dict(borders=task_borders(side, 10, 10), r=6, fill=hexp(TEAL, 0.14)),
            'attention': dict(borders=task_borders(side, 10, 10), r=6, fill=hexp(COPPER, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(TEAL if dark else TEALD, 0.7), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Teal patina with copper rules and art-nouveau whiplash curls.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: patina title band, copper rule, a whiplash and leaf; copper medallion buttons
TITLE_ON = {'patina': (222, 236, 228), 'celadon': (236, 244, 240)}
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is PATINA
    TT = 36
    BAND = (22, 78, 72) if dark else (40, 120, 108)
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 44, TRW=24 + 14, BH=32 + 2 + 12, rtop=9,
             shadow=(22, 0.55 if dark else 0.26, 0.08, 6, (6, 30, 28)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (9 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (9 if nn == 'topright' and not mx_ else 0)
            out += copper_rule(x0, by0 + TT - 3, x1 - x0, a)
        if nn == 'topleft':
            out += whiplash(bx0 + 11, by0 + 11, 1.25, TEALL, a, sw=1.8) + leaf(bx0 + 31, by0 + 10, 3.6, COPPERL, a, -15)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=9, extras=extras,
                       title_fill=lambda active, by0, TT, BAND=BAND: ([], hexp(BAND if active else ((40, 62, 59) if dark else (150, 176, 168)))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 1
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        core = (226, 96, 76) if kind == 'close' else (TEALL if kind in ('maximize', 'restore') else (236, 220, 170))
        r = 8.6 if (hov or prs) else 7.8
        return '\n'.join([f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(COPPERD)};fill-opacity:{op}"/>',
                          f'<circle cx="{cx}" cy="{cy}" r="{r - 1.4:.2f}" style="fill:{hx(COPPER)};fill-opacity:{op}"/>',
                          f'<circle cx="{cx}" cy="{cy}" r="{r * 0.5:.2f}" style="fill:{hx(core)};fill-opacity:{op}"/>',
                          f'<circle cx="{cx - r * 0.38:.2f}" cy="{cy - r * 0.42:.2f}" r="{r * 0.2:.2f}" style="fill:#ffffff;fill-opacity:{op * 0.7:.2f}"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON[P['key']], (150, 176, 168) if dark else (60, 96, 90), 'Center'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A patina title band with a copper rule, a whiplash curl and a leaf; copper medallion buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.verdigris.{P['key']}.desktop", P['name'], 'Old copper gone green: teal patina, polished copper rules and art-nouveau curls.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(CREAM if P is PATINA else (14, 36, 33)), hx(COPPER), 'Verdigris', 'the copper turns', 'Federant', 'bar', letter=3, size=72))

install_widget(HERE, PKG, 'org.kde.verdigris.patina')
write_env(ROOT, 'Verdigris', 'verdigris', VARIANTS, 'patina', 'dark=patina light=celadon',
          lambda P: P['plasma'], widgets='org.kde.verdigris.patina@120,100,440,360',
          extra={'WM_FONT': 'Federant,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
