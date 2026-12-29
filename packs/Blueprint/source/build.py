"""Blueprint — drafting vellum and cyanotype: double-ruled frames, registration ticks, drafted buttons,
graph-paper widgets, an architect's hand for titles. Light 'Vellum', dark 'Cyanotype'."""
import sys, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
VELLUM = dict(key='vellum', label='Vellum (light)', id='BlueprintVellum', name='Blueprint Vellum',
    win=(234, 239, 242), view=(246, 248, 249), surf=(222, 230, 236), header=(234, 239, 242), text=(20, 50, 94), muted=(96, 120, 150),
    accent=(28, 86, 166), selbg=(28, 84, 160), seltext=(255, 255, 255), link=(28, 86, 166), visited=(110, 70, 160), pos=(36, 118, 88),
    neu=(186, 118, 18), neg=(196, 52, 40), hover=(28, 86, 166), comp_bg=(16, 48, 92), comp_text=(232, 240, 248), icons='breeze',
    ink=(20, 50, 94), paper=(234, 239, 242), grid=0.07)
CYANOTYPE = dict(key='cyanotype', label='Cyanotype (dark)', id='BlueprintCyanotype', name='Blueprint Cyanotype',
    win=(16, 50, 96), view=(12, 41, 82), surf=(26, 64, 114), header=(16, 50, 96), text=(232, 240, 248), muted=(150, 178, 210),
    accent=(232, 240, 248), selbg=(232, 240, 248), seltext=(16, 50, 96), link=(176, 214, 255), visited=(210, 190, 255), pos=(150, 224, 186),
    neu=(255, 212, 120), neg=(255, 136, 112), hover=(176, 214, 255), comp_bg=(234, 239, 242), comp_text=(20, 50, 94), icons='breeze-dark',
    ink=(232, 240, 248), paper=(16, 50, 96), grid=0.10)
