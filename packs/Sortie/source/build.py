"""Sortie — a giant robot dropping into a city in flat pop-comic colour: bright sky blue, lilac armour plating with
dark seams, lime and yellow trim, white water swirling round it and chunks of concrete in the air.
Light 'Daylight' and dark 'Nightdrop'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
SKY, LIL, LILD, LIME, YEL, SEAM, WATER = (88, 146, 236), (186, 128, 226), (120, 72, 170), (150, 232, 50), (252, 212, 40), (50, 52, 64), (240, 250, 255)
DAY = dict(key='daylight', label='Daylight (light)', id='SortieDaylight', name='Sortie Daylight', plasma='SortieDaylight',
    win=(244, 246, 252), view=(252, 252, 255), surf=(226, 232, 246), header=(236, 240, 250), text=SEAM, muted=(96, 100, 126),
    accent=LILD, selbg=LILD, seltext=(255, 255, 255), link=(40, 90, 200), visited=(110, 50, 150), pos=(60, 140, 20),
    neu=(190, 130, 0), neg=(210, 40, 50), hover=LILD, comp_bg=(28, 24, 48), comp_text=(244, 246, 252), icons='breeze',
    solid='#5892ec', line=SEAM)
NIGHT = dict(key='nightdrop', label='Nightdrop (dark)', id='SortieNightdrop', name='Sortie Nightdrop', plasma='SortieNightdrop',
    win=(28, 24, 48), view=(18, 16, 34), surf=(44, 38, 72), header=(36, 30, 60), text=(242, 240, 252), muted=(170, 160, 210),
    accent=LIME, selbg=(130, 80, 190), seltext=(255, 255, 255), link=(140, 200, 255), visited=(220, 180, 250), pos=LIME,
    neu=YEL, neg=(255, 90, 100), hover=(130, 80, 190), comp_bg=(244, 246, 252), comp_text=SEAM, icons='breeze-dark',
    solid='#1c1836', line=(70, 60, 110))
VARIANTS = (DAY, NIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((60, 54, 90), (130, 124, 160)), ((255, 100, 110), (255, 156, 162)), ((150, 232, 50), (196, 244, 130)), ((252, 212, 40), (252, 232, 140)),
                ((100, 150, 250), (160, 196, 255)), ((186, 128, 226), (220, 186, 244)), ((80, 210, 230), (156, 236, 246)), ((226, 222, 240), (255, 255, 255))]
    else:
        ansi = [((50, 52, 64), (96, 100, 126)), ((200, 40, 50), (226, 76, 80)), ((60, 140, 20), (80, 166, 40)), ((180, 120, 0), (206, 150, 10)),
                ((40, 90, 200), (66, 120, 226)), ((120, 60, 170), (150, 90, 200)), ((0, 130, 160), (20, 156, 186)), ((190, 192, 206), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

AP = 24
def plating(x, y, w_, h, a=1.0):
    """a band of lilac armour plates with dark seams and a lime trim stripe, one plate per 24 px"""
    out, k = [rect(x, y, w_, h, hexp(LIL, a)), rect(x, y + h - 3, w_, 3, hexp(LIME, a))], x
    while k < x + w_ - 0.01:
        out.append(rect(k + 23, y, 1.2, h - 3, hexp(SEAM, 0.7 * a)))
        out.append(path(f'M{k + 4},{y + 2} L{k + 12},{y + 2} L{k + 9},{y + h - 5} L{k + 4},{y + h - 5} Z', hexp((220, 180, 246), 0.6 * a)))
        k += AP
    return out
def chevrons(x, y, n, s, a=1.0):
    return [path(f'M{x + i * 6 * s},{y} L{x + i * 6 * s + 3 * s},{y} L{x + i * 6 * s + 6 * s},{y + 4 * s} L{x + i * 6 * s + 3 * s},{y + 8 * s} L{x + i * 6 * s},{y + 8 * s} L{x + i * 6 * s + 3 * s},{y + 4 * s} Z', hexp(YEL, a)) for i in range(n)]
def swirl(x, y, s, a=1.0):
    """a curl of white water"""
    return [f'<path d="M{x},{y} Q{x + 8 * s},{y - 10 * s} {x + 16 * s},{y - 4 * s} Q{x + 20 * s},{y + 2 * s} {x + 14 * s},{y + 4 * s} Q{x + 10 * s},{y + 4 * s} {x + 11 * s},{y + 1 * s}" style="fill:none;stroke:{hx(WATER)};stroke-opacity:{a};stroke-width:{2.4 * s:.2f};stroke-linecap:round"/>',
            f'<path d="M{x},{y} Q{x + 8 * s},{y - 10 * s} {x + 16 * s},{y - 4 * s}" style="fill:none;stroke:{hx(SKY)};stroke-opacity:{0.6 * a};stroke-width:{0.8 * s:.2f}"/>']
def chunks(x, y, a=1.0):
    return [path(f'M{x},{y} L{x + 5},{y - 2} L{x + 7},{y + 3} L{x + 2},{y + 5} Z', hexp((236, 226, 216), a)), path(f'M{x + 10},{y - 7} L{x + 13},{y - 8} L{x + 14},{y - 5} L{x + 11},{y - 4} Z', hexp((236, 226, 216), 0.8 * a)),
            path(f'M{x + 6},{y - 12} L{x + 8},{y - 13} L{x + 9},{y - 11} Z', hexp((236, 226, 216), 0.7 * a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is NIGHT
    L = hexp(SEAM if not dark else (10, 8, 20), 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += plating(x, y + 3, w_, 9)
        if n == 'topleft': out += plating(x + 10, y + 3, w_ - 10, 9)
        if n == 'topright': out += plating(x, y + 3, w_ - 10, 9)
        if n == 'bottomleft': out += chunks(x + 8, y + h_ - 10)
        if n == 'bottomright': out += swirl(x + w_ - 26, y + h_ - 8, 1)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=AP, r=r, fill=cls('Background', 0.98), line=L, lw=2.5, margins=m, extra=ex,
                               shadow=(14, r, 0.55 if dark else 0.24, 5, (20, 30, 80)))
    return dict(
        dialog=box(10, 24, (24, 28, 24, 24)),
        header=dict(header=dict(borders=(16, 20, 16, 3), C=AP, r=(10, 10, 0, 0), fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(LIME))] if n.startswith('bottom') else []), margins=(18, 24, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 10, 10), fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(LIME))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(18, 12, 18, 12), r=12, fill=cls('Background', 0.96), line=L, lw=2.5, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 3, hexp(LIME))] if n == 'top' else [], shadow=(12, 12, 0.5 if dark else 0.2, 3, (20, 30, 80))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(12, 26, (28, 30, 28, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=5, fill=cls('Highlight', 0.18)), focus=dict(r=5, line=hexp(LIME), lw=2),
                      selected=dict(r=5, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a lilac plate with a lime trim
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(LIL, 0.5 if dark else 0.4), line=hexp(SEAM if not dark else LIME), lw=2, extra=pill_extra(side, hexp(LIME), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(LIL, 0.22)),
            'attention': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(YEL, 0.5)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(YEL, 0.9), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Lilac armour plating with lime trim, water swirls and concrete chunks.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NIGHT
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 14, BH=32 + 2 + 12, rtop=10,
             shadow=(20, 0.55 if dark else 0.26, 0.08, 6, (20, 30, 80)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (10 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (10 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 6, x1 - x0, 3, hexp(LIL, a)), rect(x0, by0 + TT - 3, x1 - x0, 3, hexp(LIME, a))]
        if nn == 'topleft':
            out += chevrons(bx0 + 14, by0 + 9, 3, 2.0, a) + swirl(bx0 + 44, by0 + 20, 0.9, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(SEAM if not dark else (10, 8, 20), 1 if act else 0.4), rtop=10, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = (240, 80, 80) if kind == 'close' else (LIME if kind in ('maximize', 'restore') else YEL)
        r = 8 if (hov or prs) else 7
        out = [f'<path d="M{cx - r},{cy - r * 0.5} L{cx - r * 0.5},{cy - r} L{cx + r * 0.5},{cy - r} L{cx + r},{cy - r * 0.5} L{cx + r},{cy + r * 0.5} L{cx + r * 0.5},{cy + r} L{cx - r * 0.5},{cy + r} L{cx - r},{cy + r * 0.5} Z" style="fill:{hx(col)};fill-opacity:{op};stroke:{hx(SEAM)};stroke-opacity:{op};stroke-width:1.8"/>',
               f'<rect x="{cx - r * 0.5}" y="{cy - r * 0.7}" width="{r * 0.5}" height="{r * 0.25}" style="fill:#ffffff;fill-opacity:{0.6 * op}"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (62, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Yellow chevrons and a water swirl over lilac plating and lime trim; armour-stud buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.sortie.{P['key']}.desktop", P['name'], 'Sky blue, lilac armour, lime and yellow trim, water and concrete chunks.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(LIME), hx(YEL), 'SORTIE', 'launch in three, two...', 'Kanit', 'bar', letter=4, weight='Font.Black', size=72))

install_widget(HERE, PKG, 'org.kde.sortie.drop')
write_env(ROOT, 'Sortie', 'sortie', VARIANTS, 'daylight', 'light=daylight dark=nightdrop',
          lambda P: P['plasma'], widgets='org.kde.sortie.drop@120,100,460,460',
          extra={'WM_FONT': 'Kanit,11,-1,5,900,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
