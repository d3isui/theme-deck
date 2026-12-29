"""Cutout — shapes cut from painted paper with scissors: seaweed fronds, coral stars and blobs in cobalt, coral and
lemon, pinned on white. Window buttons are cut-paper blobs; the focused app gets a coloured paper tile. Light 'Gouache'
and dark 'Lagoon' (white and coral shapes on ultramarine)."""
import sys, os, math
import numpy as np
import cv2
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
COBALT, CORAL, LEMON, LEAF, PAPER, ULTRA = (28, 64, 190), (238, 104, 82), (246, 204, 58), (30, 150, 100), (250, 248, 242), (17, 30, 78)
GOUACHE = dict(key='gouache', label='Gouache (light)', id='CutoutGouache', name='Cutout Gouache',
    win=PAPER, view=(255, 255, 253), surf=(242, 238, 228), header=PAPER, text=(22, 32, 74), muted=(118, 124, 150),
    accent=COBALT, selbg=COBALT, seltext=(255, 255, 255), link=COBALT, visited=(150, 50, 120), pos=(30, 140, 96),
    neu=(236, 188, 40), neg=(222, 80, 60), hover=COBALT, comp_bg=ULTRA, comp_text=(248, 244, 232), icons='breeze',
    ground=(248, 245, 236), shapes=[COBALT, COBALT, CORAL, COBALT, LEMON, COBALT, CORAL, LEAF], leaf=COBALT, sh=(40, 40, 60))
LAGOON = dict(key='lagoon', label='Lagoon (dark)', id='CutoutLagoon', name='Cutout Lagoon',
    win=ULTRA, view=(12, 22, 62), surf=(26, 42, 98), header=ULTRA, text=(248, 244, 232), muted=(160, 172, 206),
    accent=CORAL, selbg=CORAL, seltext=ULTRA, link=(250, 214, 100), visited=(250, 170, 200), pos=(110, 210, 160),
    neu=LEMON, neg=(250, 110, 90), hover=CORAL, comp_bg=PAPER, comp_text=(22, 32, 74), icons='breeze-dark',
    ground=(20, 36, 96), shapes=[PAPER, PAPER, CORAL, PAPER, LEMON, PAPER, CORAL, (120, 200, 230)], leaf=CORAL, sh=(0, 0, 20))
