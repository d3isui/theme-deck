"""Payphone — a grimy 80s neon-noir cover: screaming hot pink, brush-splotch palms in lime and cyan, chrome gradient
lettering, sticking plasters and a phone that keeps ringing. Dark 'Neon' (late night) and light 'Daze' (pink haze)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PINK, CYAN, LIME, CHROME, TAPE, PURP = (236, 20, 130), (40, 220, 214), (186, 236, 60), (240, 236, 250), (230, 190, 150), (50, 16, 70)
NEON = dict(key='neon', label='Neon (dark)', id='PayphoneNeon', name='Payphone Neon', plasma='PayphoneNeon',
    win=(30, 10, 40), view=(20, 6, 28), surf=(48, 18, 62), header=(40, 14, 52), text=(250, 238, 250), muted=(200, 150, 200),
    accent=PINK, selbg=PINK, seltext=(255, 255, 255), link=CYAN, visited=(250, 170, 230), pos=LIME,
    neu=(255, 200, 70), neg=(255, 80, 90), hover=PINK, comp_bg=(255, 230, 244), comp_text=PURP, icons='breeze-dark',
    solid='#c4106e', line=(150, 60, 160))
DAZE = dict(key='daze', label='Daze (light)', id='PayphoneDaze', name='Payphone Daze', plasma='PayphoneDaze',
    win=(255, 236, 246), view=(255, 246, 251), surf=(250, 214, 234), header=(255, 224, 240), text=PURP, muted=(140, 70, 130),
    accent=(200, 10, 110), selbg=(220, 16, 120), seltext=(255, 255, 255), link=(0, 130, 140), visited=(120, 40, 140), pos=(50, 130, 20),
    neu=(180, 120, 0), neg=(200, 20, 50), hover=(220, 16, 120), comp_bg=(30, 10, 40), comp_text=(250, 238, 250), icons='breeze',
    solid='#ff6eb4', line=PURP)
VARIANTS = (NEON, DAZE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NEON:
        ansi = [((70, 34, 86), (140, 100, 150)), ((255, 70, 120), (255, 140, 176)), ((186, 236, 60), (214, 248, 140)), ((255, 200, 70), (255, 226, 150)),
                ((100, 140, 255), (160, 186, 255)), ((236, 80, 200), (250, 150, 226)), ((40, 220, 214), (140, 240, 236)), ((236, 222, 240), (255, 255, 255))]
    else:
        ansi = [((50, 16, 70), (140, 70, 130)), ((200, 20, 50), (226, 56, 80)), ((50, 130, 20), (70, 156, 40)), ((170, 110, 0), (200, 140, 10)),
                ((40, 60, 180), (70, 90, 206)), ((180, 20, 120), (206, 56, 150)), ((0, 120, 130), (20, 146, 156)), ((200, 176, 196), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def splotch(cx, cy, r, col, a=1.0, seed=0):
    """a ragged brush splotch"""
    pts = []
    for i in range(14):
        ang = i / 14 * 2 * math.pi
        rr = r * (0.7 + 0.3 * math.sin(i * 2.7 + seed) + 0.12 * math.cos(i * 5.1 + seed))
        pts.append(f'{cx + rr * math.cos(ang):.2f},{cy + rr * math.sin(ang) * 0.7:.2f}')
    return path('M' + ' L'.join(pts) + ' Z', hexp(col, a))
def palm(x, y, s, col, a=1.0):
    """a palm silhouette: a leaning trunk and five fronds"""
    out = [path(f'M{x},{y} Q{x + 1 * s},{y - 6 * s} {x + 3 * s},{y - 11 * s} L{x + 3.8 * s},{y - 11 * s} Q{x + 2 * s},{y - 6 * s} {x + 1.2 * s},{y} Z', hexp(col, a))]
    tx, ty = x + 3.4 * s, y - 11 * s
    for ang, ln in ((-160, 5), (-120, 4.5), (-60, 4.5), (-20, 5), (-90, 3.5)):
        r = math.radians(ang); ex_, ey = tx + math.cos(r) * ln * s, ty + math.sin(r) * ln * s + 1.5 * s
        mx, my = tx + math.cos(r) * ln * s * 0.5, ty + math.sin(r) * ln * s * 0.5 - 1.2 * s
        out.append(path(f'M{tx:.2f},{ty:.2f} Q{mx:.2f},{my:.2f} {ex_:.2f},{ey:.2f} Q{mx:.2f},{my + 1.4 * s:.2f} {tx:.2f},{ty + 0.6 * s:.2f} Z', hexp(col, a)))
    return out
def plaster(cx, cy, l, w_, ang, a=1.0):
    """a sticking plaster"""
    return [f'<rect x="{cx - l / 2}" y="{cy - w_ / 2}" width="{l}" height="{w_}" rx="{w_ / 2}" transform="rotate({ang} {cx} {cy})" style="fill:{hx(TAPE)};fill-opacity:{a}"/>',
            f'<rect x="{cx - w_ * 0.45}" y="{cy - w_ / 2 + 0.8}" width="{w_ * 0.9}" height="{w_ - 1.6}" transform="rotate({ang} {cx} {cy})" style="fill:{hx((200, 150, 110))};fill-opacity:{a}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is NEON
    L = hexp(P['line'], 0.95)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'topleft': out.append(splotch(x + 10, y + 9, 7, LIME, 0.75, 1.3))
        if n == 'bottomright': out += plaster(x + w_ - 10, y + h_ - 10, 14, 5, -35)
        if n == 'top': out.append(rect(x, y + 3, w_, 2, hexp(CYAN, 0.7)))
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m, extra=ex,
                               shadow=(18, r, 0.6 if dark else 0.25, 4, (120, 0, 80)))
    return dict(
        dialog=box(6, 20, (22, 22, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(6, 6, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) + ([rect(x, y + h_ - 3, w_, 3, hexp(PINK))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 6, 6), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(PINK))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(16, 12, 16, 12), r=10, fill=cls('Background', 0.95), line=L, lw=2, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 1.5, hexp(CYAN, 0.6))] if n == 'top' else [], shadow=(14, 10, 0.55 if dark else 0.22, 3, (120, 0, 80))),
        tooltip=dict(borders=(10, 10, 10, 10), r=5, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(8, 22, (26, 26, 26, 24)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=5, fill=cls('Highlight', 0.18)), focus=dict(r=5, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=5, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is lit pink with a cyan underline
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(PINK, 0.35), extra=pill_extra(side, hexp(CYAN), 3, 3, glow=[(0.35, 0, 6)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(PINK, 0.18)),
            'attention': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(LIME, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(PINK, 0.6), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Hot pink, cyan rules, a lime splotch and a plaster.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NEON
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 14, BH=32 + 2 + 12, rtop=6,
             shadow=(24, 0.6 if dark else 0.25, 0.14 if dark else 0.08, 4, (236, 20, 130) if dark else (120, 0, 80)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):   # chrome bands under the title: cyan, white, pink
            mx_ = n.startswith('max-')
            x0 = bx0 + (6 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (6 if nn == 'topright' and not mx_ else 0)
            for i, c in enumerate((CYAN, CHROME, PINK)): out.append(rect(x0, by0 + TT - 7 + i * 2, x1 - x0, 2, hexp(c, a)))
        if nn == 'topleft':
            out.append(splotch(bx0 + 30, by0 + 15, 13, LIME, 0.85 * a, 0.4))
            out.append(splotch(bx0 + 46, by0 + 20, 9, CYAN, 0.75 * a, 2.1))
            out += palm(bx0 + 26, by0 + TT - 8, 1.6, PURP if not dark else (20, 4, 30), a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.95 if act else 0.35), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        # chrome keypad keys; close is the hang-up key
        face = PINK if kind == 'close' else (CYAN if kind in ('maximize', 'restore') else LIME)
        y0 = cy - 7 + (1 if prs else 0)
        out = [f'<rect x="{cx - 8}" y="{cy - 6}" width="16" height="14" rx="3" style="fill:{hx(PURP if not dark else (10, 2, 16))};fill-opacity:{op}"/>',
               f'<rect x="{cx - 8}" y="{y0}" width="16" height="13" rx="3" style="fill:{hx(face if (hov or prs) else CHROME)};fill-opacity:{op}"/>',
               f'<rect x="{cx - 6}" y="{y0 + 1.5}" width="12" height="3" rx="1.5" style="fill:#ffffff;fill-opacity:{0.6 * op}"/>',
               f'<rect x="{cx - 4}" y="{y0 + 7}" width="8" height="2" rx="1" style="fill:{hx(face if not (hov or prs) else PURP)};fill-opacity:{op}"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (68, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Palm and brush splotches by the title over chrome bands; keypad buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.payphone.{P['key']}.desktop", P['name'], 'Hot pink, brush palms, chrome bands and plasters.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(CHROME), hx(CYAN), 'Payphone', 'you have one new message', 'Kaushan Script', 'bar', letter=2, size=80))

install_widget(HERE, PKG, 'org.kde.payphone.machine')
write_env(ROOT, 'Payphone', 'payphone', VARIANTS, 'neon', 'dark=neon light=daze pink=daze night=neon',
          lambda P: P['plasma'], widgets='org.kde.payphone.machine@120,100,460,460',
          extra={'WM_FONT': 'Kaushan Script,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