VARIANTS = (VELLUM, CYANOTYPE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is VELLUM:
        ansi = [((20, 50, 94), (96, 120, 150)), ((196, 52, 40), (226, 92, 70)), ((36, 118, 88), (60, 150, 112)), ((176, 112, 14), (210, 150, 40)),
                ((28, 86, 166), (70, 126, 200)), ((110, 70, 160), (146, 110, 196)), ((20, 120, 150), (60, 160, 186)), ((190, 202, 212), (250, 252, 253))]
    else:
        ansi = [((12, 34, 70), (90, 120, 160)), ((255, 136, 112), (255, 176, 156)), ((150, 224, 186), (190, 240, 210)), ((255, 212, 120), (255, 230, 170)),
                ((150, 196, 255), (196, 224, 255)), ((210, 176, 255), (230, 210, 255)), ((130, 220, 240), (180, 236, 248)), ((200, 214, 232), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: double rules, registration ticks, graph paper
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def ticks(n, x, y, w_, h_, L=7):
    """registration ticks that overshoot each corner, like a drafted frame"""
    out = []
    if n == 'topleft': out += [rect(x, y + 3, L, 1, INK(0.7)), rect(x + 3, y, 1, L, INK(0.7))]
    if n == 'topright': out += [rect(x + w_ - L, y + 3, L, 1, INK(0.7)), rect(x + w_ - 4, y, 1, L, INK(0.7))]
    if n == 'bottomleft': out += [rect(x, y + h_ - 4, L, 1, INK(0.7)), rect(x + 3, y + h_ - L, 1, L, INK(0.7))]
    if n == 'bottomright': out += [rect(x + w_ - L, y + h_ - 4, L, 1, INK(0.7)), rect(x + w_ - 4, y + h_ - L, 1, L, INK(0.7))]
    return out
def drawn(n, x, y, w_, h_):
    """outer hairline 3px in from the edge + a second rule 3px further in"""
    return ticks(n, x, y, w_, h_) + inner_line(n, x, y, w_, h_, 0, 3, INK(0.75)) + inner_line(n, x, y, w_, h_, 0, 6, INK(0.30))
def grid(n, x, y, w_, h_):
    if n != 'center': return []
    out = []
    for k in range(0, int(w_), 8): out.append(rect(x + k, y, 1, h_, INK(0.06)))
    for k in range(0, int(h_), 8): out.append(rect(x, y + k, w_, 1, INK(0.06)))
    return out
box = lambda m, fill=0.97, extra=None: dict(borders=(12, 12, 12, 12), r=0, fill=cls('Background', fill), extra=chain(drawn, *(extra or [])), margins=m)
look = dict(
    dialog=box((14, 14, 14, 14)),
    header=dict(header=dict(borders=(12, 12, 12, 3), r=0, fill=cls('Background', 0.97),
                            extra=lambda n, x, y, w_, h_: (drawn(n, x, y, w_, h_ + 8) if not n.startswith('bottom') else [rect(x + (6 if n == 'bottomleft' else 0), y + h_ - 1, w_ - (6 if n != 'bottom' else 0), 1, INK(0.75))]),
                            margins=(14, 14, 14, 14)),
                footer=dict(borders=(12, 3, 12, 12), r=0, fill=cls('Background', 0.97),
                            extra=lambda n, x, y, w_, h_: ([rect(x + (6 if n == 'topleft' else 0), y, w_ - (6 if n != 'top' else 0), 1, INK(0.75))] if n.startswith('top') else drawn(n, x, y - 8, w_, h_ + 8)),
                            margins=(14, 14, 14, 14))),
    panel=dict(borders=(12, 12, 12, 12), r=0, fill=cls('Background', 0.96), extra=drawn, margins=(10, 3, 10, 3)),
    tooltip=dict(borders=(8, 8, 8, 8), r=0, fill=cls('Background', 0.98), line=INK(0.75), margins=(10, 7, 10, 7)),
    widget=dict(borders=(12, 12, 12, 12), r=0, fill=cls('Background', 0.90), extra=chain(drawn, grid), margins=(18, 18, 18, 18), tile_center=True),
    viewitem=dict(borders=(6, 6, 6, 6), margins=(9, 5, 9, 5),
                  hover=dict(r=0, line=INK(0.35)), focus=dict(r=0, line=INK(0.6)),
                  selected=dict(r=0, fill=cls('Highlight', 0.16), line=cls('Highlight', 0.8)),
                  **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.24), line=cls('Highlight'))}),
    task_pad=(5, 3),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 10, 8), extra=pill_extra(side, INK(0.35), 1, 2)),
        'focus': dict(borders=task_borders(side, 10, 8), r=0, fill=cls('Highlight', 0.10), line=INK(0.8), extra=pill_extra(side, INK(), 2, 2)),
        'hover': dict(borders=task_borders(side, 10, 8), r=0, line=INK(0.45)),
        'attention': dict(borders=task_borders(side, 10, 8), r=0, line=cls('NegativeText'), fill=cls('NegativeText', 0.10)),
        'minimized': dict(borders=task_borders(side, 10, 8), extra=pill_extra(side, INK(0.25), 1, 2)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Blueprint'
STYLE_SVGS = style_pack(DT, 'Blueprint', 'Blueprint', 'Double-ruled drafting frames and graph paper. Follows your colour scheme.', stylemap(VELLUM), look)

# ------------------------------------------------------------------ aurorae: drafted title strip, circled symbols
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=12, PR=12, PT=10, PB=14, TT=34, BORD=2, TLW=12 + 40, TRW=12 + 12, BH=14 + 2 + 6, rtop=0,
             shadow=(14, 0.22 if P is VELLUM else 0.45, 0.10, 4, (10, 26, 50)))
    ink = P['ink']
    def extras(n, active, bx0, by0, bw, bh, P=P, ink=ink):
        a = 1.0 if active else 0.5
        out = []
        if n.startswith('max-'): n = n[4:]
        top = n in ('topleft', 'top', 'topright')
        if top:
            out.append(rect(bx0, by0 + 34 - 1, bw, 1, hexp(ink, 0.8 * a)))                 # title rule
            out.append(rect(bx0, by0 + 34 - 4, bw, 1, hexp(ink, 0.25 * a)))                # second rule
        if n == 'topleft':
            out.append(rect(bx0 + 30, by0 + 4, 1, 26, hexp(ink, 0.35 * a)))                # title-block cell divider
            out.append(f'<path d="M{bx0+9},{by0+17} L{bx0+21},{by0+17} M{bx0+15},{by0+11} L{bx0+15},{by0+23}" style="fill:none;stroke:{hx(ink)};stroke-opacity:{0.8*a};stroke-width:1"/>')
            out.append(f'<circle cx="{bx0+15}" cy="{by0+17}" r="4" style="fill:none;stroke:{hx(ink)};stroke-opacity:{0.8*a};stroke-width:1"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, ink=ink: hexp(ink, 0.9 if a else 0.45), rtop=0, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def sym(kind, st, bw, bh, P=P, ink=ink):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.3 if st.startswith('deactivated') else (0.5 if dim else 0.95)
        fg = hx(P['paper']) if (hov or prs) else hx(ink)
        out = []
        if hov or prs:
            fillc = P['neg'] if kind == 'close' else ink
            out.append(f'<circle cx="{cx}" cy="{cy}" r="9" style="fill:{hx(fillc)};fill-opacity:{0.85 if prs else 1}"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="9" style="fill:none;stroke:{hx(ink)};stroke-width:1;stroke-opacity:{op}"/>')
        G = {'close': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy+3.5} M{cx+3.5},{cy-3.5} L{cx-3.5},{cy+3.5}',
             'minimize': f'M{cx-4},{cy} L{cx+4},{cy}',
             'maximize': f'M{cx-4},{cy-4} L{cx+4},{cy-4} L{cx+4},{cy+4} L{cx-4},{cy+4} Z',
             'restore': f'M{cx-4},{cy-2} L{cx+2},{cy-2} L{cx+2},{cy+4} L{cx-4},{cy+4} Z M{cx-2},{cy-4} L{cx+4},{cy-4} L{cx+4},{cy+2}',
             'keepabove': f'M{cx-4},{cy+2} L{cx},{cy-2} L{cx+4},{cy+2}', 'keepbelow': f'M{cx-4},{cy-2} L{cx},{cy+2} L{cx+4},{cy-2}',
             'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-4},{cy-2} L{cx+4},{cy-2}', 'help': f'M{cx},{cy+3} L{cx},{cy+4} M{cx},{cy+1} L{cx},{cy-1} L{cx+2},{cy-3} L{cx-2},{cy-4}'}[kind]
        out.append(f'<path d="{G}" style="fill:none;stroke:{fg};stroke-width:1.2;stroke-linecap:square;stroke-opacity:{1 if (hov or prs) else op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, sym, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['ink'], P['muted'], 'Center'),
               rc_layout(g, (6, 6), (10, 10), 22, 22, 22, 5, (36, 10)))
    aurorae_meta(AU, P['id'], P['name'], 'Drafted title strip with a title-block cell and circled symbols')