VARIANTS = (GOUACHE, LAGOON)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is LAGOON:
        ansi = [((32, 48, 104), (120, 132, 176)), ((250, 120, 100), (252, 160, 140)), ((110, 210, 160), (160, 232, 196)), ((246, 204, 58), (250, 224, 130)),
                ((130, 160, 250), (176, 196, 252)), ((230, 140, 210), (242, 180, 230)), ((100, 206, 226), (156, 228, 240)), ((226, 222, 212), (255, 252, 244))]
    else:
        ansi = [((22, 32, 74), (118, 124, 150)), ((214, 72, 52), (238, 104, 82)), ((24, 130, 86), (40, 160, 110)), ((190, 140, 10), (220, 170, 30)),
                ((28, 64, 190), (70, 104, 220)), ((150, 50, 140), (184, 84, 170)), ((20, 120, 150), (50, 152, 180)), ((206, 204, 196), (255, 255, 253))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: paper cards; apps on coloured paper tiles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
paper = lambda r, m, fill=0.99: dict(borders=(r + 2,) * 4, r=r, fill=cls('Background', fill), margins=m, shadow=(18, r, 0.18, 5, (20, 24, 60)))
look = dict(
    dialog=paper(16, (18, 18, 18, 18)),
    header=dict(header=dict(borders=(18, 18, 18, 2), r=(16, 16, 0, 0), fill=cls('Background', 0.99), margins=(18, 18, 18, 14),
                            extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 3, cls('Highlight', 0.9))] if n == 'bottom' else []),
                footer=dict(borders=(18, 2, 18, 18), r=(0, 0, 16, 16), fill=cls('Background', 0.99), margins=(18, 14, 18, 18))),
    panel=paper(22, (8, 10, 8, 10), 0.99),
    tooltip=paper(12, (12, 8, 12, 8)),
    widget=paper(18, (22, 20, 22, 20), 0.97),
    viewitem=dict(borders=(10, 10, 10, 10), margins=(12, 6, 12, 6),
                  hover=dict(r=10, fill=cls('NeutralText', 0.25)), focus=dict(r=10, line=cls('Highlight'), lw=2),
                  selected=dict(r=10, fill=cls('Highlight', 0.85)), **{'selected+hover': dict(r=10, fill=cls('Highlight', 0.95))}),
    task_pad=(5, 5),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 14, 12)),
        'focus': dict(borders=task_borders(side, 14, 12), r=14, fill=cls('Highlight', 0.95)),
        'hover': dict(borders=task_borders(side, 14, 12), r=14, fill=cls('NeutralText', 0.55)),
        'attention': dict(borders=task_borders(side, 14, 12), r=14, fill=cls('NegativeText', 0.85)),
        'minimized': dict(borders=task_borders(side, 14, 12), r=14, fill=INK(0.06)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Cutout'
STYLE_SVGS = style_pack(DT, 'Cutout', 'Cutout', 'Paper cards; apps sit on coloured paper tiles. Follows your colour scheme.', stylemap(GOUACHE), look)

# ------------------------------------------------------------------ cut shapes (SVG paths and polygons)
def blob_pts(cx, cy, r, seed, n=28, wob=0.12):
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 2 * math.pi, 3); amp = rng.uniform(0.3, 1, 3) * wob
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + amp[0] * math.sin(2 * a + ph[0]) + amp[1] * math.sin(3 * a + ph[1]) + amp[2] * 0.5 * math.sin(5 * a + ph[2]))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts
def smooth_d(pts):
    """a closed Catmull-Rom curve through the points, as SVG cubic Béziers"""
    n = len(pts); d = f'M{pts[0][0]:.2f},{pts[0][1]:.2f}'
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.2f},{c1[1]:.2f} {c2[0]:.2f},{c2[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}'
    return d + ' Z'
def finger(bx, by, ang, L, wd, n=24):
    """an elongated lobe rooted at (bx, by), pointing along ang (radians), swelling then rounding off"""
    ux, uy = math.cos(ang), math.sin(ang); vx, vy = -uy, ux
    prof = lambda t: wd * (0.45 + 0.55 * math.sin(math.pi * t * 0.85)) * math.sqrt(max(0.0, 1 - t ** 4))
    side1 = [(bx + ux * L * (i / n) + vx * prof(i / n) / 2, by + uy * L * (i / n) + vy * prof(i / n) / 2) for i in range(n + 1)]
    side2 = [(bx + ux * L * (i / n) - vx * prof(i / n) / 2, by + uy * L * (i / n) - vy * prof(i / n) / 2) for i in range(n, -1, -1)]
    return side1 + side2
def frond(cx, cy, length, width, ang, seed, lobes=5):
    """a seaweed frond: a slender curving stem with finger-like lobes reaching out on alternate sides"""
    rng = np.random.default_rng(seed)
    a = math.radians(ang); bend = rng.uniform(-0.45, 0.45)
    N = 24
    stem = [(cx + sum(math.cos(a + bend * k / N) for k in range(i)) * length / N, cy + sum(math.sin(a + bend * k / N) for k in range(i)) * length / N) for i in range(N + 1)]
    parts = []
    for i in range(1, N + 1):
        (x0, y0), (x1, y1) = stem[i - 1], stem[i]
        t = i / N; sw = width * 0.07 * (1.2 - 0.6 * t)
        nx, ny = -(y1 - y0), x1 - x0; L_ = math.hypot(nx, ny) or 1; nx, ny = nx / L_, ny / L_
        parts.append([(x0 + nx * sw, y0 + ny * sw), (x1 + nx * sw, y1 + ny * sw), (x1 - nx * sw, y1 - ny * sw), (x0 - nx * sw, y0 - ny * sw)])
    for j in range(lobes):
        t = 0.12 + 0.8 * j / max(1, lobes - 1)
        i = int(t * N); x, y = stem[i]
        da = a + bend * t
        side = 1 if j % 2 else -1
        la = da + side * math.radians(rng.uniform(48, 68))
        L = width * (1.05 - 0.55 * t) * rng.uniform(0.85, 1.15)
        parts.append(finger(x, y, la, L, width * (0.52 - 0.16 * t)))
    tip = stem[-1]
    parts.append(finger(tip[0], tip[1], a + bend, width * 0.35, width * 0.22))
    return parts
def star_pts(cx, cy, r, seed, rays=None):
    rng = np.random.default_rng(seed); rays = rays or int(rng.integers(6, 10))
    pts = []
    for i in range(rays * 2):
        a = math.pi * i / rays + rng.uniform(-0.08, 0.08)
        rr = r * (rng.uniform(0.85, 1.1) if i % 2 == 0 else rng.uniform(0.36, 0.5))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts

# ------------------------------------------------------------------ aurorae: a paper card; a frond reaching into the title; blob buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is LAGOON
    TT = 40
    g = dict(PL=24, PR=24, PT=16, PB=34, TT=TT, BORD=1, TLW=24 + 64, TRW=24 + 12, BH=34 + 1 + 12, rtop=12,
             shadow=(24, 0.55 if dark else 0.16, 0.3 if dark else 0.08, 7, (0, 0, 10) if dark else (20, 24, 60)))
    FROND = frond(6, 38, 70, 30, -20, 4, lobes=5)
    xs = [x for p_ in FROND for x, _ in p_]; ys = [y for p_ in FROND for _, y in p_]
    k_ = min(54 / (max(xs) - min(xs)), 32 / (max(ys) - min(ys)))   # fit the frond inside the 64x40 corner element
    FROND = [[(6 + (x - min(xs)) * k_, 4 + (y - min(ys)) * k_) for x, y in p_] for p_ in FROND]
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        if nn != 'topleft': return []
        col = P['leaf'] if active else mix(P['leaf'], P['win'], 0.6)
        out = [f'<g transform="translate({bx0},{by0})">']
        out += [f'<path d="{smooth_d(p) if len(p) > 4 else "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in p) + " Z"}" style="fill:{hx(col)}"/>' for p in FROND]
        out.append('</g>')
        # keep the cut paper inside the card: a clip is not available here, so the frond is drawn to stay within 64x40
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=None, rtop=12, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else 1
        col = {'close': CORAL, 'maximize': COBALT if not dark else PAPER, 'restore': COBALT if not dark else PAPER, 'minimize': LEMON}.get(kind, LEAF)
        if dim: col = mix(col, P['win'], 0.6)
        seed = {'close': 3, 'maximize': 8, 'restore': 8, 'minimize': 13}.get(kind, 21)
        r = 9.5 if (hov or prs) else 8
        pts = blob_pts(bw / 2, bh / 2, r, seed, 20, 0.14)
        out = [f'<path d="{smooth_d(pts)}" style="fill:{hx(col)};fill-opacity:{op}"/>']
        if (hov or prs) and not dim:
            cx, cy = bw / 2, bh / 2
            ink = '#ffffff' if kind == 'close' or (kind in ('maximize', 'restore') and not dark) else '#16204a'
            G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'maximize': f'M{cx},{cy-3.5} L{cx},{cy+3.5} M{cx-3.5},{cy} L{cx+3.5},{cy}',
                 'restore': f'M{cx-3.5},{cy} L{cx+3.5},{cy}', 'minimize': f'M{cx-3.5},{cy} L{cx+3.5},{cy}'}.get(kind)
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{ink};stroke-width:1.8;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(26, 26))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'),
               rc_layout(g, (7, 7), (16, 16), 26, 26, 26, 4, (62, 14)))
    aurorae_meta(AU, P['id'], P['name'], 'A paper card with a cut frond in the title; buttons are cut-paper blobs')

