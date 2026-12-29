"""Buttertoast — a lovable lunk's Saturday: an olive-drab track jacket with twin white stripes, a red-and-white rugby
shirt, faded periwinkle denim, a stack of buttered toast and a late-night monster-movie double feature.
Dark 'Jacket' and light 'Rugby'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
OLIVE, OLIVED, RED, WHITE, DENIM, BUTTER, TOAST, CRUST, INK = (128, 142, 32), (92, 104, 22), (222, 38, 40), (252, 250, 244), (156, 160, 216), (252, 224, 104), (232, 182, 104), (160, 96, 44), (26, 20, 14)
JACKET = dict(key='jacket', label='Jacket (dark)', id='ButtertoastJacket', name='Buttertoast Jacket', plasma='ButtertoastJacket',
    win=(44, 50, 20), view=(32, 36, 14), surf=(60, 68, 28), header=(54, 62, 24), text=(248, 244, 224), muted=(186, 188, 150),
    accent=BUTTER, selbg=(150, 166, 38), seltext=INK, link=(176, 180, 244), visited=(222, 172, 232), pos=(172, 222, 80),
    neu=BUTTER, neg=(250, 92, 80), hover=(150, 166, 38), comp_bg=WHITE, comp_text=INK, icons='breeze-dark',
    solid='#56631a', line=(18, 20, 6))
RUGBY = dict(key='rugby', label='Rugby (light)', id='ButtertoastRugby', name='Buttertoast Rugby', plasma='ButtertoastRugby',
    win=(252, 250, 244), view=(255, 255, 252), surf=(240, 236, 222), header=(246, 242, 230), text=(30, 26, 20), muted=(112, 106, 90),
    accent=(196, 30, 36), selbg=(108, 124, 20), seltext=(255, 255, 255), link=(70, 76, 184), visited=(130, 60, 150), pos=(70, 130, 20),
    neu=(190, 140, 0), neg=(196, 30, 36), hover=(108, 124, 20), comp_bg=(44, 50, 20), comp_text=(248, 244, 224), icons='breeze',
    solid='#9ea0d8', line=INK)
VARIANTS = (JACKET, RUGBY)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is JACKET:
        ansi = [((70, 76, 40), (140, 146, 110)), ((250, 92, 80), (255, 150, 140)), ((172, 222, 80), (206, 240, 140)), ((252, 224, 104), (255, 238, 170)),
                ((156, 160, 216), (196, 200, 244)), ((222, 150, 220), (240, 196, 240)), ((120, 210, 190), (170, 236, 220)), ((232, 228, 206), (255, 255, 255))]
    else:
        ansi = [((30, 26, 20), (112, 106, 90)), ((196, 30, 36), (222, 70, 70)), ((80, 120, 10), (108, 150, 30)), ((176, 120, 0), (200, 150, 20)),
                ((70, 76, 184), (100, 106, 210)), ((130, 60, 150), (160, 90, 180)), ((0, 128, 120), (20, 156, 146)), ((196, 190, 176), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def rugby(x, y, w_, n, band, a=1.0, white=WHITE):
    """horizontal rugby hoops, red first"""
    return [rect(x, y + i * band, w_, band, hexp(RED if i % 2 == 0 else white, a)) for i in range(n)]
def toast(x, y, s, a=1.0, butter=True):
    """a slice of toast with a domed top, a darker crust and a pat of butter"""
    def sl(i):
        return (f'M{x + (1 + i) * s:.2f},{y + (14 - i) * s:.2f} L{x + (1 + i) * s:.2f},{y + 5 * s:.2f} Q{x + (-1 + 2 * i) * s:.2f},{y + (1 + i) * s:.2f} {x + 3.5 * s:.2f},{y + i * s:.2f} '
                f'Q{x + 7 * s:.2f},{y + (-1 + 2 * i) * s:.2f} {x + 10.5 * s:.2f},{y + i * s:.2f} Q{x + (15 - 2 * i) * s:.2f},{y + (1 + i) * s:.2f} {x + (13 - i) * s:.2f},{y + 5 * s:.2f} L{x + (13 - i) * s:.2f},{y + (14 - i) * s:.2f} Z')
    out = [path(sl(0), hexp(CRUST, a)), path(sl(1.3), hexp(TOAST, a))]
    if butter: out += [rect(x + 4.5 * s, y + 5.5 * s, 5 * s, 4 * s, hexp(INK, 0.6 * a)), rect(x + 4.2 * s, y + 5 * s, 5 * s, 4 * s, hexp(BUTTER, a))]
    return out
def track(x, y, w_, a=1.0, col=WHITE):
    return [rect(x, y, w_, 1.6, hexp(col, a)), rect(x, y + 4, w_, 1.6, hexp(col, a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is JACKET
    L = hexp(INK if not dark else (12, 14, 4), 1)
    TC = WHITE if dark else (246, 240, 226)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += rugby(x, y + 4, w_, 4, 3, white=TC)
        if n == 'topleft': out += rugby(x + 12, y + 4, w_ - 12, 4, 3, white=TC)
        if n == 'topright': out += rugby(x, y + 4, w_ - 12, 4, 3, white=TC)
        if n == 'bottomright': out += toast(x + w_ - 22, y + h_ - 22, 1.05)
        if n == 'bottomleft': out += track(x + 8, y + h_ - 12, w_ - 8, 1, OLIVE)
        if n == 'bottom': out += track(x, y + h_ - 12, w_, 1, OLIVE)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.98), line=L, lw=2.5, margins=m, extra=ex,
                               shadow=(14, r, 0.55 if dark else 0.24, 5, (30, 30, 10)))
    return dict(
        dialog=box(12, 26, (24, 28, 24, 24)),
        header=dict(header=dict(borders=(16, 20, 16, 3), C=24, r=(12, 12, 0, 0), fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []), margins=(18, 24, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 12, 12), fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: track(x + (8 if n == 'bottomleft' else 0), y + h_ - 11, w_ - (8 if n in ('bottomleft', 'bottomright') else 0), 1, OLIVE) if n.startswith('bottom') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(18, 12, 18, 12), r=12, fill=cls('Background', 0.96), line=L, lw=2.5, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: rugby(x, y + 3, w_, 2, 2, white=TC) if n == 'top' else [], shadow=(12, 12, 0.5 if dark else 0.2, 3, (30, 30, 10))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(14, 28, (28, 30, 28, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.2)), focus=dict(r=6, line=hexp(RED), lw=2),
                      selected=dict(r=6, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets an olive patch with a rugby-red underline
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(OLIVE, 0.5 if dark else 0.35), line=hexp(INK if not dark else BUTTER), lw=2, extra=pill_extra(side, hexp(RED), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(OLIVE, 0.25)),
            'attention': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(BUTTER, 0.55)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(DENIM, 0.95), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Rugby hoops, olive track stripes and a slice of buttered toast.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = (252, 248, 228), (206, 208, 176)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is JACKET
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 14, BH=32 + 2 + 12, rtop=12,
             shadow=(20, 0.55 if dark else 0.26, 0.08, 6, (30, 30, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (12 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (12 if nn == 'topright' and not mx_ else 0)
            out += track(x0, by0 + TT - 9, x1 - x0, a)
        if nn == 'topleft':
            out += toast(bx0 + 14, by0 + 7, 1.45, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, dark=dark: hexp(INK if not dark else (12, 14, 4), 1 if act else 0.45), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT, dark=dark: ([], hexp((OLIVE if not dark else OLIVED) if active else ((150, 156, 110) if not dark else (70, 76, 40)))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        r = 8.5 if (hov or prs) else 7.5
        col = RED if kind == 'close' else (BUTTER if kind in ('maximize', 'restore') else DENIM)
        out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{op};stroke:{hx(INK)};stroke-opacity:{op};stroke-width:2"/>']
        if kind == 'close':
            out.append(f'<rect x="{cx - r + 1.2:.2f}" y="{cy - 1.6:.2f}" width="{2 * r - 2.4:.2f}" height="3.2" style="fill:#ffffff;fill-opacity:{op}"/>')
        if hov or prs:
            out.append(f'<circle cx="{cx - r * 0.35:.2f}" cy="{cy - r * 0.4:.2f}" r="{r * 0.22:.2f}" style="fill:#ffffff;fill-opacity:{0.7 * op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'An olive track-jacket title bar with twin white stripes and a slice of buttered toast')

for P in VARIANTS:
    lnf(PKG, f"org.kde.buttertoast.{P['key']}.desktop", P['name'], 'Olive track jacket, rugby hoops, periwinkle denim and buttered toast.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(BUTTER), hx(RED), 'BUTTERTOAST', 'double feature at midnight', 'Bangers', 'bar', letter=4, size=80))

install_widget(HERE, PKG, 'org.kde.buttertoast.rack')
write_env(ROOT, 'Buttertoast', 'buttertoast', VARIANTS, 'jacket', 'dark=jacket light=rugby',
          lambda P: P['plasma'], widgets='org.kde.buttertoast.rack@120,100,460,460',
          extra={'WM_FONT': 'Bangers,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
