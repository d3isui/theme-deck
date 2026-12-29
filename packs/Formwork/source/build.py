"""Formwork — board-formed concrete, tie holes in a grid, and a single slit of light. Square concrete cards with tie
holes in their corners; window buttons are recessed holes that fill with light on hover; the focused app is marked by a
slit of light. Light 'Noon' and dark 'Dusk'."""
import sys, os, math
import numpy as np
import cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
NOON = dict(key='noon', label='Noon (light)', id='FormworkNoon', name='Formwork Noon',
    win=(212, 210, 204), view=(226, 224, 219), surf=(198, 196, 190), header=(206, 204, 198), text=(34, 34, 34), muted=(104, 104, 100),
    accent=(206, 140, 52), selbg=(52, 52, 52), seltext=(240, 238, 232), link=(56, 78, 120), visited=(110, 70, 110), pos=(70, 120, 80),
    neu=(214, 150, 60), neg=(176, 70, 52), hover=(206, 140, 52), comp_bg=(38, 38, 38), comp_text=(226, 224, 218), icons='breeze',
    concrete=(196, 194, 188), light=(255, 246, 228), glow=(255, 226, 176), hole=(70, 70, 68))
DUSK = dict(key='dusk', label='Dusk (dark)', id='FormworkDusk', name='Formwork Dusk',
    win=(40, 40, 40), view=(31, 31, 31), surf=(52, 52, 52), header=(37, 37, 37), text=(226, 224, 218), muted=(140, 138, 132),
    accent=(244, 196, 120), selbg=(244, 196, 120), seltext=(28, 28, 28), link=(156, 182, 222), visited=(200, 160, 200), pos=(150, 196, 150),
    neu=(244, 196, 120), neg=(232, 120, 96), hover=(244, 196, 120), comp_bg=(212, 210, 204), comp_text=(34, 34, 34), icons='breeze-dark',
    concrete=(64, 63, 61), light=(255, 214, 140), glow=(255, 176, 90), hole=(14, 14, 14))
VARIANTS = (NOON, DUSK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is DUSK:
        ansi = [((56, 56, 56), (120, 120, 116)), ((232, 120, 96), (244, 160, 140)), ((150, 196, 150), (186, 220, 184)), ((244, 196, 120), (250, 220, 170)),
                ((140, 170, 220), (180, 200, 236)), ((200, 150, 200), (224, 186, 224)), ((130, 190, 190), (170, 214, 214)), ((206, 204, 198), (246, 244, 238))]
    else:
        ansi = [((34, 34, 34), (104, 104, 100)), ((168, 62, 44), (196, 96, 74)), ((60, 110, 70), (86, 140, 96)), ((168, 112, 30), (198, 142, 56)),
                ((50, 74, 130), (80, 104, 160)), ((112, 66, 112), (142, 96, 142)), ((44, 110, 116), (70, 140, 146)), ((176, 174, 168), (244, 242, 236))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: concrete cards with tie holes; a slit of light
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def tie_hole(cx, cy, r=2.6):
    """a recessed hole: a dark well with a lit lower lip"""
    return [f'<circle cx="{cx}" cy="{cy}" r="{r+0.8}" {cls("ViewBackground", 0.7).attrs()}/>',
            f'<circle cx="{cx}" cy="{cy-0.4}" r="{r}" {cls("Text", 0.55).attrs()}/>']
def holes(off):
    def ex(n, x, y, w_, h_):
        if n == 'topleft': return tie_hole(x + off, y + off)
        if n == 'topright': return tie_hole(x + w_ - off, y + off)
        if n == 'bottomleft': return tie_hole(x + off, y + h_ - off)
        if n == 'bottomright': return tie_hole(x + w_ - off, y + h_ - off)
        return []
    return ex
slab = lambda b, m, fill=0.99, off=8: dict(borders=(b,) * 4, r=0, fill=cls('Background', fill), line=INK(0.14), lw=1, margins=m, extra=holes(off),
                                           shadow=(18, 0, 0.22, 5, (0, 0, 0)))
INNER = {'t': 'b', 'b': 't', 'l': 'r', 'r': 'l'}
def column(face):
    """a bar on a screen edge: concrete, with a slit of light along the side facing the room"""
    side = {'north': 'b', 'south': 't', 'west': 'r', 'east': 'l', '': 't'}[face]
    def ex(n, x, y, w_, h_):
        if side == 'l' and n.endswith('left'): return [rect(x, y, 2, h_, cls('NeutralText')), rect(x + 2, y, 4, h_, cls('NeutralText', 0.12))]
        if side == 'r' and n.endswith('right'): return [rect(x + w_ - 2, y, 2, h_, cls('NeutralText')), rect(x + w_ - 6, y, 4, h_, cls('NeutralText', 0.12))]
        if side == 't' and n.startswith('top'): return [rect(x, y, w_, 2, cls('NeutralText')), rect(x, y + 2, w_, 4, cls('NeutralText', 0.12))]
        if side == 'b' and n.startswith('bottom'): return [rect(x, y + h_ - 2, w_, 2, cls('NeutralText')), rect(x, y + h_ - 6, w_, 4, cls('NeutralText', 0.12))]
        return []
    return dict(borders=(8, 8, 8, 8), r=0, fill=cls('Background', 0.99), extra=ex, margins=(5, 8, 5, 8) if side in 'lr' else (8, 5, 8, 5))
look = dict(
    dialog=slab(16, (20, 20, 20, 20)),
    header=dict(header=dict(borders=(16, 16, 16, 2), r=0, fill=cls('Background', 0.99), line=INK(0.14), lw=1, line_sides='ltr', margins=(20, 18, 20, 14),
                            extra=chain(holes(8), lambda n, x, y, w_, h_: [rect(x, y + h_ - 1, w_, 1, INK(0.16))] if n == 'bottom' else [])),
                footer=dict(borders=(16, 2, 16, 16), r=0, fill=cls('Background', 0.99), line=INK(0.14), lw=1, line_sides='lbr', margins=(20, 14, 20, 18),
                            extra=holes(8))),
    panel=column('east'), panel_by_loc={k: column(k) for k in ('north', 'south', 'west', 'east', '')},
    tooltip=dict(borders=(4, 4, 4, 4), r=0, fill=cls('Background', 0.99), line=INK(0.14), lw=1, margins=(12, 8, 12, 8), shadow=(14, 0, 0.2, 4, (0, 0, 0))),
    widget=slab(18, (24, 22, 24, 22), 0.96, 9),
    viewitem=dict(borders=(4, 4, 4, 4), margins=(10, 5, 10, 5),
                  hover=dict(r=0, fill=INK(0.06)), focus=dict(r=0, line=INK(0.4)),
                  selected=dict(r=0, fill=cls('Highlight', 0.22), extra=lambda n, x, y, w_, h_: [rect(x, y, 2, h_, cls('NeutralText'))] if n.endswith('left') else []),
                  **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.30))}),
    task_pad=(4, 4),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 10, 9)),
        'focus': dict(borders=task_borders(side, 10, 9), fill=INK(0.05),
                      extra=pill_extra(INNER[side], cls('NeutralText'), 2.5, 3, glow=[(0.22, 0, 6), (0.10, 0, 12)])),
        'hover': dict(borders=task_borders(side, 10, 9), fill=INK(0.06)),
        'attention': dict(borders=task_borders(side, 10, 9), fill=cls('NegativeText', 0.25)),
        'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(INNER[side], INK(0.25), 1.2, 4)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Formwork'