# ------------------------------------------------------------------ wallpaper: fronds, stars and blobs cut from painted paper
def wall(P):
    def make(W, H):
        s_ = H / 1440
        rng = np.random.default_rng(77)
        base = np.zeros((H, W, 3), np.float32) + np.array(P['ground'], np.float32)
        grain = cv2.GaussianBlur(np.random.default_rng(1).normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), 1.2)
        base *= (1 + 0.012 * cv2.resize(grain, (W, H)))[..., None]
        img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        shadow = Image.new('L', (W, H), 0); sd = ImageDraw.Draw(shadow)
        layers = []
        # a loose grid of cut shapes, jittered, avoiding the left third's top (widgets live there)
        k = 0
        for gx in np.linspace(0.08, 0.95, 8):
            for gy in np.linspace(0.18, 0.85, 3):
                if (gx < 0.25 and gy < 0.5) or rng.random() < 0.28: continue
                x, y = (gx + rng.uniform(-0.03, 0.03)) * W, (gy + rng.uniform(-0.07, 0.07)) * H
                col = P['shapes'][k % len(P['shapes'])]; k += 1
                kind = ['frond', 'star', 'frond', 'blob', 'frond', 'star'][int(rng.integers(6))]
                if kind == 'frond':
                    parts = frond(x, y + 170 * s_, 360 * s_, 150 * s_, -90 + rng.uniform(-30, 30), int(rng.integers(1000)), lobes=int(rng.integers(5, 8)))
                elif kind == 'star':
                    parts = [star_pts(x, y, rng.uniform(70, 110) * s_, int(rng.integers(1000)))]
                else:
                    parts = [blob_pts(x, y, rng.uniform(40, 70) * s_, int(rng.integers(1000)), 30, 0.18)]
                layers.append((parts, col))
        for parts, col in layers:
            for p in parts: sd.polygon([(x + 6 * s_, y + 9 * s_) for x, y in p], fill=255)
        sh = cv2.GaussianBlur(np.asarray(shadow).astype(np.float32) / 255, (0, 0), 7 * s_)
        a = np.asarray(img).astype(np.float32) * (1 - sh[..., None] * (0.10 if P is GOUACHE else 0.30))
        img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        for parts, col in layers:
            m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
            for p in parts: md.polygon(p, fill=255)
            # painted paper: the colour has brush streaks
            streak = cv2.GaussianBlur(np.random.default_rng(len(layers)).normal(0, 1, (H // 6, W // 24)).astype(np.float32), (0, 0), 1)
            tex = np.array(col, np.float32)[None, None, :] * (1 + 0.035 * cv2.resize(streak, (W, H)))[..., None]
            layers_img = Image.fromarray(np.clip(tex, 0, 255).astype(np.uint8))
            img.paste(layers_img, (0, 0), m)
        return img
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.cutout.{P['key']}.desktop", P['name'], 'Shapes cut from painted paper.', P['id'], 'Cutout', P['id'], P['icons'],
        splash_qml(hx(P['ground']), hx(P['text']), hx(P['accent']), 'cutout', 'cutting', 'Fraunces', 'dots', letter=2, weight='Font.DemiBold', size=56))

install_widget(HERE, PKG, 'org.kde.cutout.jazz')
write_env(ROOT, 'Cutout', 'cutout', VARIANTS, 'gouache', 'light=gouache dark=lagoon day=gouache night=lagoon', lambda P: 'Cutout',
          widgets='org.kde.cutout.jazz@140,110,420,380',
          extra={'WM_FONT': 'Fraunces,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
