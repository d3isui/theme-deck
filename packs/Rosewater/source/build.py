"""Rosewater — a 1920s bathhouse: dusty-rose terrazzo, a trim of little mint tiles, brass hairlines and steam.
Pink is one of the rarest colours in the deck, and almost no desktop is pink at all; this one is soft and grown-up.
Light 'Bath' and dark 'Night Swim'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ROSE, ROSED, BLUSH, MINT, MINTD, BRASS, BRASSL = (204, 124, 140), (150, 72, 90), (240, 214, 214), (126, 190, 170), (60, 130, 112), (184, 150, 90), (222, 196, 140)
BATH = dict(key='bath', label='Bath (light)', id='RosewaterBath', name='Rosewater Bath', plasma='RosewaterBath',
    win=(247, 238, 236), view=(252, 248, 247), surf=(238, 224, 222), header=(243, 232, 230), text=(66, 40, 46), muted=(146, 114, 120),
    accent=(186, 94, 114), selbg=(236, 168, 184), seltext=(58, 28, 36), link=(40, 116, 100), visited=(150, 70, 110), pos=(50, 130, 90),
    neu=(156, 116, 36), neg=(190, 50, 60), hover=(236, 168, 184), comp_bg=(66, 40, 46), comp_text=(247, 238, 236), icons='breeze',
    solid='#bc8892', line=(170, 120, 128))
NIGHT = dict(key='nightswim', label='Night Swim (dark)', id='RosewaterNightSwim', name='Rosewater Night Swim', plasma='RosewaterNightSwim',
    win=(46, 32, 36), view=(36, 24, 28), surf=(62, 44, 50), header=(54, 38, 43), text=(246, 228, 230), muted=(180, 150, 156),
    accent=(234, 156, 172), selbg=(228, 150, 168), seltext=(40, 18, 24), link=(140, 210, 190), visited=(230, 170, 200), pos=(140, 210, 170),
    neu=BRASSL, neg=(240, 112, 122), hover=(228, 150, 168), comp_bg=(246, 228, 230), comp_text=(36, 24, 28), icons='breeze-dark',
    solid='#4a2a33', line=(18, 10, 12))
VARIANTS = (BATH, NIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((72, 54, 60), (136, 116, 122)), ((240, 112, 122), (250, 160, 168)), ((140, 210, 170), (186, 234, 206)), ((222, 196, 140), (240, 222, 180)),
                ((130, 170, 230), (176, 204, 246)), ((234, 156, 172), (246, 198, 210)), ((126, 196, 186), (176, 228, 220)), ((230, 214, 216), (255, 255, 255))]
    else:
        ansi = [((66, 40, 46), (146, 114, 120)), ((190, 50, 60), (214, 86, 94)), ((50, 130, 90), (70, 156, 110)), ((156, 116, 36), (182, 142, 60)),
                ((50, 90, 170), (80, 120, 196)), ((176, 80, 120), (200, 110, 146)), ((30, 120, 110), (50, 146, 136)), ((200, 186, 188), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
TP = 8   # the tile trim repeats every 8 px (three to a 24 px tile)
def tiles(x, y, w_, col, a=1.0, s=5.5):
    """a row of little square tiles with grout between them"""
    out, k = [], x
    while k + s <= x + w_ + 0.01:
        out.append(rect(k + 1, y, s, s, hexp(col, a))); k += TP
    return out
def brass(x, y, w_, a=1.0, double=True):
    out = [rect(x, y, w_, 1, hexp(BRASS, a))]
    if double: out.append(rect(x, y + 3, w_, 1, hexp(BRASS, a * 0.7)))
    return out
CHIPS = [(6, 7, 2.2, MINT), (13, 4, 1.4, BRASS), (11, 12, 1.8, ROSED), (4, 14, 1.2, BRASS), (17, 10, 1.3, MINTD)]
def chips(x, y, a=1.0, flip=False):
    """a scatter of terrazzo chips (kept to the corners, never behind text)"""
    return [f'<circle cx="{x + (-cx if flip else cx):.2f}" cy="{y + cy:.2f}" r="{r}" style="fill:{hx(c)};fill-opacity:{a}"/>' for cx, cy, r, c in CHIPS]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is NIGHT
    L = hexp(P['line'], 1)
    TILE = MINT if dark else MINTD
    def ex(n, x, y, w_, h_):   # popups: brass double hairline at the top, terrazzo chips in two corners, mint tile trim at the bottom
        out = []
        if n == 'top': out += brass(x, y + 7, w_)
        if n == 'topleft': out += brass(x + 10, y + 7, w_ - 10) + chips(x + 2, y + 10)
        if n == 'topright': out += brass(x, y + 7, w_ - 10)
        if n == 'bottom': out += tiles(x, y + h_ - 11, w_, TILE, 0.85)
        if n == 'bottomleft': out += tiles(x + 8, y + h_ - 11, w_ - 8, TILE, 0.85)
        if n == 'bottomright': out += tiles(x, y + h_ - 11, w_ - 8, TILE, 0.85) + chips(x + w_ - 2, y - 2, 0.9, flip=True)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.98), line=L, lw=1.2, margins=m, extra=ex,
                               shadow=(16, r, 0.5 if dark else 0.18, 5, (90, 40, 50)))
    def panel_ex(n, x, y, w_, h_):   # just a brass hairline along the top: nothing behind the icons
        if n == 'top': return brass(x, y + 3, w_, double=False)
        if n == 'topleft': return brass(x + 10, y + 3, w_ - 10, double=False)
        if n == 'topright': return brass(x, y + 3, w_ - 10, double=False)
        return []
    return dict(
        dialog=box(12, 24, (22, 24, 22, 24)),
        header=dict(header=dict(borders=(16, 18, 16, 3), C=24, r=(12, 12, 0, 0), fill=cls('Background', 0.97), line=L, lw=1.2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else ([rect(x, y + h_ - 2, w_, 1, hexp(BRASS, 0.8))] if n.startswith('bottom') else []),
                                margins=(18, 22, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=24, r=(0, 0, 12, 12), fill=cls('Background', 0.97), line=L, lw=1.2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: (tiles(x + (8 if n == 'bottomleft' else 0), y + h_ - 10, w_ - (8 if n != 'bottom' else 0), TILE, 0.85) if n.startswith('bottom')
                                                               else ([rect(x, y, w_, 1, hexp(BRASS, 0.8))] if n.startswith('top') else [])), margins=(18, 14, 18, 20))),
        panel=dict(borders=(16, 8, 16, 8), C=24, r=14, fill=cls('Background', 0.96), line=L, lw=1.2, margins=(16, 4, 16, 4), extra=panel_ex,
                   shadow=(12, 14, 0.45 if dark else 0.16, 3, (90, 40, 50))),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.98), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(14, 26, (26, 28, 26, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.14)), focus=dict(r=6, line=hexp(BRASS), lw=1.4),
                      selected=dict(r=6, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app sits on a blush tile with a brass rule beneath
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=8, fill=hexp(ROSE, 0.26 if dark else 0.24), line=hexp(BRASS, 0.9), lw=1.2, extra=pill_extra(side, hexp(BRASS), 3, 4)),
            'hover': dict(borders=task_borders(side, 10, 10), r=8, fill=hexp(ROSE, 0.14)),
            'attention': dict(borders=task_borders(side, 10, 10), r=8, fill=hexp(MINT, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(TILE, 0.8), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Dusty-rose terrazzo with brass hairlines and a trim of mint tiles.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a blush title band with a mint tile trim, terrazzo chips by the corner; round tile buttons
TITLE_ON = {'bath': (66, 40, 46), 'nightswim': (248, 230, 232)}
TITLE_OFF = {'bath': (130, 100, 106), 'nightswim': (176, 146, 152)}
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NIGHT
    TT = 36
    BAND = (92, 54, 64) if dark else (232, 196, 198)
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 14, BH=32 + 2 + 12, rtop=12,
             shadow=(22, 0.5 if dark else 0.22, 0.08, 6, (90, 40, 50)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            r0 = bx0 + (12 if nn == 'topleft' and not mx_ else 0)    # the brass line stops short of the rounded corners
            x1 = bx0 + bw - (12 if nn == 'topright' and not mx_ else 0)
            t0 = bx0 + (16 if nn == 'topleft' and not mx_ else 0)    # tiles start on the title bar's 8 px grid
            out += tiles(t0, by0 + TT - 8, x1 - t0, MINT if dark else MINTD, a * 0.9, s=4.5) + [rect(r0, by0 + TT - 2, x1 - r0, 1, hexp(BRASS, a))]
        if nn == 'topleft':
            out += chips(bx0 + 14, by0 + 6, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT, BAND=BAND, dark=dark: ([], hexp(BAND if active else ((64, 46, 52) if dark else (240, 226, 226)))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 1
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = ROSED if kind == 'close' else (MINT if kind in ('maximize', 'restore') else BRASSL)
        r = 7.6 if (hov or prs) else 7
        return '\n'.join([f'<circle cx="{cx}" cy="{cy}" r="{r + 1.2:.2f}" style="fill:{hx(BRASS)};fill-opacity:{op}"/>',
                          f'<circle cx="{cx}" cy="{cy}" r="{r:.2f}" style="fill:{hx(col)};fill-opacity:{op}"/>',
                          f'<circle cx="{cx - 2.4:.2f}" cy="{cy - 1.4:.2f}" r="1.1" style="fill:#ffffff;fill-opacity:{op * 0.7:.2f}"/>',
                          f'<circle cx="{cx + 2.2:.2f}" cy="{cy + 2.2:.2f}" r="0.9" style="fill:{hx(BRASS)};fill-opacity:{op}"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON[P['key']], TITLE_OFF[P['key']], 'Center'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (48, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A blush title band with a mint tile trim, a brass hairline and terrazzo chips; round tile buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.rosewater.{P['key']}.desktop", P['name'], 'A 1920s bathhouse: dusty-rose terrazzo, mint tiles, brass hairlines and steam.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx((250, 240, 240) if P is BATH else (246, 228, 230)), hx(MINT), 'ROSEWATER', 'the baths are open', 'Josefin Sans', 'bar', letter=10, weight='Font.Light', size=60))

install_widget(HERE, PKG, 'org.kde.rosewater.baths')
write_env(ROOT, 'Rosewater', 'rosewater', VARIANTS, 'bath', 'light=bath dark=nightswim',
          lambda P: P['plasma'], widgets='org.kde.rosewater.baths@120,100,440,380',
          extra={'WM_FONT': 'Josefin Sans,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
