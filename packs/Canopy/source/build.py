"""Canopy — an old jungle around one enormous tree: layered greens, fern fronds, red birds in flight, carved gold
serif lettering and a ring of things to choose from. Dark 'Grove' (deep shade) and light 'Glade' (sunlight)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
GOLD, BIRD, FERN, FERN2 = (222, 184, 82), (220, 64, 40), (70, 130, 60), (40, 92, 44)
GROVE = dict(key='grove', label='Grove (dark)', id='CanopyGrove', name='Canopy Grove', plasma='CanopyGrove',
    win=(17, 29, 19), view=(10, 20, 12), surf=(28, 44, 30), header=(22, 36, 24), text=(234, 240, 214), muted=(152, 172, 140),
    accent=GOLD, selbg=(206, 168, 62), seltext=(16, 24, 12), link=(236, 130, 96), visited=(210, 170, 230), pos=(130, 210, 110),
    neu=(240, 200, 80), neg=(236, 80, 60), hover=(206, 168, 62), comp_bg=(240, 242, 222), comp_text=(20, 36, 20), icons='breeze-dark',
    solid='#13221a', line=GOLD)
GLADE = dict(key='glade', label='Glade (light)', id='CanopyGlade', name='Canopy Glade', plasma='CanopyGlade',
    win=(240, 242, 222), view=(250, 252, 240), surf=(226, 232, 204), header=(232, 238, 210), text=(20, 36, 20), muted=(90, 110, 80),
    accent=(150, 110, 20), selbg=(150, 110, 20), seltext=(255, 255, 255), link=(180, 50, 40), visited=(120, 60, 140), pos=(40, 120, 40),
    neu=(180, 120, 0), neg=(190, 40, 30), hover=(150, 110, 20), comp_bg=(17, 29, 19), comp_text=(234, 240, 214), icons='breeze',
    solid='#b9d08a', line=(150, 110, 20))
VARIANTS = (GROVE, GLADE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is GROVE:
        ansi = [((36, 54, 38), (106, 126, 100)), ((236, 90, 66), (250, 140, 110)), ((130, 210, 110), (176, 230, 150)), ((236, 196, 90), (250, 220, 150)),
                ((110, 160, 220), (160, 196, 236)), ((200, 130, 200), (226, 170, 226)), ((90, 196, 170), (150, 226, 206)), ((214, 222, 196), (250, 252, 240))]
    else:
        ansi = [((20, 36, 20), (90, 110, 80)), ((180, 40, 30), (210, 70, 56)), ((40, 110, 40), (60, 140, 56)), ((150, 104, 0), (180, 134, 20)),
                ((30, 80, 150), (56, 106, 180)), ((120, 50, 130), (150, 80, 160)), ((20, 110, 100), (40, 140, 126)), ((190, 196, 170), (255, 255, 246))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ ornaments
def frond(x, y, length, ang, cols, a=1.0, leaflets=6):
    """a fern frond: a curved stem with paired leaflets that shrink toward the tip"""
    out = []
    ca, sa = math.cos(ang), math.sin(ang)
    for i in range(leaflets):
        t = (i + 1) / (leaflets + 1)
        px, py = x + ca * length * t, y + sa * length * t
        L = length * 0.32 * (1 - t * 0.7)
        for s in (1, -1):
            la = ang + s * 1.0
            tx, ty = px + math.cos(la) * L, py + math.sin(la) * L
            mx, my = px + math.cos(la) * L * 0.5 - math.sin(la) * L * 0.18 * s, py + math.sin(la) * L * 0.5 + math.cos(la) * L * 0.18 * s
            out.append(path(f'M{px:.2f},{py:.2f} Q{mx:.2f},{my:.2f} {tx:.2f},{ty:.2f} Q{(px + tx) / 2 + math.sin(la) * L * 0.12 * s:.2f},{(py + ty) / 2 - math.cos(la) * L * 0.12 * s:.2f} {px:.2f},{py:.2f} Z',
                            hexp(cols[i % 2], a)))
    out.append(f'<path d="M{x:.2f},{y:.2f} L{x + ca * length:.2f},{y + sa * length:.2f}" style="fill:none;stroke:{hx(cols[1])};stroke-opacity:{a};stroke-width:1.2"/>')
    return out
def bird(x, y, s, a=1.0):
    """a red bird in flight: body, raised wing, forked tail"""
    return [path(f'M{x},{y} q{6*s},{-3*s} {12*s},{-1*s} l{4*s},{-2*s} l{-2*s},{3*s} q{-6*s},{4*s} {-14*s},{2*s} Z', hexp(BIRD, a)),
            path(f'M{x + 5*s},{y - 2*s} q{-2*s},{-7*s} {3*s},{-10*s} q{0},{6*s} {2*s},{9*s} Z', hexp((240, 96, 60), a)),
            path(f'M{x},{y} l{-6*s},{-2*s} l{2*s},{2*s} l{-5*s},{2*s} Z', hexp(BIRD, a))]
def corner_fronds(dark, r=1.0):
    cols = (FERN, FERN2) if dark else ((96, 150, 70), (60, 110, 50))
    def ex(n, x, y, w_, h_):
        if n == 'topleft': return frond(x + 3, y + 3, 18 * r, 0.75, cols)
        if n == 'bottomright': return frond(x + w_ - 3, y + h_ - 3, 18 * r, 0.75 + math.pi, cols)
        return []
    return ex

# ------------------------------------------------------------------ plasma styles: gold double rules, fern corners
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is GROVE
    G = hexp(P['line'], 0.95)
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.97), line=G, lw=1.6, margins=m,
                               extra=chain(lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 4, hexp(P['line'], 0.45)), corner_fronds(dark)),
                               shadow=(18, r, 0.5 if dark else 0.2, 4, (10, 30, 10)))
    return dict(
        dialog=box(8, 18, (20, 20, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(8, 8, 0, 0), fill=cls('Background', 0.96), line=G, lw=1.6, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 1.5, w_, 1.5, G)] if n.startswith('bottom') else [], margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 8, 8), fill=cls('Background', 0.96), line=G, lw=1.6, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1.5, G)] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=box(10, 16, (18, 5, 18, 5)),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.97), line=G, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(10, 20, (24, 24, 24, 22)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=4, fill=cls('Highlight', 0.15)), focus=dict(r=4, line=cls('Highlight'), lw=1),
                      selected=dict(r=4, fill=cls('Highlight', 0.36)), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.46))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=14, line=hexp(P['line']), lw=1.6, fill=hexp(P['line'], 0.12),
                          extra=pill_extra(side, hexp(BIRD), 2.5, 3)),
            'hover': dict(borders=task_borders(side, 10, 9), r=14, line=hexp(P['line'], 0.45), lw=1.2),
            'attention': dict(borders=task_borders(side, 10, 9), r=14, fill=cls('NeutralText', 0.35)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(P['line'], 0.5), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Gold double rules and fern fronds in the corners.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a red bird and a frond by the title; ring-and-gem buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is GROVE
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 12, BH=32 + 2 + 12, rtop=8,
             shadow=(24, 0.55 if dark else 0.22, 0.1, 6, (10, 30, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (8 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (8 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 5, x1 - x0, 1, hexp(P['line'], 0.6 * a)), rect(x0, by0 + TT - 2.5, x1 - x0, 1.5, hexp(P['line'], a))]
        if nn == 'topleft':
            out += frond(bx0 + 6, by0 + TT - 7, 22, -0.55, (FERN, FERN2) if dark else ((96, 150, 70), (60, 110, 50)), a)
            out += bird(bx0 + 30, by0 + 20, 1.2, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=8, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        gem = BIRD if kind == 'close' else ((90, 170, 80) if kind in ('maximize', 'restore') else (80, 150, 200))
        out = [f'<circle cx="{cx}" cy="{cy}" r="8" style="fill:none;stroke:{hx(P["line"])};stroke-opacity:{op};stroke-width:2"/>',
               f'<path d="M{cx},{cy - (5 if (hov or prs) else 3.5)} L{cx + (4 if (hov or prs) else 3)},{cy} L{cx},{cy + (5 if (hov or prs) else 3.5)} L{cx - (4 if (hov or prs) else 3)},{cy} Z" style="fill:{hx(gem)};fill-opacity:{op}"/>']
        if hov or prs: out.append(f'<circle cx="{cx}" cy="{cy}" r="10.5" style="fill:none;stroke:{hx(P["line"])};stroke-opacity:0.45;stroke-width:1"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'), rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 4, (60, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A red bird and a fern by the title, gold rules; ring-and-gem buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.canopy.{P['key']}.desktop", P['name'], 'Jungle greens, fern fronds, red birds and gold serif.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(GOLD if P is GROVE else P['text']), hx(BIRD), 'CANOPY', 'the old tree wakes', 'Cinzel', 'bar', letter=10, weight='Font.DemiBold', size=56))

install_widget(HERE, PKG, 'org.kde.canopy.ring')
write_env(ROOT, 'Canopy', 'canopy', VARIANTS, 'grove', 'dark=grove light=glade night=grove day=glade',
          lambda P: P['plasma'], widgets='org.kde.canopy.ring@120,100,440,480',
          extra={'WM_FONT': 'Cinzel,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
