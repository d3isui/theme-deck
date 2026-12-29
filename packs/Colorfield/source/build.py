"""Colorfield — soft-edged rectangles of colour that seem to breathe. The window title sits on a feathered band of
colour; the panel glows at its edges like paint bleeding into the ground. Light 'Saffron' (yellow and orange on a red
ground) and dark 'Chapel' (maroon and near-black)."""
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
SAFFRON = dict(key='saffron', label='Saffron (light)', id='ColorfieldSaffron', name='Colorfield Saffron', plasma='ColorfieldSaffron',
    win=(247, 239, 226), view=(252, 247, 238), surf=(240, 228, 210), header=(247, 239, 226), text=(66, 28, 18), muted=(146, 108, 90),
    accent=(214, 96, 40), selbg=(200, 80, 40), seltext=(255, 248, 238), link=(150, 60, 30), visited=(140, 50, 80), pos=(100, 130, 50),
    neu=(206, 140, 30), neg=(190, 50, 40), hover=(214, 96, 40), comp_bg=(40, 18, 20), comp_text=(240, 226, 214), icons='breeze',
    band=(236, 150, 64), band_in=(240, 214, 182), title=(70, 26, 14), title_in=(150, 110, 90), glow=(236, 120, 50),
    ground=(206, 76, 42), rects=[(244, 194, 82), (198, 58, 38), (236, 132, 54)], btn=[(196, 62, 40), (240, 190, 80), (120, 40, 28)])
CHAPEL = dict(key='chapel', label='Chapel (dark)', id='ColorfieldChapel', name='Colorfield Chapel', plasma='ColorfieldChapel',
    win=(27, 17, 19), view=(21, 13, 15), surf=(38, 25, 27), header=(27, 17, 19), text=(238, 224, 212), muted=(160, 136, 128),
    accent=(178, 64, 58), selbg=(140, 40, 44), seltext=(250, 236, 228), link=(220, 150, 130), visited=(214, 150, 180), pos=(160, 180, 120),
    neu=(222, 160, 90), neg=(226, 90, 80), hover=(178, 64, 58), comp_bg=(247, 239, 226), comp_text=(66, 28, 18), icons='breeze-dark',
    band=(118, 32, 40), band_in=(50, 26, 28), title=(246, 230, 218), title_in=(150, 120, 112), glow=(140, 30, 40),
    ground=(66, 20, 28), rects=[(34, 12, 18), (124, 34, 42), (48, 15, 22)], btn=[(196, 74, 56), (150, 60, 48), (70, 26, 30)])
VARIANTS = (SAFFRON, CHAPEL)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CHAPEL:
        ansi = [((48, 30, 32), (128, 104, 98)), ((226, 96, 84), (240, 140, 126)), ((160, 180, 120), (196, 210, 160)), ((222, 170, 96), (240, 200, 140)),
                ((150, 150, 210), (186, 186, 232)), ((206, 130, 170), (230, 170, 200)), ((130, 180, 176), (170, 210, 204)), ((214, 200, 190), (250, 240, 232))]
    else:
        ansi = [((66, 28, 18), (146, 108, 90)), ((184, 46, 34), (214, 80, 60)), ((90, 120, 40), (120, 150, 66)), ((176, 110, 14), (206, 140, 40)),
                ((70, 80, 160), (100, 110, 190)), ((150, 50, 100), (180, 84, 130)), ((40, 116, 120), (70, 146, 150)), ((214, 196, 176), (255, 250, 242))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ a soft-edged band, as stacked translucent rectangles
def feather_rows(x, y, w_, h_, rgb, a, edge=10, step=2):
    """horizontal rows whose opacity rises from the band's top and bottom edges into its middle"""
    out = []
    for k in range(0, int(h_), step):
        t = min(k + step / 2, h_ - k - step / 2) / edge
        al = a * (0.5 - 0.5 * math.cos(math.pi * min(1, max(0, t))))
        if al > 0.003: out.append(rect(x, y + k, w_, step, hexp(rgb, al)))
    return out
def feather_cells(x, y, w_, h_, rgb, a, side, edge=10, hedge=14, step=2):
    """the band's ends: rows times a horizontal fade toward `side` ('l' or 'r')"""
    out = []
    for i in range(0, int(w_), step):
        u = (i + step / 2) / hedge if side == 'l' else (w_ - i - step / 2) / hedge
        fu = 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, u)))
        if fu < 0.01: continue
        for k in range(0, int(h_), step):
            t = min(k + step / 2, h_ - k - step / 2) / edge
            al = a * fu * (0.5 - 0.5 * math.cos(math.pi * min(1, max(0, t))))
            if al > 0.003: out.append(rect(x + i, y + k, step, step, hexp(rgb, al)))
    return out