STYLE_SVGS = style_pack(DT, 'Formwork', 'Formwork', 'Concrete cards with tie holes and a slit of light. Follows your colour scheme.', stylemap(NOON), look)

# ------------------------------------------------------------------ aurorae: a concrete slab; tie holes at the title's ends; buttons are holes that fill with light
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is DUSK
    TT = 38
    g = dict(PL=22, PR=22, PT=14, PB=32, TT=TT, BORD=1, TLW=22 + 22, TRW=22 + 18, BH=32 + 1 + 8, rtop=0,
             shadow=(24, 0.6 if dark else 0.26, 0.32 if dark else 0.12, 7, (0, 0, 0)))
    def hole(cx, cy, active, P=P, r=3.0):
        a = 1 if active else 0.5
        return [f'<circle cx="{cx}" cy="{cy+0.6}" r="{r+0.9}" style="fill:{hx(mix(P["win"], (255, 255, 255), 0.35))};fill-opacity:{0.8*a}"/>',
                f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(P["hole"])};fill-opacity:{0.85*a}"/>']
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        out = []
        if nn == 'topleft': out += hole(bx0 + 12, by0 + TT / 2, active)
        if nn == 'topright': out += hole(bx0 + bw - 10, by0 + TT / 2, active)
        if nn in ('topleft', 'top', 'topright'):   # the board seam under the title
            out += [rect(bx0, by0 + TT - 2, bw, 1, hexp((0, 0, 0), 0.16 if active else 0.08)), rect(bx0, by0 + TT - 1, bw, 1, hexp((255, 255, 255), 0.10))]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp((0, 0, 0), 0.30 if a else 0.15), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        r = 7
        lightc = P['light'] if kind != 'close' else (255, 150, 110)
        out = [f'<circle cx="{cx}" cy="{cy+0.8}" r="{r+1.2}" style="fill:{hx(mix(P["win"], (255, 255, 255), 0.35))};fill-opacity:{0.8*op}"/>']
        if hov or prs:   # light pours into the hole
            out.append(f'<defs><radialGradient id="lg{kind}{st}" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stop-color="{hx(lightc)}"/>'
                       f'<stop offset="1" stop-color="{hx(mix(lightc, P["glow"], 0.6))}"/></radialGradient></defs>')
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{r+3}" style="fill:{hx(P["glow"])};fill-opacity:0.22"/>')
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:url(#lg{kind}{st});fill-opacity:{0.85 if prs else 1}"/>')
            G = {'close': f'M{cx-2.5},{cy-2.5} L{cx+2.5},{cy+2.5} M{cx+2.5},{cy-2.5} L{cx-2.5},{cy+2.5}', 'maximize': f'M{cx-2.5},{cy-2.5} L{cx+2.5},{cy-2.5} L{cx+2.5},{cy+2.5} L{cx-2.5},{cy+2.5} Z',
                 'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy+1} L{cx+3},{cy+1}'}.get(kind)
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:#2a2420;stroke-width:1.4;stroke-linecap:square"/>')
        else:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(P["hole"])};fill-opacity:{op}"/>')
            out.append(f'<path d="M{cx-r+1.2},{cy-1} A{r-1.2},{r-1.2} 0 0,1 {cx+r-1.2},{cy-1}" style="fill:none;stroke:#000000;stroke-opacity:{0.35*op};stroke-width:1.6"/>')
            if kind == 'close':   # a hint of warm light at the bottom of the close well
                out.append(f'<path d="M{cx-3.5},{cy+4} A4,2 0 0,0 {cx+3.5},{cy+4}" style="fill:none;stroke:{hx(lightc)};stroke-opacity:{0.6*op};stroke-width:1.2"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'),
               rc_layout(g, (7, 7), (14, 14), 24, 24, 24, 6, (24, 14)))
    aurorae_meta(AU, P['id'], P['name'], 'A concrete slab with tie holes; the buttons fill with light on hover')

