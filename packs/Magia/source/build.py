"""Magia — magical-girl pastels with a darker labyrinth underneath: scalloped lace edges, ribbon, gem buttons.
Light 'Pastel', dark 'Labyrinth'."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PASTEL = dict(key='pastel', label='Pastel (light)', id='MagiaPastel', name='Magia Pastel',
    win=(255, 246, 250), view=(255, 252, 253), surf=(250, 228, 238), header=(252, 236, 244), text=(76, 40, 64), muted=(150, 110, 135),
    accent=(232, 91, 154), selbg=(222, 80, 144), seltext=(255, 255, 255), link=(140, 90, 210), visited=(180, 80, 160), pos=(60, 150, 110),
    neu=(206, 150, 50), neg=(214, 60, 90), comp_bg=(24, 14, 20), comp_text=(241, 227, 211), icons='breeze',
    pink=(240, 120, 172), lav=(166, 139, 216), gold=(216, 168, 74), shadow=(150, 60, 110), sha=0.22)
LABY = dict(key='labyrinth', label='Labyrinth (dark)', id='MagiaLabyrinth', name='Magia Labyrinth',
    win=(24, 14, 20), view=(16, 9, 13), surf=(40, 22, 32), header=(30, 17, 25), text=(241, 227, 211), muted=(168, 143, 122),
    accent=(217, 63, 106), selbg=(190, 46, 88), seltext=(255, 255, 255), link=(214, 168, 79), visited=(190, 140, 200), pos=(140, 190, 120),
    neu=(214, 168, 79), neg=(240, 80, 90), comp_bg=(255, 246, 250), comp_text=(76, 40, 64), icons='breeze-dark',
    pink=(217, 63, 106), lav=(150, 110, 200), gold=(214, 168, 79), shadow=(0, 0, 0), sha=0.6)
VARIANTS = (PASTEL, LABY)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PASTEL:
        ansi = [((76, 40, 64), (150, 110, 135)), ((214, 60, 90), (236, 100, 130)), ((60, 150, 110), (90, 180, 140)), ((190, 130, 40), (220, 170, 70)),
                ((110, 100, 210), (150, 140, 230)), ((226, 84, 148), (240, 130, 180)), ((60, 150, 180), (100, 190, 210)), ((230, 200, 215), (255, 246, 250))]
    else:
        ansi = [((40, 22, 32), (110, 80, 96)), ((240, 80, 90), (255, 130, 140)), ((140, 190, 120), (180, 220, 160)), ((214, 168, 79), (240, 206, 130)),
                ((130, 140, 230), (170, 180, 245)), ((217, 63, 106), (240, 120, 160)), ((120, 190, 200), (170, 220, 225)), ((200, 180, 170), (250, 240, 230))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: scalloped lace
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
S4 = 4   # scallop depth
def lace(fill, edge, r=8, sides='ltrb'):
    """Scallops along the outer 4px of each edge (tile period 8), dotted with tiny holes; the body is inset by 4."""
    def circ(cx, cy, rr, p_): return f'<circle cx="{cx}" cy="{cy}" r="{rr}" {p_.attrs()}/>'
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top' and 't' in sides:
            out += [circ(x + 4, y + S4, 4, fill), circ(x + 4, y + S4 - 1.5, 0.9, edge)]
        if n == 'bottom' and 'b' in sides:
            out += [circ(x + 4, y + h_ - S4, 4, fill), circ(x + 4, y + h_ - S4 + 1.5, 0.9, edge)]
        if n == 'left' and 'l' in sides:
            out += [circ(x + S4, y + 4, 4, fill), circ(x + S4 - 1.5, y + 4, 0.9, edge)]
        if n == 'right' and 'r' in sides:
            out += [circ(x + w_ - S4, y + 4, 4, fill), circ(x + w_ - S4 + 1.5, y + 4, 0.9, edge)]
        # base line just inside the scallops
        out += inner_line(n, x, y, w_, h_, r, S4, edge, sides)
        return out
    return ex
def bodyframe(d):
    """Frame dict whose body is inset by the scallop band: drawn via extra on a fill-less frame."""
    return d
def lacebox(borders, fill, edge, r, margins, sides='ltrb', **kw):
    L, T, R_, B = borders
    def ex(n, x, y, w_, h_):
        # body: rounded rect inset by S4
        ins = {'topleft': (S4, S4, 0, 0), 'top': (0, S4, 0, 0), 'topright': (0, S4, S4, 0), 'left': (S4, 0, 0, 0), 'center': (0, 0, 0, 0),
               'right': (0, 0, S4, 0), 'bottomleft': (S4, 0, 0, S4), 'bottom': (0, 0, 0, S4), 'bottomright': (0, 0, S4, S4)}[n]
        il, it, ir, ib = ins
        if 't' not in sides: it = 0
        if 'b' not in sides: ib = 0
        bx, by, bw, bh = x + il, y + it, w_ - il - ir, h_ - it - ib
        rr = {'topleft': (r, 0, 0, 0), 'topright': (0, r, 0, 0), 'bottomleft': (0, 0, 0, r), 'bottomright': (0, 0, r, 0)}.get(n, (0, 0, 0, 0))
        if 't' not in sides and n.startswith('top'): rr = (0, 0, 0, 0)
        if 'b' not in sides and n.startswith('bottom'): rr = (0, 0, 0, 0)
        out = [path(rrect_path(bx, by, bw, bh, rr[0], rr[1], rr[2], rr[3]), fill)]
        return out + lace(fill, edge, r, sides)(n, x, y, w_, h_)
    return dict(borders=borders, fill=None, extra=ex, margins=margins, **kw)
F_ = cls('Background', 0.97); E_ = cls('Highlight', 0.55)
look = dict(
    dialog=lacebox((12, 12, 12, 12), F_, E_, 8, (16, 16, 16, 16), shadow=(20, 8, 0.30, 5)),
    header=dict(header=lacebox((12, 12, 12, 3), F_, E_, 8, (16, 16, 16, 16), sides='ltr'),
                footer=lacebox((12, 3, 12, 12), F_, E_, 8, (16, 16, 16, 16), sides='lbr')),
    panel=lacebox((14, 14, 14, 14), cls('Background', 0.92), E_, 10, (8, 4, 8, 4), shadow=(18, 10, 0.25, 4)),
    tooltip=lacebox((12, 12, 12, 12), F_, E_, 6, (14, 12, 14, 12), shadow=(12, 6, 0.25, 3)),
    widget=lacebox((14, 14, 14, 14), cls('Background', 0.94), E_, 10, (18, 18, 18, 18), shadow=(20, 10, 0.25, 5)),
    viewitem=dict(borders=(10, 10, 10, 10), margins=(12, 6, 12, 6),
                  hover=dict(r=10, fill=cls('Highlight', 0.08)), focus=dict(r=10, line=cls('Highlight', 0.4)),
                  selected=dict(r=10, fill=cls('Highlight', 0.18), line=cls('Highlight', 0.35)),
                  **{'selected+hover': dict(r=10, fill=cls('Highlight', 0.26), line=cls('Highlight', 0.5))}),
    task_pad=(6, 2),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 18, 10), extra=pill_extra(side, cls('LinkText', 0.7), 3, 1)),
        'focus': dict(borders=task_borders(side, 12, 10), r=10, fill=cls('Highlight', 0.10), extra=pill_extra(side, cls('Highlight'), 4, 1, [(0.2, 3, 3), (0.08, 6, 4)])),
        'hover': dict(borders=task_borders(side, 12, 10), r=10, fill=cls('Highlight', 0.08), extra=pill_extra(side, cls('LinkText', 0.7), 3, 1)),
        'attention': dict(borders=task_borders(side, 12, 10), r=10, fill=cls('NegativeText', 0.10), extra=pill_extra(side, cls('NegativeText'), 4, 1)),
        'minimized': dict(borders=task_borders(side, 22, 10), extra=pill_extra(side, cls('Text', 0.25), 3, 1)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Magia'
STYLE_SVGS = style_pack(DT, 'Magia', 'Magia', 'Scalloped lace edges and soft gems. Follows your colour scheme.', stylemap(PASTEL), look)

# ------------------------------------------------------------------ aurorae
def bow(x, y, col, dark):
    c, d = hx(col), hx(dark)
    return (f'<path d="M{x + 10},{y + 6} C{x + 4},{y - 1} {x - 2},{y + 1} {x},{y + 6} C{x - 2},{y + 11} {x + 4},{y + 13} {x + 10},{y + 6} Z" style="fill:{c}"/>'
            f'<path d="M{x + 10},{y + 6} C{x + 16},{y - 1} {x + 22},{y + 1} {x + 20},{y + 6} C{x + 22},{y + 11} {x + 16},{y + 13} {x + 10},{y + 6} Z" style="fill:{c}"/>'
            f'<path d="M{x + 9},{y + 7} L{x + 6},{y + 16} L{x + 8.5},{y + 14.5} L{x + 10},{y + 17} Z" style="fill:{d}"/>'
            f'<path d="M{x + 11},{y + 7} L{x + 14},{y + 16} L{x + 11.5},{y + 14.5} L{x + 10},{y + 17} Z" style="fill:{d}"/>'
            f'<circle cx="{x + 10}" cy="{y + 6}" r="2.6" style="fill:{d}"/>')
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=20, PR=20, PT=14, PB=28, TT=36, BORD=3, TLW=20 + 60, TRW=20 + 14, BH=28 + 3 + 6, rtop=14,
             shadow=(20, P['sha'], P['sha'] * 0.55, 6, P['shadow']))
    def title_fill(active, by0, TT, P=P):
        d_, p_ = grad(0, by0, 0, by0 + TT, [(0, P['surf'] if active else P['win'], 1), (1, P['win'], 1)])
        return ([d_], p_)
    def extras(n, active, bx0, by0, bw, bh, P=P):
        out = []
        if n.startswith('max-'): n = n[4:]
        if n in ('topleft', 'top', 'topright'):
            # frill: little scallops along the bottom of the title band
            y0 = by0 + 36 - 4
            x0 = bx0 + (3 if n == 'topleft' else 0); x1 = bx0 + bw - (3 if n == 'topright' else 0)
            col = P['pink'] if active else P['muted']
            if n == 'top':
                out.append(f'<circle cx="{bx0 + 4}" cy="{y0}" r="3" style="fill:{hx(col)};fill-opacity:{0.45 if active else 0.2}"/>')
            else:
                k = x0 + 4
                while k + 3 <= x1:
                    out.append(f'<circle cx="{k}" cy="{y0}" r="3" style="fill:{hx(col)};fill-opacity:{0.45 if active else 0.2}"/>'); k += 8
            out.append(rect(x0, by0 + 35, x1 - x0, 1, hexp(col, 0.6 if active else 0.25)))
        if n == 'topleft' and active:
            out.append(bow(bx0 + 12, by0 + 9, P['pink'], mix(P['pink'], (0, 0, 0), 0.25)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['pink'] if a else P['muted'], 0.55 if a else 0.25),
                       title_fill=title_fill, rtop=14, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter); w(f'{AU}/decoration.svg', s.svg())
    def gem(kind, st, bw, bh, P=P):
        col = {'close': P['pink'], 'maximize': P['lav'], 'restore': P['lav'], 'minimize': P['gold']}.get(kind, P['lav'])
        cx, cy = bw / 2, bh / 2
        if st in ('inactive', 'deactivated'):
            op = 0.4 if st == 'inactive' else 0.2
            return f'<path d="M{cx},{cy-7} L{cx+6},{cy-1} L{cx},{cy+7} L{cx-6},{cy-1} Z" style="fill:none;stroke:{hx(P["muted"])};stroke-opacity:{op};stroke-width:1.2"/>'
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        s_ = 1.15 if hov else 1.0
        def pt(dx, dy): return f'{cx + dx * s_:.2f},{cy + dy * s_:.2f}'
        lt, md, dk = mix(col, (255, 255, 255), 0.55), col, mix(col, (0, 0, 0), 0.25 if not prs else 0.45)
        out = [f'<path d="M{pt(-6,-1)} L{pt(-3,-6)} L{pt(3,-6)} L{pt(6,-1)} Z" style="fill:{hx(lt)}"/>',
               f'<path d="M{pt(-6,-1)} L{pt(0,8)} L{pt(0,-1)} Z" style="fill:{hx(md)}"/>',
               f'<path d="M{pt(6,-1)} L{pt(0,8)} L{pt(0,-1)} Z" style="fill:{hx(dk)}"/>',
               f'<path d="M{pt(-3,-6)} L{pt(0,-1)} L{pt(3,-6)} Z" style="fill:#ffffff;fill-opacity:0.55"/>']
        if hov:
            sx, sy = cx + 6.5, cy - 6.5
            out.append(f'<path d="M{sx},{sy-3.5} L{sx+0.8},{sy-0.8} L{sx+3.5},{sy} L{sx+0.8},{sy+0.8} L{sx},{sy+3.5} L{sx-0.8},{sy+0.8} L{sx-3.5},{sy} L{sx-0.8},{sy-0.8} Z" style="fill:#ffffff"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, gem, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'),
               rc_layout(g, (6, 6), (40, 12), 24, 24, 24, 4, (12, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'Ribbon, frilled title, gem buttons')

# ------------------------------------------------------------------ wallpapers
import cv2
def star4(d, x, y, r, fill):
    d.polygon([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22), (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], fill=fill)
def butterfly(d, x, y, s, fill):
    for sgn in (-1, 1):
        d.polygon([(x, y), (x + sgn * s * 1.1, y - s * 0.9), (x + sgn * s * 1.3, y - s * 0.2), (x + sgn * s * 0.5, y + s * 0.1)], fill=fill)
        d.polygon([(x, y + s * 0.05), (x + sgn * s * 0.9, y + s * 0.4), (x + sgn * s * 0.7, y + s * 1.0), (x + sgn * s * 0.15, y + s * 0.5)], fill=fill)
    d.line((x, y - s * 0.3, x, y + s * 0.7), fill=fill, width=max(1, int(s / 10)))
def wall(P):
    light = P is PASTEL
    def make(W, H):
        s_ = H / 1440; rng = np.random.default_rng(1011)
        Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
        if light:
            t = (X / W * 0.6 + Y / H * 0.4)[..., None]
            img = np.array((255, 226, 238), np.float32) * (1 - t) + np.array((226, 214, 250), np.float32) * t
            img += np.exp(-((X - 0.7 * W) ** 2 + (Y - 0.3 * H) ** 2) / (2 * (500 * s_) ** 2))[..., None] * 30
        else:
            n = cv2.resize(rng.random((H // 16, W // 16)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
            img = np.array((46, 30, 28), np.float32) * (0.75 + 0.35 * n[..., None])
            v = np.hypot((X - W / 2) / W, (Y - H / 2) / H)
            img *= (1 - np.clip(v - 0.2, 0, 1)[..., None] * 1.2)
        pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil, 'RGBA')
        if light:
            for _ in range(40):
                r = rng.uniform(20, 120) * s_; x, y = rng.uniform(0, W), rng.uniform(0, H)
                d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(rng.uniform(20, 60))))
            for _ in range(70):
                star4(d, rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 18) * s_, (255, 255, 255, 220))
            # a ribbon curve
            pts = [(x, 0.72 * H + np.sin(x / W * np.pi * 2.4) * 80 * s_) for x in np.linspace(0, W, 200)]
            d.line(pts, fill=(240, 120, 172, 120), width=int(14 * s_)); d.line([(x, y + 22 * s_) for x, y in pts], fill=(166, 139, 216, 100), width=int(6 * s_))
        else:
            # collage: stripes, cut-out circles, butterflies, gold specks
            for k in range(7):
                y0 = rng.uniform(0, H); hh = rng.uniform(8, 40) * s_
                d.rectangle((0, y0, W, y0 + hh), fill=(217, 63, 106, 40))
            for _ in range(14):
                r = rng.uniform(40, 160) * s_; x, y = rng.uniform(0, W), rng.uniform(0, H)
                d.ellipse((x - r, y - r, x + r, y + r), outline=(214, 168, 79, 120), width=max(1, int(2 * s_)))
            for _ in range(22):
                butterfly(d, rng.uniform(0.35, 1.0) * W, rng.uniform(0, H), rng.uniform(16, 60) * s_, (8, 4, 6, 230))
            for _ in range(160):
                x, y = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(1, 3) * s_
                d.ellipse((x - r, y - r, x + r, y + r), fill=(214, 168, 79, 180))
        return pil
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.magia.{P['key']}.desktop", P['name'], 'Lace, ribbons and gems.', P['id'], 'Magia', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['pink']), hx(P['lav']), 'magia', '✦', 'serif', 'dots', letter=12, weight='Font.Light', size=52))

install_widget(HERE, PKG, 'org.kde.magia.gem')
write_env(ROOT, 'Magia', 'magia', VARIANTS, 'pastel', 'light=pastel dark=labyrinth', lambda P: 'Magia', widgets='org.kde.magia.gem@60,60,300,380')
print('built', ROOT)