# ------------------------------------------------------------------ plasma styles: cards that glow at the edges like bleeding paint
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def look_for(P):
    gl = P['glow']
    card = lambda r, m, fill=0.98, a=0.30: dict(borders=(r + 2,) * 4, r=r, fill=cls('Background', fill), margins=m, shadow=(26, r, a, 0, gl))
    return dict(
        dialog=card(4, (18, 18, 18, 18), 0.99, 0.28),
        header=dict(header=dict(borders=(6, 6, 6, 2), r=(4, 4, 0, 0), fill=cls('Background', 0.99), margins=(18, 18, 18, 14),
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, cls('Highlight', 0.25))] if n.startswith('bottom') else []),
                    footer=dict(borders=(6, 2, 6, 6), r=(0, 0, 4, 4), fill=cls('Background', 0.99), margins=(18, 14, 18, 18))),
        panel=card(6, (12, 5, 12, 5), 0.97, 0.45),
        tooltip=card(3, (12, 8, 12, 8), 0.99, 0.2),
        widget=card(4, (22, 20, 22, 20), 0.94, 0.30),
        viewitem=dict(borders=(4, 4, 4, 4), margins=(10, 5, 10, 5),
                      hover=dict(r=3, fill=cls('Highlight', 0.12)), focus=dict(r=3, line=cls('Highlight', 0.6)),
                      selected=dict(r=3, fill=cls('Highlight', 0.38)), **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.46))}),
        task_pad=(4, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 8)),
            'focus': dict(borders=task_borders(side, 10, 8), r=4, fill=cls('Highlight', 0.42)),
            'hover': dict(borders=task_borders(side, 10, 8), r=4, fill=cls('Highlight', 0.15)),
            'attention': dict(borders=task_borders(side, 10, 8), r=4, fill=cls('NeutralText', 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 8), r=4, fill=INK(0.04)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Soft cards that glow at the edges like paint bleeding into the ground.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: the title on a feathered band of colour; soft square buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is CHAPEL
    TT = 40
    g = dict(PL=26, PR=26, PT=18, PB=36, TT=TT, BORD=1, TLW=26 + 28, TRW=26 + 28, BH=36 + 1 + 8, rtop=0,
             shadow=(28, 0.6 if dark else 0.16, 0.3 if dark else 0.08, 8, (0, 0, 0) if dark else (120, 50, 20)))
    BY, BH_ = 5, TT - 10   # the band inside the title area
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        col = P['band'] if active else P['band_in']
        a = 0.92
        if nn == 'top': return feather_rows(bx0, by0 + BY, bw, BH_, col, a)
        if nn == 'topleft': return feather_cells(bx0 + 4, by0 + BY, bw - 4, BH_, col, a, 'l')
        if nn == 'topright': return feather_cells(bx0, by0 + BY, bw - 4, BH_, col, a, 'r')
        return []
    painter = std_body(P, g, fill=hexp(P['win']), line=None, rtop=0, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else 1
        col = {'close': P['btn'][0], 'maximize': P['btn'][1], 'restore': P['btn'][1], 'minimize': P['btn'][2]}.get(kind, P['btn'][2])
        if dim: col = mix(col, P['band_in'], 0.6)
        if hov: col = mix(col, (255, 255, 255), 0.15)
        if prs: col = mix(col, (0, 0, 0), 0.15)
        out = []
        for i in range(5):   # a soft square: five layers, each smaller and stronger
            ins = 3 + i * 1.6
            out.append(f'<rect x="{ins}" y="{ins}" width="{bw-2*ins}" height="{bh-2*ins}" rx="2" style="fill:{hx(col)};fill-opacity:{0.40*op}"/>')
        if hov or prs:
            cx, cy = bw / 2, bh / 2
            ink = '#fff6ec' if (kind != 'maximize' or P is CHAPEL) else '#461a0e'
            G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'maximize': f'M{cx-3.5},{cy-2.5} L{cx+3.5},{cy-2.5} M{cx-3.5},{cy+2.5} L{cx+3.5},{cy+2.5}',
                 'restore': f'M{cx-3.5},{cy} L{cx+3.5},{cy}', 'minimize': f'M{cx-3.5},{cy+2} L{cx+3.5},{cy+2}'}.get(kind)
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{ink};stroke-width:1.5;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(28, 28))
    aurorae_rc(AU, P['id'], rc_general(P['title'], P['title_in'], 'Center'),
               rc_layout(g, (6, 6), (14, 14), 28, 28, 28, 4, (16, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'The title on a feathered band of colour; soft square buttons')

# ------------------------------------------------------------------ wallpaper: soft rectangles floating on a ground
def wall(P):
    def make(W, H):
        s_ = H / 1440
        q = 4; w_, h_ = W // q, H // q
        rng = np.random.default_rng(64)
        def noise(sc, sx=1.0, sy=1.0):
            n = rng.normal(0, 1, (max(2, int(h_ / sc / sy)), max(2, int(w_ / sc / sx)))).astype(np.float32)
            return cv2.GaussianBlur(cv2.resize(n, (w_, h_), interpolation=cv2.INTER_CUBIC), (0, 0), 2)
        img = np.zeros((h_, w_, 3), np.float32) + np.array(P['ground'], np.float32)
        img *= (1 + 0.03 * noise(40))[..., None]
        boxes = [(0.07, 0.06, 0.93, 0.50), (0.07, 0.535, 0.93, 0.585), (0.07, 0.615, 0.93, 0.93)]
        for (x0, y0, x1, y1), col in zip(boxes, P['rects']):
            m = np.zeros((h_, w_), np.float32); m[int(y0 * h_):int(y1 * h_), int(x0 * w_):int(x1 * w_)] = 1
            m = cv2.GaussianBlur(m, (0, 0), 9 * s_)
            m = np.clip((m - 0.5 + 0.06 * noise(18) + 0.025 * noise(5)) / 0.6 + 0.5, 0, 1)        # ragged, breathing edges
            # a halo where the colour bleeds into the ground
            halo = cv2.GaussianBlur(m, (0, 0), 16 * s_)
            img = img * (1 + 0.06 * halo[..., None])
            c = np.array(col, np.float32)[None, None, :] * (1 + 0.035 * noise(20, 5, 1) + 0.015 * noise(4, 8, 1))[..., None]   # horizontal scumbles
            img = img * (1 - m[..., None] * 0.94) + c * m[..., None] * 0.94
        img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
        img += np.random.default_rng(2).normal(0, 2.2, (H, W, 1))
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.colorfield.{P['key']}.desktop", P['name'], 'Soft rectangles of colour that breathe.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(hx(P['ground']), hx(P['rects'][0] if P is SAFFRON else (238, 224, 212)), hx(P['rects'][2] if P is SAFFRON else P['band']),
                   'colorfield', 'stretching the canvas', 'Bodoni Moda', 'bar', letter=4, weight='Font.Medium', size=52))

install_widget(HERE, PKG, 'org.kde.colorfield.number')
write_env(ROOT, 'Colorfield', 'colorfield', VARIANTS, 'saffron', 'light=saffron dark=chapel day=saffron night=chapel maroon=chapel', lambda P: P['plasma'],
          widgets='org.kde.colorfield.number@140,100,380,520',
          extra={'WM_FONT': 'Bodoni Moda,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
