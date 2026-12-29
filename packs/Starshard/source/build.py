"""Starshard — a chrome sci-fi wordmark on clean white: bevelled brushed-silver lettering and a crystal star burst
that glows electric cyan on one side and hot pink on the other. Light 'Chrome' and dark 'Nightglass'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
SILV, SILVD, CYN, PNK, ICE, INKC = (206, 214, 222), (140, 152, 166), (40, 230, 250), (255, 60, 150), (220, 236, 246), (26, 32, 44)
CHROME = dict(key='chrome', label='Chrome (light)', id='StarshardChrome', name='Starshard Chrome', plasma='StarshardChrome',
    win=(248, 250, 252), view=(255, 255, 255), surf=(232, 238, 244), header=(240, 244, 248), text=INKC, muted=(100, 112, 130),
    accent=(10, 150, 190), selbg=(20, 170, 210), seltext=(255, 255, 255), link=(10, 120, 170), visited=(170, 40, 120), pos=(20, 140, 110),
    neu=(180, 120, 0), neg=(210, 30, 90), hover=(20, 170, 210), comp_bg=(24, 30, 42), comp_text=ICE, icons='breeze',
    solid='#eef2f6', line=SILVD)
NIGHT = dict(key='nightglass', label='Nightglass (dark)', id='StarshardNightglass', name='Starshard Nightglass', plasma='StarshardNightglass',
    win=(22, 28, 40), view=(14, 18, 28), surf=(34, 42, 58), header=(28, 34, 48), text=(232, 240, 248), muted=(150, 164, 186),
    accent=CYN, selbg=(20, 150, 200), seltext=(255, 255, 255), link=CYN, visited=(255, 140, 200), pos=(90, 230, 190),
    neu=(250, 210, 100), neg=(255, 90, 140), hover=(20, 150, 200), comp_bg=(244, 248, 252), comp_text=INKC, icons='breeze-dark',
    solid='#141a26', line=(90, 104, 124))
VARIANTS = (CHROME, NIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((50, 58, 76), (120, 132, 154)), ((255, 90, 150), (255, 150, 190)), ((90, 230, 190), (160, 244, 220)), ((250, 210, 100), (252, 230, 160)),
                ((90, 160, 250), (156, 200, 255)), ((220, 130, 240), (238, 180, 250)), ((40, 230, 250), (150, 244, 255)), ((220, 228, 238), (255, 255, 255))]
    else:
        ansi = [((26, 32, 44), (100, 112, 130)), ((210, 30, 90), (230, 70, 120)), ((20, 140, 110), (40, 166, 136)), ((180, 120, 0), (206, 150, 10)),
                ((30, 90, 200), (60, 120, 226)), ((150, 50, 170), (180, 80, 200)), ((0, 140, 180), (20, 166, 206)), ((190, 198, 210), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def burst(cx, cy, r, a=1.0, glow=True):
    """a crystal star: eight facetted points, cyan one way and pink the other, with a soft glow"""
    out = []
    if glow:
        out += [f'<circle cx="{cx - r * 0.2:.2f}" cy="{cy:.2f}" r="{r * 0.9:.2f}" style="fill:{hx(CYN)};fill-opacity:{0.16 * a}"/>',
                f'<circle cx="{cx + r * 0.25:.2f}" cy="{cy:.2f}" r="{r * 0.7:.2f}" style="fill:{hx(PNK)};fill-opacity:{0.14 * a}"/>']
    for i in range(8):
        ang = math.radians(-90 + i * 45); L = r if i % 2 == 0 else r * 0.62; wdt = r * (0.18 if i % 2 == 0 else 0.14)
        tx, ty = cx + L * math.cos(ang), cy + L * math.sin(ang)
        px, py = -math.sin(ang) * wdt, math.cos(ang) * wdt
        col = CYN if math.cos(ang) < 0.3 else PNK
        light = tuple(min(255, c + 90) for c in col)
        out.append(path(f'M{cx + px:.2f},{cy + py:.2f} L{tx:.2f},{ty:.2f} L{cx:.2f},{cy:.2f} Z', hexp(col, a)))
        out.append(path(f'M{cx - px:.2f},{cy - py:.2f} L{tx:.2f},{ty:.2f} L{cx:.2f},{cy:.2f} Z', hexp(light, a)))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.12:.2f}" style="fill:#ffffff;fill-opacity:{a}"/>')
    return out
def bevel(x, y, w_, a=1.0):
    """a brushed-chrome rule: bright top edge, mid silver, dark lower edge"""
    return [rect(x, y, w_, 1.2, hexp((255, 255, 255), a)), rect(x, y + 1.2, w_, 2, hexp(SILV, a)), rect(x, y + 3.2, w_, 1.2, hexp(SILVD, a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is NIGHT
    L = hexp(P['line'], 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += bevel(x, y + 3, w_)
        if n == 'topleft': out += bevel(x + 8, y + 3, w_ - 8)
        if n == 'topright': out += bevel(x, y + 3, w_ - 8)
        if n == 'bottomright': out += burst(x + w_ - 12, y + h_ - 12, 8)
        return out
    glow = lambda r: (lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 3, hexp(CYN, 0.35 if dark else 0.25)))
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.97), line=L, lw=1.5, margins=m, extra=chain(glow(r), ex),
                               shadow=(20, r, 0.55 if dark else 0.16, 6, (30, 60, 90)))
    return dict(
        dialog=box(6, 22, (24, 24, 24, 24)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(6, 6, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + (bevel(x, y + h_ - 4.4, w_) if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 6, 6), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, hexp(CYN, 0.8))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(16, 12, 16, 12), r=8, fill=cls('Background', 0.92), line=L, lw=1.2, margins=(16, 5, 16, 5),
                   extra=glow(8), shadow=(16, 8, 0.5 if dark else 0.14, 3, (30, 60, 90))),
        tooltip=dict(borders=(10, 10, 10, 10), r=5, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(8, 24, (28, 28, 28, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=4, fill=cls('Highlight', 0.15)), focus=dict(r=4, line=hexp(PNK), lw=1.2),
                      selected=dict(r=4, fill=cls('Highlight', 0.4)), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.5))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app glows cyan with a pink spark
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(CYN, 0.18), line=hexp(SILVD, 0.8), lw=1, extra=pill_extra(side, hexp(PNK), 3, 3, glow=[(0.4, 0, 6)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(CYN, 0.1)),
            'attention': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(PNK, 0.35)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(SILVD, 0.8), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Brushed-chrome rules, a cyan glow and a crystal star.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NIGHT
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 14, TRW=24 + 42, BH=32 + 1 + 12, rtop=6,
             shadow=(26, 0.6 if dark else 0.18, 0.12 if dark else 0.06, 6, CYN if dark else (30, 60, 90)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (6 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (6 if nn == 'topright' and not mx_ else 0)
            out += bevel(x0, by0 + TT - 5, x1 - x0, a)
        if nn == 'topright':
            out += burst(bx0 + bw - 22, by0 + TT / 2 - 2, 13, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # chrome studs; pointing turns them into a glowing crystal point
        if hov or prs:
            return '\n'.join(burst(cx, cy, 9, 1))
        col = PNK if kind == 'close' else SILVD
        return '\n'.join([f'<circle cx="{cx}" cy="{cy}" r="6" style="fill:{hx(SILV)};fill-opacity:{op};stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.6"/>',
                          f'<ellipse cx="{cx}" cy="{cy - 2}" rx="4" ry="2" style="fill:#ffffff;fill-opacity:{0.7 * op}"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (16, 56)))
    aurorae_meta(AU, P['id'], P['name'], 'A brushed-chrome rule and a crystal star; chrome stud buttons that become stars')

for P in VARIANTS:
    lnf(PKG, f"org.kde.starshard.{P['key']}.desktop", P['name'], 'Bevelled chrome on white and a crystal star glowing cyan and pink.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(SILVD if P is CHROME else SILV), hx(CYN), 'STARSHARD', 'polishing the chrome', 'Michroma', 'bar', letter=8, size=48))

install_widget(HERE, PKG, 'org.kde.starshard.crystal')
write_env(ROOT, 'Starshard', 'starshard', VARIANTS, 'chrome', 'light=chrome dark=nightglass',
          lambda P: P['plasma'], widgets='org.kde.starshard.crystal@120,100,460,420',
          extra={'WM_FONT': 'Michroma,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
