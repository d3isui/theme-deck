"""Heartburst — a superhero cartoon for little kids with big punches: a burst of concentric red and pink hearts,
three glowing flight streaks in pink, sky blue and lime, round black-ringed eyes and bright yellow stars.
Light 'Daytime' and dark 'Bedtime'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
HRED, HPINK, PINKG, BLUEG, LIMEG, STARY, INKC = (226, 20, 30), (240, 160, 180), (250, 120, 170), (70, 190, 240), (110, 210, 60), (255, 236, 30), (16, 12, 14)
DAY = dict(key='daytime', label='Daytime (light)', id='HeartburstDaytime', name='Heartburst Daytime', plasma='HeartburstDaytime',
    win=(255, 244, 246), view=(255, 252, 252), surf=(252, 222, 230), header=(255, 232, 238), text=INKC, muted=(120, 80, 90),
    accent=HRED, selbg=(236, 60, 120), seltext=(255, 255, 255), link=(20, 110, 190), visited=(120, 60, 150), pos=(60, 140, 30),
    neu=(190, 130, 0), neg=HRED, hover=(236, 60, 120), comp_bg=(40, 14, 30), comp_text=(255, 236, 242), icons='breeze',
    solid='#e0141e', line=INKC)
BED = dict(key='bedtime', label='Bedtime (dark)', id='HeartburstBedtime', name='Heartburst Bedtime', plasma='HeartburstBedtime',
    win=(36, 14, 30), view=(24, 8, 20), surf=(56, 24, 46), header=(46, 18, 38), text=(255, 236, 242), muted=(214, 160, 190),
    accent=PINKG, selbg=(236, 60, 120), seltext=(255, 255, 255), link=BLUEG, visited=(220, 170, 240), pos=LIMEG,
    neu=STARY, neg=(255, 80, 90), hover=(236, 60, 120), comp_bg=(255, 244, 246), comp_text=INKC, icons='breeze-dark',
    solid='#5a0e24', line=(250, 150, 190))
VARIANTS = (DAY, BED)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is BED:
        ansi = [((70, 40, 60), (140, 110, 130)), ((255, 80, 100), (255, 150, 164)), ((110, 210, 60), (170, 236, 130)), ((255, 236, 30), (255, 244, 140)),
                ((70, 190, 240), (150, 220, 250)), ((250, 120, 170), (255, 176, 206)), ((80, 220, 210), (160, 240, 234)), ((236, 222, 230), (255, 255, 255))]
    else:
        ansi = [((16, 12, 14), (120, 80, 90)), ((210, 20, 30), (236, 56, 60)), ((60, 140, 30), (80, 166, 50)), ((180, 120, 0), (206, 150, 10)),
                ((20, 100, 200), (50, 130, 226)), ((200, 40, 120), (226, 80, 150)), ((0, 130, 150), (20, 156, 176)), ((200, 186, 192), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def heart_d(cx, cy, s):
    return f'M{cx},{cy + s * 0.9} C{cx - s * 1.3},{cy + s * 0.1} {cx - s * 0.9},{cy - s * 0.95} {cx},{cy - s * 0.35} C{cx + s * 0.9},{cy - s * 0.95} {cx + s * 1.3},{cy + s * 0.1} {cx},{cy + s * 0.9} Z'
def heartburst(cx, cy, s, a=1.0):
    """concentric hearts, red and pink"""
    return [path(heart_d(cx, cy, s * k), hexp(HRED if i % 2 == 0 else HPINK, a)) for i, k in enumerate((1.0, 0.75, 0.5, 0.26))]
def star(cx, cy, r, col=STARY, a=1.0):
    pts = ' '.join(f'{cx + (r if i % 2 == 0 else r * 0.45) * math.cos(math.radians(-90 + i * 36)):.2f},{cy + (r if i % 2 == 0 else r * 0.45) * math.sin(math.radians(-90 + i * 36)):.2f}' for i in range(10))
    return f'<polygon points="{pts}" style="fill:{hx(col)};fill-opacity:{a}"/>'
def streaks(x, y, w_, a=1.0):
    """three glowing flight streaks: pink, blue, lime"""
    out = []
    for i, c in enumerate((PINKG, BLUEG, LIMEG)):
        out += [rect(x, y + i * 3.2, w_, 2.4, hexp(c, 0.35 * a)), rect(x, y + i * 3.2 + 0.6, w_, 1.2, hexp(c, a))]
    return out

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is BED
    L = hexp(INKC if not dark else (10, 4, 8), 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += streaks(x, y + 4, w_)
        if n == 'topleft': out += streaks(x + 8, y + 4, w_ - 8)
        if n == 'topright': out += streaks(x, y + 4, w_ - 8)
        if n == 'bottomright': out += heartburst(x + w_ - 12, y + h_ - 12, 6)
        if n == 'bottomleft': out.append(star(x + 11, y + h_ - 11, 5))
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.97), line=L, lw=2.5, margins=m, extra=ex,
                               shadow=(16, r, 0.55 if dark else 0.22, 4, (120, 0, 40)))
    return dict(
        dialog=box(14, 20, (22, 24, 22, 22)),
        header=dict(header=dict(borders=(18, 18, 18, 3), r=(14, 14, 0, 0), fill=cls('Background', 0.96), line=L, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(HRED))] if n.startswith('bottom') else []), margins=(20, 20, 20, 14)),
                    footer=dict(borders=(18, 3, 18, 18), r=(0, 0, 14, 14), fill=cls('Background', 0.96), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 3, hexp(HRED))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(20, 14, 20, 20))),
        panel=dict(borders=(20, 14, 20, 14), r=20, fill=cls('Background', 0.96), line=L, lw=2.5, margins=(18, 6, 18, 6),
                   extra=lambda n, x, y, w_, h_: streaks(x, y + 4, w_) if n == 'top' else [], shadow=(14, 20, 0.5 if dark else 0.2, 3, (120, 0, 40))),
        tooltip=dict(borders=(12, 12, 12, 12), r=10, fill=cls('Background', 0.97), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(16, 22, (26, 28, 26, 24)),
        viewitem=dict(borders=(10, 10, 10, 10), margins=(10, 5, 10, 5),
                      hover=dict(r=8, fill=cls('Highlight', 0.18)), focus=dict(r=8, line=hexp(HRED), lw=2),
                      selected=dict(r=8, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=8, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app glows pink with a star-yellow bar
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(PINKG, 0.35), line=hexp(INKC if not dark else PINKG), lw=2, extra=pill_extra(side, hexp(STARY), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(PINKG, 0.18)),
            'attention': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(STARY, 0.5)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(BLUEG, 0.8), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Three glowing streaks, a heartburst and a star.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is BED
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=3, TLW=24 + 46, TRW=24 + 18, BH=32 + 3 + 18, rtop=14,
             shadow=(22, 0.55 if dark else 0.22, 0.16 if dark else 0.08, 4, (250, 120, 170) if dark else (120, 0, 40)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (14 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (14 if nn == 'topright' and not mx_ else 0)
            out += streaks(x0, by0 + TT - 10, x1 - x0, a)
        if nn == 'topleft':
            out += heartburst(bx0 + 30, by0 + 16, 12, a)
            out += [star(bx0 + 50, by0 + 10, 5, STARY, a)]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(INKC if not dark else (10, 4, 8), 1 if act else 0.4), rtop=14, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # big round eyes: a coloured iris in a black ring; pointing makes them shine
        col = PINKG if kind == 'close' else (BLUEG if kind in ('maximize', 'restore') else LIMEG)
        r = 8 if (hov or prs) else 7
        out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(INKC)};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{r * 0.72:.2f}" style="fill:{hx(col)};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{r * 0.4:.2f}" style="fill:{hx(INKC)};fill-opacity:{op}"/>',
               f'<circle cx="{cx + r * 0.25:.2f}" cy="{cy - r * 0.3:.2f}" r="{r * 0.24:.2f}" style="fill:#ffffff;fill-opacity:{op}"/>']
        if hov or prs: out.insert(0, f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:{hx(col)};fill-opacity:0.35"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (18, 18), 24, 24, 24, 3, (56, 18)))
    aurorae_meta(AU, P['id'], P['name'], 'A heartburst and a star by the title over three glowing streaks; round eye buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.heartburst.{P['key']}.desktop", P['name'], 'Concentric hearts, three glowing streaks and yellow stars.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx((255, 244, 246)), hx(STARY), 'Heartburst', 'saving the day before bedtime', 'Sniglet', 'bar', letter=2, weight='Font.ExtraBold', size=72))

install_widget(HERE, PKG, 'org.kde.heartburst.trio')
write_env(ROOT, 'Heartburst', 'heartburst', VARIANTS, 'daytime', 'light=daytime dark=bedtime day=daytime night=bedtime',
          lambda P: P['plasma'], widgets='org.kde.heartburst.trio@120,100,460,440',
          extra={'WM_FONT': 'Sniglet,12,-1,5,800,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