# ------------------------------------------------------------------ wallpaper: a board-formed wall, tie holes, a slit of light
def wall(P):
    def make(W, H):
        s_ = H / 1440
        rng = np.random.default_rng(12)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        def nz(div, sig):
            n = rng.normal(0, 1, (max(2, H // div), max(2, W // div))).astype(np.float32)
            return cv2.GaussianBlur(cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), sig)
        c = np.array(P['concrete'], np.float32)
        tex = 1 + 0.018 * nz(60, 20 * s_) + 0.022 * nz(4, 1.2) + 0.03 * rng.normal(0, 1, (H, W)).astype(np.float32)
        # board panels: each a slightly different pour, with horizontal wood-grain imprint
        pw, ph = W / 4, H / 2
        tone = np.zeros((H, W), np.float32)
        for i in range(5):
            for j in range(2):
                tone[int(j * ph):int((j + 1) * ph), int(i * pw):int((i + 1) * pw)] = rng.uniform(-0.035, 0.035)
        grain = cv2.GaussianBlur(rng.normal(0, 1, (H // 3, W // 40)).astype(np.float32), (0, 0), 0.8)
        tex += tone + 0.012 * cv2.resize(grain, (W, H))
        img = c[None, None, :] * tex[..., None]
        # seams
        for i in range(1, 4):
            x = int(i * pw); img[:, x - 1:x + 1] *= 0.86; img[:, x + 1:x + 2] *= 1.05
        y = int(ph); img[y - 1:y + 1] *= 0.86; img[y + 1:y + 2] *= 1.05
        # tie holes, three across and two down in each panel
        for i in range(4):
            for j in range(2):
                for a in (0.2, 0.5, 0.8):
                    for b in (0.28, 0.72):
                        hx_, hy_ = int((i + a) * pw), int((j + b) * ph); r = int(11 * s_)
                        cv2.circle(img, (hx_, hy_ + int(2 * s_)), r + int(3 * s_), [float(v) * 1.08 for v in P['concrete']], -1, cv2.LINE_AA)
                        cv2.circle(img, (hx_, hy_), r, [float(v) for v in mix(P['hole'], P['concrete'], 0.25)], -1, cv2.LINE_AA)
        # the slit of light and its glow
        sx = W * 0.6625; sw = 7 * s_
        d = np.abs(xx - sx)
        slit = np.clip(1 - (d - sw) / (1.5 * s_), 0, 1)
        glow = np.exp(-(d / (W * (0.035 if P is NOON else 0.06)))) * (0.35 if P is NOON else 0.9)
        light = np.array(P['light'], np.float32); gl = np.array(P['glow'], np.float32)
        img = img * (1 + glow[..., None] * (gl / 255 - 0.2) * (0.6 if P is NOON else 1.6))
        img = img * (1 - slit[..., None]) + light[None, None, :] * slit[..., None]
        if P is DUSK:   # the rest of the room falls into darkness
            img *= (0.55 + 0.45 * np.exp(-((xx - sx) / (W * 0.45)) ** 2))[..., None]
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.formwork.{P['key']}.desktop", P['name'], 'Board-formed concrete and a slit of light.', P['id'], 'Formwork', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['text']), hx(P['accent']), 'formwork', 'curing', 'Space Grotesk', 'bar', letter=8, weight='Font.Medium', size=40))

install_widget(HERE, PKG, 'org.kde.formwork.light')
write_env(ROOT, 'Formwork', 'formwork', VARIANTS, 'noon', 'light=noon dark=dusk day=noon night=dusk concrete=noon', lambda P: 'Formwork',
          widgets='org.kde.formwork.light@140,100,480,360',
          extra={'WM_FONT': 'Space Grotesk,10,-1,5,500,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
