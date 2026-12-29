"""Vortex — an end-of-the-world blockbuster poster: an emerald storm wheeling round a blazing core, gunmetal armour plate
and chain mail, crackling gold and blue lightning, and whole worlds caught in the spin. Dark 'Emerald' and light 'Steel'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
EMER, EMERD, TEALV, GUN, GOLDL, BOLT, CORE = (40, 200, 110), (12, 70, 50), (30, 120, 110), (96, 106, 110), (246, 206, 80), (100, 176, 255), (255, 240, 170)
EMERV = dict(key='emerald', label='Emerald (dark)', id='VortexEmerald', name='Vortex Emerald', plasma='VortexEmerald',
    win=(10, 22, 20), view=(6, 14, 12), surf=(20, 38, 34), header=(14, 30, 26), text=(226, 240, 232), muted=(140, 170, 156),
    accent=EMER, selbg=(30, 150, 90), seltext=(255, 255, 255), link=(120, 230, 170), visited=(190, 170, 230), pos=EMER,
    neu=GOLDL, neg=(250, 90, 80), hover=(30, 150, 90), comp_bg=(226, 234, 230), comp_text=(10, 22, 20), icons='breeze-dark',
    solid='#08201a', line=(60, 110, 96))
STEEL = dict(key='steel', label='Steel (light)', id='VortexSteel', name='Vortex Steel', plasma='VortexSteel',
    win=(228, 234, 232), view=(242, 246, 244), surf=(210, 220, 216), header=(218, 226, 222), text=(14, 24, 22), muted=(86, 100, 96),
    accent=(20, 130, 70), selbg=(20, 120, 70), seltext=(255, 255, 255), link=(20, 100, 90), visited=(90, 60, 130), pos=(20, 120, 60),
    neu=(160, 110, 0), neg=(180, 30, 30), hover=(20, 120, 70), comp_bg=(10, 22, 20), comp_text=(226, 240, 232), icons='breeze',
    solid='#5a6a66', line=(70, 80, 84))
VARIANTS = (EMERV, STEEL)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is EMERV:
        ansi = [((34, 52, 48), (106, 126, 120)), ((250, 96, 86), (255, 150, 140)), ((40, 200, 110), (130, 236, 176)), ((246, 206, 80), (250, 228, 150)),
                ((100, 160, 250), (160, 200, 255)), ((180, 130, 230), (214, 180, 244)), ((60, 210, 190), (150, 236, 222)), ((214, 226, 220), (255, 255, 255))]
    else:
        ansi = [((14, 24, 22), (86, 100, 96)), ((180, 30, 30), (206, 60, 56)), ((20, 120, 60), (40, 146, 80)), ((160, 110, 0), (190, 140, 10)),
                ((30, 80, 170), (56, 106, 200)), ((100, 60, 150), (130, 90, 180)), ((10, 110, 100), (30, 136, 126)), ((184, 194, 190), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

CP = 12
def mail(x, y, w_, col, a=1.0):
    """chain mail links along a line: interlocking ovals, one every 12 px"""
    out, k = [], x
    while k < x + w_ - 0.01:
        out.append(f'<ellipse cx="{k + 6}" cy="{y}" rx="5" ry="2.6" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.4"/>')
        k += CP
    return out
def swirl(cx, cy, r, col, a=1.0, arms=3, rot=0):
    """vortex arms: arcs curling into a core"""
    out = []
    for i in range(arms):
        t0 = rot + i * 2 * math.pi / arms
        pts = [(cx + r * (1 - k / 10) * math.cos(t0 + k * 0.42), cy + r * (1 - k / 10) * math.sin(t0 + k * 0.42)) for k in range(9)]
        d = 'M' + ' L'.join(f'{px:.2f},{py:.2f}' for px, py in pts)
        out.append(f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{max(1.2, r * 0.12):.2f};stroke-linecap:round;stroke-linejoin:round"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.22:.2f}" style="fill:{hx(CORE)};fill-opacity:{a}"/>')
    return out
def bolt(x, y, s, col, a=1.0):
    return path(f'M{x},{y} L{x + 3 * s},{y + 4 * s} L{x + 1.6 * s},{y + 4.4 * s} L{x + 4.4 * s},{y + 9 * s} L{x + 0.4 * s},{y + 5 * s} L{x + 1.8 * s},{y + 4.6 * s} L{x - 0.8 * s},{y + 0.4 * s} Z', hexp(col, a))
def world(cx, cy, r, col, a=1.0):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{a}"/>',
            f'<circle cx="{cx - r * 0.3:.2f}" cy="{cy - r * 0.3:.2f}" r="{r * 0.35:.2f}" style="fill:#ffffff;fill-opacity:{0.35 * a}"/>',
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r * 1.7:.2f}" ry="{r * 0.45:.2f}" transform="rotate(-20 {cx} {cy})" style="fill:none;stroke:{hx(GOLDL)};stroke-opacity:{a};stroke-width:1.2"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is EMERV
    L = hexp(P['line'], 1)
    CH = GUN if dark else (110, 120, 124)
    glow = lambda r: (lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 3, hexp(EMER, 0.45 if dark else 0.35)))
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'bottom': out += mail(x, y + h_ - 6, w_, CH, 0.9)
        if n == 'topright': out += swirl(x + w_ - 12, y + 12, 7, EMER, 0.85)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=CP, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m, extra=chain(glow(r), ex),
                               shadow=(20, r, 0.6 if dark else 0.26, 4, (0, 60, 30)))
    return dict(
        dialog=box(6, 20, (22, 22, 22, 24)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(6, 6, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(EMER, 0.9))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), C=CP, r=(0, 0, 6, 6), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, hexp(EMER, 0.9))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(18, 14, 18, 20))),
        panel=dict(borders=(16, 12, 16, 12), r=8, fill=cls('Background', 0.95), line=L, lw=2, margins=(16, 5, 16, 5),
                   extra=glow(8), shadow=(16, 8, 0.55 if dark else 0.22, 3, (0, 60, 30))),
        tooltip=dict(borders=(10, 10, 10, 10), r=5, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(8, 22, (26, 26, 26, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=4, fill=cls('Highlight', 0.18)), focus=dict(r=4, line=hexp(GOLDL), lw=1.2),
                      selected=dict(r=4, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is caught in an emerald glow with a gold spark
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(EMER, 0.24), extra=pill_extra(side, hexp(GOLDL), 3, 3, glow=[(0.35, 0, 7)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(EMER, 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=6, fill=hexp(BOLT, 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(GUN, 0.9), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'An emerald inner glow, chain mail and a swirling core.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is EMERV
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 52, TRW=24 + 14, BH=32 + 2 + 12, rtop=6,
             shadow=(26, 0.65 if dark else 0.26, 0.16 if dark else 0.08, 4, EMER if dark else (0, 60, 30)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 3, bw, 2, hexp(EMER, a))] + mail(bx0, by0 + TT - 7, bw, GUN if dark else (120, 130, 134), 0.6 * a)
        if nn == 'topleft':
            out += swirl(bx0 + 26, by0 + TT / 2 - 2, 12, EMER, a, rot=0.6)
            out += [bolt(bx0 + 42, by0 + 6, 2.2, GOLDL, a), bolt(bx0 + 52, by0 + 10, 1.6, BOLT, a * 0.9)]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # small ringed worlds caught in the storm; pointing makes them glow
        col = (220, 80, 60) if kind == 'close' else (EMER if kind in ('maximize', 'restore') else TEALV)
        out = world(cx, cy, 5 if (hov or prs) else 4.5, col, op)
        if hov or prs: out.insert(0, f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:{hx(col)};fill-opacity:0.3"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 5, (62, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A swirling vortex and lightning by the title over chain mail; ringed-world buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.vortex.{P['key']}.desktop", P['name'], 'An emerald storm vortex, gunmetal and chain mail, gold lightning.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx((226, 240, 232)), hx(EMER), 'V O R T E X', 'the end begins here', 'Forum', 'bar', letter=10, size=56))

install_widget(HERE, PKG, 'org.kde.vortex.storm')
write_env(ROOT, 'Vortex', 'vortex', VARIANTS, 'emerald', 'dark=emerald light=steel',
          lambda P: P['plasma'], widgets='org.kde.vortex.storm@120,100,460,500',
          extra={'WM_FONT': 'Forum,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