# ------------------------------------------------------------------ wallpaper: graph paper + a drafted part
import cv2
def wall(P):
    def make(W, H):
        s_ = H / 1440
        paper = np.array(P['paper'], np.float32); ink = np.array(P['ink'], np.float32)
        img = np.zeros((H, W, 3), np.float32) + paper
        if P is CYANOTYPE:   # uneven exposure
            Y, X = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32)
            n = cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (H // 8, W // 8)).astype(np.float32), (0, 0), 18)
            img += cv2.resize(n * 40, (W, H))[..., None] * np.array((0.3, 0.5, 0.9))
        img = np.clip(img, 0, 255).astype(np.uint8)
        def col(a): return [int(v) for v in (paper * (1 - a) + ink * a)]
        minor, major = int(24 * s_), int(120 * s_)
        for x in range(0, W, minor): cv2.line(img, (x, 0), (x, H), col(P['grid']), 1)
        for y in range(0, H, minor): cv2.line(img, (0, y), (W, y), col(P['grid']), 1)
        for x in range(0, W, major): cv2.line(img, (x, 0), (x, H), col(P['grid'] * 2.2), 1)
        for y in range(0, H, major): cv2.line(img, (0, y), (W, y), col(P['grid'] * 2.2), 1)
        L = col(0.85); T = max(1, int(2 * s_)); AA = cv2.LINE_AA
        cx, cy = int(0.62 * W), int(0.46 * H)
        R = int(300 * s_)
        # a flanged wheel: rims, bolt circle, keyway, centre lines
        cv2.circle(img, (cx, cy), R, L, T, AA); cv2.circle(img, (cx, cy), int(R * 0.78), L, max(1, T // 2), AA)
        cv2.circle(img, (cx, cy), int(R * 0.30), L, T, AA)
        for k in range(8):
            a = k * np.pi / 4
            cv2.circle(img, (int(cx + np.cos(a) * R * 0.55), int(cy + np.sin(a) * R * 0.55)), int(R * 0.07), L, max(1, T // 2), AA)
        dash = col(0.5)
        for t in range(-R - 60, R + 60, 28):
            cv2.line(img, (cx + t, cy), (cx + t + 16, cy), dash, 1, AA); cv2.line(img, (cx, cy + t), (cx, cy + t + 16), dash, 1, AA)
        cv2.circle(img, (cx, cy), int(R * 0.55), dash, 1, AA)
        # dimension line under it
        yd = cy + R + int(70 * s_)
        cv2.line(img, (cx - R, yd), (cx + R, yd), L, 1, AA)
        for xe, sgn in ((cx - R, 1), (cx + R, -1)):
            cv2.line(img, (xe, yd - int(40 * s_)), (xe, yd + int(12 * s_)), L, 1, AA)
            cv2.fillPoly(img, [np.array([(xe, yd), (xe + sgn * int(16 * s_), yd - int(5 * s_)), (xe + sgn * int(16 * s_), yd + int(5 * s_))])], L, AA)
        cv2.putText(img, f'{2 * 300} mm', (cx - int(60 * s_), yd - int(12 * s_)), cv2.FONT_HERSHEY_SIMPLEX, 0.9 * s_, L, 1, AA)
        # side elevation, left
        x0, y0, ww, hh = int(0.18 * W), int(0.30 * H), int(380 * s_), int(520 * s_)
        cv2.rectangle(img, (x0, y0), (x0 + ww, y0 + hh), L, T, AA)
        cv2.rectangle(img, (x0 + int(60 * s_), y0 - int(40 * s_)), (x0 + ww - int(60 * s_), y0), L, T, AA)
        for k in range(1, 6): cv2.line(img, (x0, y0 + k * hh // 6), (x0 + ww, y0 + k * hh // 6), col(0.35), 1, AA)
        cv2.putText(img, 'SECTION A-A', (x0, y0 + hh + int(40 * s_)), cv2.FONT_HERSHEY_SIMPLEX, 0.9 * s_, L, 1, AA)
        return Image.fromarray(img)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.blueprint.{P['key']}.desktop", P['name'], 'Drafting vellum and cyanotype.', P['id'], 'Blueprint', P['id'], P['icons'],
        splash_qml(hx(P['paper']), hx(P['ink']), hx(P['ink']), 'BLUEPRINT', 'SHEET 1 OF 1', 'Architects Daughter', 'blocks', letter=8, weight='Font.Normal', size=46))

install_widget(HERE, PKG, 'org.kde.blueprint.schematic')
write_env(ROOT, 'Blueprint', 'blueprint', VARIANTS, 'cyanotype', 'light=vellum dark=cyanotype day=vellum night=cyanotype', lambda P: 'Blueprint',
          widgets='org.kde.blueprint.schematic@60,60,460,330',
          extra={'WM_FONT': 'Architects Daughter,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
