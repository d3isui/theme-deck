"""Trenchcoat — a 60s cartoon spy caper: a purple fedora with a black band, a crisp white trench coat with the collar
up, a red fez with a swinging yellow tassel, flat sunny colours and files stamped for your eyes only.
Dark 'Fedora' and light 'Trench'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
HAT, BAND, COAT, FEZ, TASSEL, FUR, INKC = (120, 50, 100), (20, 16, 20), (250, 250, 246), (204, 30, 30), (246, 214, 60), (230, 150, 50), (16, 14, 16)
FEDORA = dict(key='fedora', label='Fedora (dark)', id='TrenchcoatFedora', name='Trenchcoat Fedora', plasma='TrenchcoatFedora',
    win=(34, 18, 32), view=(22, 10, 20), surf=(52, 30, 50), header=(44, 24, 42), text=(250, 244, 240), muted=(196, 166, 186),
    accent=TASSEL, selbg=(150, 66, 126), seltext=(255, 255, 255), link=(250, 190, 110), visited=(210, 170, 230), pos=(140, 210, 110),
    neu=TASSEL, neg=(250, 80, 70), hover=(150, 66, 126), comp_bg=COAT, comp_text=INKC, icons='breeze-dark',
    solid='#2a1428', line=(150, 90, 136))
TRENCH = dict(key='trench', label='Trench (light)', id='TrenchcoatTrench', name='Trenchcoat Trench', plasma='TrenchcoatTrench',
    win=COAT, view=(255, 255, 252), surf=(240, 236, 226), header=(246, 242, 234), text=INKC, muted=(100, 84, 96),
    accent=HAT, selbg=HAT, seltext=(255, 255, 255), link=(160, 30, 30), visited=(90, 50, 110), pos=(50, 120, 30),
    neu=(180, 120, 0), neg=FEZ, hover=HAT, comp_bg=(34, 18, 32), comp_text=(250, 244, 240), icons='breeze',
    solid='#e6963a', line=INKC)
VARIANTS = (FEDORA, TRENCH)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is FEDORA:
        ansi = [((66, 46, 64), (136, 116, 134)), ((250, 90, 80), (255, 150, 140)), ((140, 210, 110), (184, 232, 160)), ((246, 214, 60), (250, 232, 150)),
                ((110, 150, 230), (166, 196, 246)), ((200, 110, 180), (226, 166, 214)), ((90, 200, 190), (156, 230, 222)), ((228, 220, 224), (255, 255, 255))]
    else:
        ansi = [((16, 14, 16), (100, 84, 96)), ((190, 30, 30), (216, 60, 56)), ((50, 120, 30), (70, 146, 50)), ((170, 110, 0), (200, 140, 10)),
                ((40, 70, 170), (66, 96, 200)), ((120, 50, 100), (150, 80, 130)), ((10, 110, 120), (30, 136, 146)), ((196, 188, 190), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def fedora(cx, cy, s, a=1.0):
    """a fedora: wide brim, pinched crown, black band"""
    return [path(f'M{cx - 10 * s},{cy} Q{cx},{cy - 2.4 * s} {cx + 10 * s},{cy} Q{cx},{cy + 1.6 * s} {cx - 10 * s},{cy} Z', hexp(HAT, a)),
            path(f'M{cx - 6 * s},{cy - 0.6 * s} L{cx - 5.4 * s},{cy - 7 * s} L{cx - 1.5 * s},{cy - 8 * s} L{cx},{cy - 6.5 * s} L{cx + 1.5 * s},{cy - 8 * s} L{cx + 5.4 * s},{cy - 7 * s} L{cx + 6 * s},{cy - 0.6 * s} Z', hexp(HAT, a)),
            rect(cx - 5.9 * s, cy - 3 * s, 11.8 * s, 2 * s, hexp(BAND, a))]
def fez(cx, cy, s, a=1.0):
    """a red fez with a tassel on a cord"""
    return [path(f'M{cx - 4 * s},{cy} L{cx - 3 * s},{cy - 6 * s} L{cx + 3 * s},{cy - 6 * s} L{cx + 4 * s},{cy} Z', hexp(FEZ, a)),
            f'<path d="M{cx},{cy - 6 * s} Q{cx + 4 * s},{cy - 7 * s} {cx + 5 * s},{cy - 2 * s}" style="fill:none;stroke:{hx(INKC)};stroke-opacity:{a};stroke-width:{0.5 * s:.2f}"/>',
            path(f'M{cx + 4.2 * s},{cy - 2.4 * s} L{cx + 5.8 * s},{cy - 2.4 * s} L{cx + 6.4 * s},{cy + 1.2 * s} L{cx + 3.6 * s},{cy + 1.2 * s} Z', hexp(TASSEL, a))]
def stamp(x, y, w_, h, a=1.0):
    """a rubber 'classified' stamp box (blank bars, no words)"""
    return [f'<rect x="{x}" y="{y}" width="{w_}" height="{h}" rx="1.5" transform="rotate(-6 {x + w_ / 2} {y + h / 2})" style="fill:none;stroke:{hx(FEZ)};stroke-opacity:{0.8 * a};stroke-width:1.6"/>',
            f'<rect x="{x + 3}" y="{y + h / 2 - 1.2}" width="{w_ - 6}" height="2.4" transform="rotate(-6 {x + w_ / 2} {y + h / 2})" style="fill:{hx(FEZ)};fill-opacity:{0.8 * a}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is FEDORA
    L = hexp(INKC if not dark else (8, 4, 8), 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += [rect(x, y + 4, w_, 3, hexp(BAND, 0.9)), rect(x, y + 7, w_, 2, hexp(HAT, 0.9))]
        if n == 'topleft': out += [rect(x + 6, y + 4, w_ - 6, 3, hexp(BAND, 0.9)), rect(x + 6, y + 7, w_ - 6, 2, hexp(HAT, 0.9))]
        if n == 'topright': out += [rect(x, y + 4, w_ - 6, 3, hexp(BAND, 0.9)), rect(x, y + 7, w_ - 6, 2, hexp(HAT, 0.9))]
        if n == 'bottomright': out += stamp(x + w_ - 20, y + h_ - 16, 14, 8)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m, extra=ex,
                               shadow=(14, r, 0.55 if dark else 0.24, 5, (40, 10, 30)))
    return dict(
        dialog=box(6, 20, (22, 24, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(6, 6, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(FEZ))] if n.startswith('bottom') else []), margins=(18, 20, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 6, 6), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(FEZ))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), r=5, fill=cls('Background', 0.96), line=L, lw=1.5, margins=(14, 4, 14, 4),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 2, hexp(HAT, 0.8))] if n == 'top' else [], shadow=(10, 5, 0.5 if dark else 0.2, 2, (40, 10, 30))),
        tooltip=dict(borders=(10, 10, 10, 10), r=4, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(6, 22, (26, 28, 26, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=3, fill=cls('Highlight', 0.18)), focus=dict(r=3, line=hexp(TASSEL), lw=1.5),
                      selected=dict(r=3, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app wears the hatband
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(HAT, 0.45 if dark else 0.25), extra=pill_extra(side, hexp(TASSEL), 3, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(HAT, 0.22 if dark else 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(FEZ, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(FUR, 0.8), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'A hatband across the top and a red classified stamp.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is FEDORA
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 12, BH=32 + 2 + 12, rtop=6,
             shadow=(22, 0.6 if dark else 0.26, 0.08, 6, (40, 10, 30)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 6, bw, 3, hexp(BAND, a)), rect(bx0, by0 + TT - 3, bw, 3, hexp(HAT, a))]
        if nn == 'topleft':
            out += fedora(bx0 + 24, by0 + 22, 1.6, a) + fez(bx0 + 50, by0 + 24, 1.6, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(INKC if not dark else (8, 4, 8), 1 if act else 0.4), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # spy lenses: round dark glasses that flash a white glint when you point at them
        col = FEZ if kind == 'close' else (HAT if not dark else (200, 120, 180))
        out = [f'<circle cx="{cx}" cy="{cy}" r="7" style="fill:{hx(INKC)};fill-opacity:{op};stroke:{hx(col)};stroke-opacity:{op};stroke-width:2.2"/>']
        if hov or prs: out += [f'<path d="M{cx - 4},{cy - 1} L{cx - 1},{cy - 4} M{cx - 2},{cy + 2} L{cx + 3},{cy - 3}" style="stroke:#ffffff;stroke-width:1.8;stroke-linecap:round"/>',
                               f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:none;stroke:{hx(TASSEL)};stroke-width:1.2"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (64, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A fedora and a fez by the title over a hatband; spy-lens buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.trenchcoat.{P['key']}.desktop", P['name'], 'A purple fedora, a white trench coat, a red fez and classified files.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(COAT), hx(TASSEL), 'Trenchcoat', 'this message will self-assemble', 'Boogaloo', 'bar', letter=2, size=84))

install_widget(HERE, PKG, 'org.kde.trenchcoat.dossier')
write_env(ROOT, 'Trenchcoat', 'trenchcoat', VARIANTS, 'fedora', 'dark=fedora light=trench',
          lambda P: P['plasma'], widgets='org.kde.trenchcoat.dossier@120,100,460,440',
          extra={'WM_FONT': 'Boogaloo,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
