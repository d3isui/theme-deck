"""Jewelbox — a glamorous cartoon jewel thief's calling card: hot-pink halftone dots, velvet purple, cream and
orange, purple-lensed sunglasses, sparkles and cut gems. Light 'Pink' and dark 'Vault'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
HOT, DOTP, VELV, PLUM, CREAM, ORNG, GEMT, INKC = (240, 70, 150), (250, 130, 180), (140, 80, 200), (70, 46, 120), (252, 236, 212), (240, 140, 70), (60, 200, 180), (30, 20, 40)
PINK = dict(key='pink', label='Pink (light)', id='JewelboxPink', name='Jewelbox Pink', plasma='JewelboxPink',
    win=(255, 244, 236), view=(255, 250, 246), surf=(252, 226, 226), header=(255, 234, 232), text=INKC, muted=(120, 84, 110),
    accent=(210, 40, 120), selbg=VELV, seltext=(255, 255, 255), link=(150, 40, 170), visited=(110, 60, 150), pos=(30, 140, 110),
    neu=(190, 120, 0), neg=(210, 30, 60), hover=VELV, comp_bg=(46, 28, 70), comp_text=CREAM, icons='breeze',
    solid='#f04696', line=PLUM)
VAULT = dict(key='vault', label='Vault (dark)', id='JewelboxVault', name='Jewelbox Vault', plasma='JewelboxVault',
    win=(34, 22, 50), view=(22, 14, 34), surf=(52, 36, 76), header=(44, 30, 64), text=(252, 240, 246), muted=(200, 170, 210),
    accent=HOT, selbg=VELV, seltext=(255, 255, 255), link=(250, 160, 200), visited=(210, 180, 250), pos=GEMT,
    neu=ORNG, neg=(255, 80, 110), hover=VELV, comp_bg=CREAM, comp_text=INKC, icons='breeze-dark',
    solid='#22163a', line=(170, 110, 220))
VARIANTS = (PINK, VAULT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is VAULT:
        ansi = [((66, 50, 90), (136, 120, 160)), ((255, 90, 130), (255, 150, 180)), ((60, 210, 180), (140, 236, 214)), ((250, 180, 90), (252, 214, 150)),
                ((120, 140, 250), (176, 190, 255)), ((240, 90, 170), (250, 160, 210)), ((80, 210, 220), (156, 236, 242)), ((230, 220, 236), (255, 255, 255))]
    else:
        ansi = [((30, 20, 40), (120, 84, 110)), ((210, 30, 60), (230, 70, 96)), ((30, 140, 110), (50, 166, 130)), ((180, 110, 0), (206, 140, 20)),
                ((60, 60, 190), (90, 90, 216)), ((190, 40, 130), (216, 80, 160)), ((10, 130, 140), (30, 156, 166)), ((200, 186, 196), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

DP = 12
def halftone(col, a):
    """a pink halftone dot screen across the middle, one dot per 12 px, offset every other row"""
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [f'<circle cx="{x + 3}" cy="{y + 3}" r="1.7" style="fill:{hx(col)};fill-opacity:{a}"/>', f'<circle cx="{x + 9}" cy="{y + 9}" r="1.7" style="fill:{hx(col)};fill-opacity:{a}"/>']
    return ex
def sparkle(cx, cy, r, col=(255, 255, 255), a=1.0):
    return path(f'M{cx},{cy - r} Q{cx + r * 0.15},{cy - r * 0.15} {cx + r},{cy} Q{cx + r * 0.15},{cy + r * 0.15} {cx},{cy + r} Q{cx - r * 0.15},{cy + r * 0.15} {cx - r},{cy} Q{cx - r * 0.15},{cy - r * 0.15} {cx},{cy - r} Z', hexp(col, a))
def gem(cx, cy, r, col, a=1.0, ink=INKC):
    """a brilliant-cut gem: crown and pavilion facets"""
    top, mid = cy - r * 0.55, cy - r * 0.1
    light = tuple(min(255, c + 70) for c in col); dark = tuple(int(c * 0.6) for c in col)
    return [path(f'M{cx - r * 0.55},{top} L{cx + r * 0.55},{top} L{cx + r},{mid} L{cx},{cy + r} L{cx - r},{mid} Z', hexp(col, a)),
            path(f'M{cx - r * 0.55},{top} L{cx + r * 0.55},{top} L{cx + r},{mid} L{cx - r},{mid} Z', hexp(light, a)),
            path(f'M{cx},{mid} L{cx + r},{mid} L{cx},{cy + r} Z', hexp(dark, a)),
            f'<path d="M{cx - r * 0.55},{top} L{cx + r * 0.55},{top} L{cx + r},{mid} L{cx},{cy + r} L{cx - r},{mid} Z" style="fill:none;stroke:{hx(ink)};stroke-opacity:{a};stroke-width:1.1;stroke-linejoin:round"/>']
def shades(x, y, s, a=1.0):
    """purple-lensed sunglasses with a gold frame"""
    lens = lambda lx: f'M{lx},{y} L{lx + 8 * s},{y} Q{lx + 8.4 * s},{y + 5 * s} {lx + 5 * s},{y + 6 * s} L{lx + 2 * s},{y + 6 * s} Q{lx - 0.4 * s},{y + 4 * s} {lx},{y} Z'
    return [path(lens(x), hexp(PLUM, a)), path(lens(x + 10 * s), hexp(PLUM, a)),
            f'<path d="{lens(x)} {lens(x + 10 * s)} M{x + 8 * s},{y + 1 * s} L{x + 10 * s},{y + 1 * s}" style="fill:none;stroke:{hx(ORNG)};stroke-opacity:{a};stroke-width:{0.8 * s:.2f}"/>',
            path(f'M{x + 1.5 * s},{y + 1 * s} L{x + 3.5 * s},{y + 1 * s} L{x + 2 * s},{y + 4 * s} Z', hexp((255, 255, 255), 0.7 * a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is VAULT
    L = hexp(P['line'], 0.95)
    HT = halftone(DOTP if not dark else HOT, 0.28 if not dark else 0.14)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out.append(rect(x, y + 3, w_, 3, hexp(HOT)))
        if n == 'topleft': out.append(rect(x + 8, y + 3, w_ - 8, 3, hexp(HOT)))
        if n == 'topright': out += [rect(x, y + 3, w_ - 8, 3, hexp(HOT))] + gem(x + w_ - 12, y + 14, 5, GEMT)
        if n == 'bottomleft': out.append(sparkle(x + 12, y + h_ - 12, 5, HOT if not dark else (255, 220, 240)))
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=DP, tile_center=True, r=r, fill=cls('Background', 0.97), line=L, lw=2.5, margins=m,
                               extra=chain(HT, ex), shadow=(18, r, 0.55 if dark else 0.22, 4, (120, 0, 80)))
    return dict(
        dialog=box(12, 22, (24, 24, 24, 24)),
        header=dict(header=dict(borders=(18, 18, 18, 3), r=(12, 12, 0, 0), fill=cls('Background', 0.96), line=L, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(VELV))] if n.startswith('bottom') else []), margins=(20, 20, 20, 14)),
                    footer=dict(borders=(18, 3, 18, 18), r=(0, 0, 12, 12), fill=cls('Background', 0.96), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 3, hexp(VELV))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(20, 14, 20, 20))),
        panel=dict(borders=(18, 12, 18, 12), C=DP, tile_center=True, r=16, fill=cls('Background', 0.96), line=L, lw=2, margins=(16, 5, 16, 5),
                   extra=HT, shadow=(14, 16, 0.5 if dark else 0.2, 3, (120, 0, 80))),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(14, 24, (28, 28, 28, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.18)), focus=dict(r=6, line=hexp(HOT), lw=1.5),
                      selected=dict(r=6, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app glints hot pink
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(HOT, 0.28), line=hexp(VELV), lw=1.5, extra=pill_extra(side, hexp(ORNG), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(HOT, 0.14)),
            'attention': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(GEMT, 0.45)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(VELV, 0.7), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Pink halftone dots, a hot-pink trim, a cut gem and a sparkle.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is VAULT
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 52, TRW=24 + 14, BH=32 + 2 + 12, rtop=12,
             shadow=(22, 0.55 if dark else 0.22, 0.14 if dark else 0.08, 4, HOT if dark else (120, 0, 80)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (12 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (12 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 4, x1 - x0, 2, hexp(HOT, a)), rect(x0, by0 + TT - 2, x1 - x0, 2, hexp(VELV, a))]
        if nn == 'topleft':
            out += shades(bx0 + 14, by0 + 12, 1.6, a) + [sparkle(bx0 + 50, by0 + 10, 5, ORNG if not dark else (255, 230, 240), a)]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.95 if act else 0.35), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = HOT if kind == 'close' else (VELV if kind in ('maximize', 'restore') else GEMT)
        out = gem(cx, cy, 7.5 if (hov or prs) else 6.5, col, op, P['line'] if dark else INKC)
        if hov or prs: out.append(sparkle(cx + 6, cy - 6, 3.5))
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (64, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Purple-lensed sunglasses and a sparkle by the title; cut-gem buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.jewelbox.{P['key']}.desktop", P['name'], 'Hot-pink halftone, velvet purple, sunglasses and cut gems.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(CREAM), hx(ORNG), 'JEWELBOX', 'helping yourself to the shiny things', 'Righteous', 'bar', letter=6, size=64))

install_widget(HERE, PKG, 'org.kde.jewelbox.safe')
write_env(ROOT, 'Jewelbox', 'jewelbox', VARIANTS, 'pink', 'light=pink dark=vault',
          lambda P: P['plasma'], widgets='org.kde.jewelbox.safe@120,100,460,440',
          extra={'WM_FONT': 'Righteous,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
