"""Terrarium — a sealed glass jar of moss and ferns: vivid chartreuse moss, fern greens, a glass rim with a highlight,
beads of condensation in the corners and moss hugging the bottom of every popup. Chartreuse and green are both thin in
the deck; this one is alive. Dark 'Jar' and light 'Mist'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
CHART, MOSSG, FERN, GLASS, PEBBLE, CLAYPOT, DEW = (172, 214, 44), (104, 156, 48), (52, 112, 66), (222, 242, 212), (150, 152, 140), (196, 98, 70), (255, 255, 255)
JAR = dict(key='jar', label='Jar (dark)', id='TerrariumJar', name='Terrarium Jar', plasma='TerrariumJar',
    win=(22, 34, 24), view=(15, 25, 17), surf=(32, 48, 34), header=(27, 41, 29), text=(228, 240, 214), muted=(146, 168, 136),
    accent=(190, 230, 70), selbg=(86, 134, 22), seltext=(255, 255, 255), link=(170, 222, 120), visited=(220, 190, 120), pos=(160, 220, 110),
    neu=(232, 200, 90), neg=(240, 122, 100), hover=(86, 134, 22), comp_bg=(228, 240, 214), comp_text=(15, 25, 17), icons='breeze-dark',
    solid='#1f3a22', line=(8, 16, 10))
MIST = dict(key='mist', label='Mist (light)', id='TerrariumMist', name='Terrarium Mist', plasma='TerrariumMist',
    win=(236, 243, 228), view=(248, 251, 244), surf=(222, 234, 212), header=(230, 239, 222), text=(30, 46, 26), muted=(104, 122, 94),
    accent=(92, 136, 18), selbg=(94, 138, 20), seltext=(255, 255, 255), link=(36, 108, 58), visited=(130, 70, 40), pos=(50, 130, 40),
    neu=(150, 110, 20), neg=(180, 60, 40), hover=(94, 138, 20), comp_bg=(22, 34, 24), comp_text=(236, 243, 228), icons='breeze',
    solid='#7d9a4a', line=(92, 112, 82))
VARIANTS = (JAR, MIST)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is JAR:
        ansi = [((48, 64, 50), (116, 136, 110)), ((240, 122, 100), (250, 168, 150)), ((172, 214, 44), (206, 236, 120)), ((232, 200, 90), (244, 224, 150)),
                ((110, 170, 220), (160, 200, 236)), ((210, 150, 200), (232, 190, 224)), ((90, 200, 170), (150, 228, 206)), ((214, 226, 204), (255, 255, 255))]
    else:
        ansi = [((30, 46, 26), (104, 122, 94)), ((180, 60, 40), (206, 90, 66)), ((70, 126, 20), (96, 150, 40)), ((150, 110, 20), (176, 136, 40)),
                ((40, 90, 160), (70, 120, 186)), ((140, 60, 120), (166, 90, 146)), ((20, 120, 100), (40, 146, 126)), ((190, 200, 180), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
MOSS_BUMPS = [(4, 3.6), (11, 4.6), (18, 3.2)]   # (offset, radius) in every 24 px
def moss(x, y, w_, col, a=1.0, x_origin=None, s=1.0):
    """a cushion of moss sitting on the line y: soft bumps on a 24 px repeat"""
    x_origin = x if x_origin is None else x_origin
    out = [rect(x, y - 1.6 * s, w_, 1.6 * s, hexp(col, a))]
    k0 = math.floor((x - x_origin) / 24) * 24 + x_origin
    for base in range(int(k0), int(x + w_) + 24, 24):
        for off, r in MOSS_BUMPS:
            cx, r = base + off * s, r * s
            if cx - r >= x - 0.01 and cx + r <= x + w_ + 0.01:
                out.append(f'<path d="M{cx - r:.2f},{y:.2f} A{r:.2f},{r:.2f} 0 0,1 {cx + r:.2f},{y:.2f} Z" style="fill:{hx(col)};fill-opacity:{a}"/>')
    return out
def beads(x, y, a=1.0, flip=False):
    """a few beads of condensation"""
    pts = [(8, 6, 2.2), (14, 12, 1.5), (6, 15, 1.2), (16, 4, 1.1)]
    out = []
    for px, py, r in pts:
        cx = x - px if flip else x + px
        out += [f'<circle cx="{cx:.2f}" cy="{y + py:.2f}" r="{r}" style="fill:{hx(DEW)};fill-opacity:{a * 0.55:.2f}"/>',
                f'<circle cx="{cx - r * 0.3:.2f}" cy="{y + py - r * 0.35:.2f}" r="{r * 0.35:.2f}" style="fill:{hx(DEW)};fill-opacity:{a * 0.9:.2f}"/>']
    return out
def glint(x, y, h, a=1.0):
    """the long highlight a curved glass wall throws"""
    return [f'<path d="M{x:.2f},{y + h:.2f} Q{x - 3:.2f},{y + h * 0.5:.2f} {x + 2:.2f},{y:.2f}" style="fill:none;stroke:{hx(DEW)};stroke-opacity:{a};stroke-width:2.2;stroke-linecap:round"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is JAR
    L = hexp(P['line'], 1)
    MC = CHART if dark else MOSSG
    RIM = 0.22 if dark else 0.9
    def ex(n, x, y, w_, h_):   # popups: a glass rim, a glint and beads in the top corners, moss along the bottom
        out = []
        if n == 'top': out += [rect(x, y + 3, w_, 1.2, hexp(DEW, RIM))]
        if n == 'topleft': out += [rect(x + 12, y + 3, w_ - 12, 1.2, hexp(DEW, RIM))] + glint(x + 7, y + 8, 14, 0.6 if dark else 0.95)
        if n == 'topright': out += [rect(x, y + 3, w_ - 12, 1.2, hexp(DEW, RIM))] + beads(x + w_ - 2, y + 4, 0.9 if dark else 0.7, flip=True)
        if n == 'bottom': out += moss(x, y + h_ - 4, w_, MC, 0.85)
        if n == 'bottomleft': out += moss(x + 12, y + h_ - 4, w_ - 12, MC, 0.85, x_origin=x + w_)
        if n == 'bottomright': out += moss(x, y + h_ - 4, w_ - 12, MC, 0.85)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.96), line=L, lw=1.4, margins=m, extra=ex,
                               shadow=(16, r, 0.55 if dark else 0.2, 5, (10, 30, 10)))
    def panel_ex(n, x, y, w_, h_):   # just the glass rim: a light line under the top edge
        if n == 'top': return [rect(x, y + 2.5, w_, 1.2, hexp(DEW, RIM))]
        if n == 'topleft': return [rect(x + 14, y + 2.5, w_ - 14, 1.2, hexp(DEW, RIM))]
        if n == 'topright': return [rect(x, y + 2.5, w_ - 14, 1.2, hexp(DEW, RIM))]
        return []
    return dict(
        dialog=box(14, 24, (22, 22, 22, 24)),
        header=dict(header=dict(borders=(16, 16, 16, 3), C=24, r=(14, 14, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.4, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else ([rect(x, y + h_ - 2, w_, 1, hexp(MC, 0.6))] if n.startswith('bottom') else []),
                                margins=(18, 20, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), C=24, r=(0, 0, 14, 14), fill=cls('Background', 0.96), line=L, lw=1.4, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('bottom') else ([rect(x, y, w_, 1, hexp(MC, 0.6))] if n.startswith('top') else []),
                                margins=(18, 14, 18, 18))),
        panel=dict(borders=(18, 8, 18, 8), C=24, r=16, fill=cls('Background', 0.93), line=L, lw=1.4, margins=(18, 4, 18, 4), extra=panel_ex,
                   shadow=(12, 16, 0.5 if dark else 0.18, 3, (10, 30, 10))),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(18, 26, (26, 26, 26, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=7, fill=cls('Highlight', 0.18)), focus=dict(r=7, line=hexp(MC), lw=1.4),
                      selected=dict(r=7, fill=cls('Highlight', 0.55)), **{'selected+hover': dict(r=7, fill=cls('Highlight', 0.65))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app grows a little moss: a green wash with a chartreuse cushion beneath
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(CHART, 0.2 if dark else 0.3), line=hexp(MC, 0.7), lw=1.2, extra=pill_extra(side, hexp(MC), 3, 4)),
            'hover': dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(CHART, 0.12 if dark else 0.18)),
            'attention': dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(CLAYPOT, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(FERN if not dark else MOSSG, 0.8), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Moss under glass: a glass rim, beads of condensation and chartreuse moss.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a fern-green title band with a glass glint and moss along its foot; glass-bead buttons
TITLE_ON = {'jar': (232, 244, 218), 'mist': (24, 40, 20)}
TITLE_OFF = {'jar': (140, 162, 130), 'mist': (92, 110, 84)}
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is JAR
    TT = 36
    BAND = (34, 58, 36) if dark else (204, 226, 178)
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 24, BH=32 + 2 + 12, rtop=14, C=24,
             shadow=(22, 0.55 if dark else 0.24, 0.08, 6, (10, 30, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (14 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (14 if nn == 'topright' and not mx_ else 0)
            out += moss(x0, by0 + TT, x1 - x0, CHART if dark else MOSSG, a, x_origin=(bx0 + bw) if nn == 'topleft' else bx0, s=0.8)
        if nn == 'topleft':
            out += glint(bx0 + 9, by0 + 8, 18, a * (0.55 if dark else 0.95))
        if nn == 'topright' and not n.startswith('max-'):
            out += beads(bx0 + bw - 4, by0 + 6, a * 0.8, flip=True)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=14, extras=extras,
                       title_fill=lambda active, by0, TT, BAND=BAND, dark=dark: ([], hexp(BAND if active else ((30, 44, 32) if dark else (222, 234, 210)))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = CLAYPOT if kind == 'close' else (CHART if kind in ('maximize', 'restore') else GLASS)
        r = 7.4 if (hov or prs) else 6.8
        return '\n'.join([f'<circle cx="{cx}" cy="{cy}" r="{r + 1:.2f}" style="fill:{hx(FERN)};fill-opacity:{op * 0.8:.2f}"/>',
                          f'<circle cx="{cx}" cy="{cy}" r="{r:.2f}" style="fill:{hx(col)};fill-opacity:{op}"/>',
                          f'<path d="M{cx - r * 0.62:.2f},{cy - r * 0.05:.2f} A{r * 0.62:.2f},{r * 0.62:.2f} 0 0,1 {cx + r * 0.1:.2f},{cy - r * 0.62:.2f}" style="fill:none;stroke:#ffffff;stroke-opacity:{op * 0.85:.2f};stroke-width:1.6;stroke-linecap:round"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON[P['key']], TITLE_OFF[P['key']], 'Center'), rc_layout(g, (5, 9), (16, 26), 22, 22, 22, 4, (48, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A fern-green title band with a glass glint, beads of condensation and moss along its foot; glass-bead buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.terrarium.{P['key']}.desktop", P['name'], 'Moss under glass: chartreuse moss, fern greens, a glass rim and condensation.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx((232, 244, 218)), hx(CHART), 'terrarium', 'sealed and growing', 'Bricolage Grotesque', 'dots', letter=1, weight='Font.ExtraBold', size=80))

install_widget(HERE, PKG, 'org.kde.terrarium.jar')
write_env(ROOT, 'Terrarium', 'terrarium', VARIANTS, 'jar', 'dark=jar light=mist',
          lambda P: P['plasma'], widgets='org.kde.terrarium.jar@120,100,440,420',
          extra={'WM_FONT': 'Bricolage Grotesque,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
