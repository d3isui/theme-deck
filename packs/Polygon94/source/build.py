"""Polygon 94 — inspired by the original grey 32-bit console: plastic grey (light) and the BIOS
memory-card screen (dark). Pixel bevels, Bayer-dithered gradients, shape-symbol buttons."""
import sys, os, json, shutil
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kcommon import *
from kraster import SvgSheet, slice9, B4, bayer_at, rgba, body_mask

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'

TRI, CIR, CRS, SQR = (36, 170, 150), (220, 62, 72), (82, 126, 222), (214, 110, 178)
GRAY = dict(key='gray', label='Grey (light)', id='Polygon94Grey', name='Polygon 94 Grey',
    win=(200, 201, 207), view=(226, 227, 231), surf=(186, 188, 196), header=(192, 194, 201),
    text=(30, 31, 38), muted=(88, 90, 102), accent=CRS, selbg=(66, 98, 200), seltext=(255, 255, 255),
    link=(52, 86, 190), visited=(150, 80, 160), pos=(24, 140, 116), neu=(206, 132, 24), neg=(200, 46, 58),
    hi=(238, 239, 243), lo=(132, 134, 146), outline=(46, 47, 56), t1=(168, 170, 182), t2=(214, 215, 221),
    tri=TRI, cir=CIR, crs=CRS, sqr=SQR, comp_bg=(18, 20, 48), comp_text=(232, 234, 255), icons='breeze', shadow=(20, 20, 28))
BIOS = dict(key='bios', label='BIOS (dark)', id='Polygon94Bios', name='Polygon 94 BIOS',
    win=(18, 20, 48), view=(10, 11, 32), surf=(30, 34, 78), header=(22, 24, 58),
    text=(232, 234, 255), muted=(140, 146, 200), accent=(120, 150, 255), selbg=(70, 90, 220), seltext=(255, 255, 255),
    link=(140, 170, 255), visited=(210, 150, 230), pos=(80, 220, 180), neu=(255, 180, 60), neg=(255, 90, 110),
    hi=(96, 106, 200), lo=(6, 6, 18), outline=(200, 206, 255), t1=(74, 84, 196), t2=(16, 18, 48),
    tri=(64, 220, 190), cir=(255, 96, 110), crs=(120, 160, 255), sqr=(255, 140, 210), comp_bg=(200, 201, 207), comp_text=(30, 31, 38),
    icons='breeze-dark', shadow=(0, 0, 0))
VARIANTS = (GRAY, BIOS)

# ------------------------------------------------------------------ schemes + konsole
KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is GRAY:
        ansi = [((30, 31, 38), (98, 100, 112)), ((196, 40, 52), (226, 80, 90)), ((20, 140, 118), (40, 170, 146)),
                ((176, 112, 14), (206, 140, 30)), ((52, 86, 190), (90, 126, 222)), ((168, 70, 140), (200, 100, 170)),
                ((26, 120, 150), (50, 152, 182)), ((170, 172, 182), (240, 241, 245))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['win'], fg_faint=P['muted'])
    else:
        ansi = [((30, 34, 78), (90, 98, 160)), ((255, 96, 110), (255, 140, 150)), ((64, 220, 190), (130, 240, 214)),
                ((255, 196, 80), (255, 220, 140)), ((120, 160, 255), (170, 196, 255)), ((255, 140, 210), (255, 180, 228)),
                ((90, 210, 255), (150, 228, 255)), ((190, 194, 230), (246, 247, 255))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ raster painters
def dgrad(img, x0, y0, x1, y1, c_top, c_bot, mask=None, block=2):
    """Bayer-dithered vertical gradient (the 32-bit console's dithering)."""
    H, W = img.shape[:2]
    y, x = np.mgrid[0:H, 0:W]
    t = np.clip((y - y0) / max(1, (y1 - y0 - 1)), 0, 1)
    levels = 6
    v = t * (levels - 1); lo = np.floor(v); fr = v - lo
    step = fr > bayer_at(x, y, block)
    k = np.clip(lo + step, 0, levels - 1) / (levels - 1)
    region = (x >= x0) & (x < x1) & (y >= y0) & (y < y1)
    if mask is not None: region &= mask
    for i in range(levels):
        kk = i / (levels - 1)
        col = tuple(int(c_top[j] * (1 - kk) + c_bot[j] * kk) for j in range(3))
        img[region & (np.abs(k - kk) < 1e-6)] = rgba(col)

def bevel(img, mask, P, sunken=False, outline=True, width=1):
    """Outline + 1..n px bevel (light top-left, dark bottom-right), following the mask's edges."""
    H, W = mask.shape
    pad = np.pad(mask, 1)
    y, x = np.mgrid[0:H, 0:W]
    def shift(dy, dx): return pad[1 + dy:1 + dy + H, 1 + dx:1 + dx + W]
    edge = mask & ~(shift(-1, 0) & shift(1, 0) & shift(0, -1) & shift(0, 1))
    inner = mask.copy()
    if outline:
        img[edge] = rgba(P['outline']); inner = mask & ~edge
    hi, lo = (P['lo'], P['hi']) if sunken else (P['hi'], P['lo'])
    for _ in range(width):
        p2 = np.pad(inner, 1)
        up = ~p2[0:H, 1:W + 1]; lf = ~p2[1:H + 1, 0:W]; dn = ~p2[2:H + 2, 1:W + 1]; rt = ~p2[1:H + 1, 2:W + 2]
        img[inner & (up | lf)] = rgba(hi)
        img[inner & (dn | rt) & ~(up | lf)] = rgba(lo)
        inner = inner & ~(up | lf | dn | rt)
    return inner

def frame_raster(L, T, R, B, C=8, paint=None):
    W, H = L + C + R, T + C + B
    img = np.zeros((H, W, 4), np.uint8)
    paint(img, W, H)
    return slice9(img, L, T, R, B, C)

def add_frame(sheet, prefix, pieces, margins):
    sheet.add_frame(prefix, pieces)
    sheet.margins(prefix, *margins)

# ------------------------------------------------------------------ plasma styles (pixel raster, per variant)
STYLE_SVGS = {}
def build_style(P):
    sid = P['id']; DT = f'{PKG}/plasma/desktoptheme/{sid}'
    out = {}
    def panel_like(img, W, H, chamfer=2, dark_fill=False, ins=(0, 0, 0, 0)):
        m = body_mask(H, W, ins[0], ins[1], W - ins[2], H - ins[3], chamfer)
        inner = bevel(img, m, P, width=2)
        img[inner] = rgba(P['win'] if not dark_fill else P['view'])
        return m, inner

    # dialogs: bevelled box, hard dithered drop shadow (offset 4)
    s = SvgSheet()
    def dlg(img, W, H):
        y, x = np.mgrid[0:H, 0:W]
        sh = body_mask(H, W, 4, 4, W, H, 2) & ((x // 2 + y // 2) % 2 == 0)
        img[sh] = rgba(P['shadow'], 150)
        panel_like(img, W, H, ins=(0, 0, 4, 4))
    add_frame(s, '', frame_raster(6, 6, 10, 10, paint=dlg), (8, 8, 12, 12))
    out['dialogs/background.svg'] = s

    s = SvgSheet()
    def hdr(img, W, H):
        m = body_mask(H, W, 0, 0, W, H + 4, 2)   # open bottom
        bevel(img, m, P, width=2)
        y, x = np.mgrid[0:H, 0:W]
        inner = m.copy(); inner[:3, :] = False; inner[:, :3] = False; inner[:, -3:] = False
        dgrad(img, 0, 3, W, H - 2, P['t2'], P['t1'], mask=inner)
        img[H - 2, 2:W - 2] = rgba(P['lo']); img[H - 1, 2:W - 2] = rgba(P['hi'])
    add_frame(s, 'header', frame_raster(6, 6, 6, 6, paint=hdr), (8, 8, 8, 8))
    def ftr(img, W, H):
        m = body_mask(H, W, 0, -4, W, H, 2)
        bevel(img, m, P, width=2)
        img[0, 2:W - 2] = rgba(P['lo']); img[1, 2:W - 2] = rgba(P['hi'])
    add_frame(s, 'footer', frame_raster(6, 6, 6, 6, paint=ftr), (8, 8, 8, 8))
    out['widgets/plasmoidheading.svg'] = s

    s = SvgSheet()
    def pnl(img, W, H):
        m = body_mask(H, W, 0, 0, W, H, 2)
        inner = bevel(img, m, P, width=2)
        dgrad(img, 0, 3, W, H - 3, P['t2'], P['win'], mask=inner)
        img[inner & (np.mgrid[0:H, 0:W][0] > H - 5)] = rgba(P['win'])
    for pre in ['', 'north', 'south', 'east', 'west']:
        add_frame(s, pre, frame_raster(6, 6, 6, 6, paint=pnl), (4, 4, 4, 4))
    out['widgets/panel-background.svg'] = s

    # tasks: raised / sunken buttons with a power-LED in the corner
    s = SvgSheet()
    def task(kind):
        def paint(img, W, H):
            m = body_mask(H, W, 1, 1, W - 1, H - 1, 2)
            if kind in ('focus', 'hover'):
                inner = bevel(img, m, P, sunken=(kind == 'focus'), width=2)
                if kind == 'focus':
                    dgrad(img, 0, 3, W, H - 3, P['lo'] if P is GRAY else P['t1'], P['win'], mask=inner)
                else:
                    img[inner] = rgba(P['t2'])
            led = {'normal': P['tri'], 'focus': P['tri'], 'hover': P['tri'], 'attention': (255, 160, 30), 'minimized': P['muted']}[kind]
            if kind != 'minimized' or True:
                img[H - 7:H - 5, 5:9] = rgba(led)
                if kind in ('focus', 'attention'):   # LED glow pixels
                    img[H - 8, 5:9] = rgba(led, 90); img[H - 5, 5:9] = rgba(led, 90)
        return paint
    for name in ['normal', 'focus', 'hover', 'attention', 'minimized']:
        pieces = frame_raster(10, 6, 6, 10, paint=task(name))
        for loc in ['', 'south', 'north', 'east', 'west']:
            pre = f'{loc}-{name}' if loc else name
            add_frame(s, pre, pieces, (5, 5, 5, 5))
    out['widgets/tasks.svg'] = s

    s = SvgSheet()
    def tip(img, W, H):
        m = body_mask(H, W, 0, 0, W - 3, H - 3, 0)
        y, x = np.mgrid[0:H, 0:W]
        sh = body_mask(H, W, 3, 3, W, H, 0) & ((x + y) % 2 == 0)
        img[sh] = rgba(P['shadow'], 140)
        img[m] = rgba(P['view'])
        e = m & ~body_mask(H, W, 1, 1, W - 4, H - 4, 0)
        img[e] = rgba(P['outline'])
    add_frame(s, '', frame_raster(5, 5, 8, 8, paint=tip), (8, 6, 11, 9))
    out['widgets/tooltip.svg'] = s

    s = SvgSheet()
    def wbg(img, W, H):
        y, x = np.mgrid[0:H, 0:W]
        sh = body_mask(H, W, 4, 4, W, H, 2) & ((x // 2 + y // 2) % 2 == 0)
        img[sh] = rgba(P['shadow'], 140)
        panel_like(img, W, H, ins=(0, 0, 4, 4))
    add_frame(s, '', frame_raster(6, 6, 10, 10, paint=wbg), (10, 10, 14, 14))
    out['widgets/background.svg'] = s

    s = SvgSheet()
    empty = lambda img, W, H: None
    add_frame(s, 'normal', frame_raster(4, 4, 4, 4, paint=empty), (6, 4, 6, 4))
    def dotted(img, W, H):
        y, x = np.mgrid[0:H, 0:W]
        e = (x == 0) | (y == 0) | (x == W - 1) | (y == H - 1)
        img[e & ((x + y) % 2 == 0)] = rgba(P['text'], 200)
    add_frame(s, 'hover', frame_raster(4, 4, 4, 4, paint=dotted), (6, 4, 6, 4))
    add_frame(s, 'focus', frame_raster(4, 4, 4, 4, paint=dotted), (6, 4, 6, 4))
    def sel(img, W, H):
        m = body_mask(H, W, 0, 0, W, H, 0)
        inner = bevel(img, m, dict(P, outline=mix(P['selbg'], (0, 0, 0), 0.4), hi=mix(P['selbg'], (255, 255, 255), 0.35),
                                   lo=mix(P['selbg'], (0, 0, 0), 0.35)), width=1)
        img[inner] = rgba(P['selbg'])
    add_frame(s, 'selected', frame_raster(4, 4, 4, 4, paint=sel), (6, 4, 6, 4))
    add_frame(s, 'selected+hover', frame_raster(4, 4, 4, 4, paint=sel), (6, 4, 6, 4))
    out['widgets/viewitem.svg'] = s

    for rel, sheet in out.items():
        w(f'{DT}/{rel}', sheet.to_svg())
    w(f'{DT}/colors', scheme(P, P['id'], P['name']))
    desktoptheme_meta(DT, sid, P['name'], 'Pixel bevels and dithered gradients.')
    STYLE_SVGS[sid] = {k: f'{DT}/{k}' for k in out}
for P in VARIANTS:
    build_style(P)

# ------------------------------------------------------------------ aurorae: bevel frame, dithered title, hard pixel shadow
BORD, TT, SH = 4, 30, 4
def deco(P, active):
    L, T, R, B, C = BORD, TT, BORD + SH, BORD + SH, 8
    W, H = L + C + R, T + C + B
    img = np.zeros((H, W, 4), np.uint8)
    y, x = np.mgrid[0:H, 0:W]
    sh = body_mask(H, W, SH, SH, W, H, 2) & ((x // 2 + y // 2) % 2 == 0)
    img[sh] = rgba(P['shadow'], 150 if active else 90)
    m = body_mask(H, W, 0, 0, W - SH, H - SH, 2)
    Pa = P if active else dict(P, outline=mix(P['outline'], P['win'], 0.5))
    inner = bevel(img, m, Pa, width=2)
    img[inner] = rgba(P['win'])
    tb = inner & (y < TT - 1)
    if active:
        dgrad(img, 0, 3, W, TT - 1, P['t1'], P['t2'] if P is BIOS else P['hi'], mask=tb)
    else:
        img[tb] = rgba(mix(P['win'], P['muted'], 0.15))
    if P is GRAY and active:   # lid ridges
        for r in (TT - 9, TT - 6):
            img[r, 3:W - SH - 3] = rgba(P['lo']); img[r + 1, 3:W - SH - 3] = rgba(P['hi'])
    img[TT - 1, 3:W - SH - 3] = rgba(P['lo'] if P is GRAY else P['outline'])
    return slice9(img, L, T, R, B, C)
def deco_max(P, active):
    L, T, R, B, C = 2, TT, 2, 2, 8
    W, H = L + C + R, T + C + B
    img = np.zeros((H, W, 4), np.uint8)
    y, x = np.mgrid[0:H, 0:W]
    img[:, :] = rgba(P['win'])
    if active: dgrad(img, 0, 0, W, TT - 1, P['t1'], P['t2'] if P is BIOS else P['hi'])
    img[TT - 1, :] = rgba(P['lo'] if P is GRAY else P['outline'])
    return slice9(img, L, T, R, B, C)

def glyph_px(kind):
    G = {
        'close':    ['#.......#', '.#.....#.', '..#...#..', '...#.#...', '....#....', '...#.#...', '..#...#..', '.#.....#.', '#.......#'],
        'maximize': ['#########', '#.......#', '#.......#', '#.......#', '#.......#', '#.......#', '#.......#', '#.......#', '#########'],
        'restore':  ['..#######', '..#.....#', '#######.#', '#.....#.#', '#.....#.#', '#.....###', '#.....#..', '#.....#..', '#######..'],
        'minimize': ['....#....', '...#.#...', '...#.#...', '..#...#..', '..#...#..', '.#.....#.', '.#.....#.', '#.......#', '#########'],
        'keepabove': ['...###...', '.##...##.', '.#.....#.', '#.......#', '#.......#', '#.......#', '.#.....#.', '.##...##.', '...###...'],
        'keepbelow': ['.........', '..#####..', '.#.....#.', '#.......#', '#...#...#', '#.......#', '.#.....#.', '..#####..', '.........'],
        'alldesktops': ['.........', '.##...##.', '.##...##.', '.........', '.........', '.........', '.##...##.', '.##...##.', '.........'],
        'shade':    ['#########', '#########', '.........', '.........', '....#....', '...###...', '..#####..', '.........', '.........'],
        'help':     ['..#####..', '.#.....#.', '.......#.', '.....##..', '....#....', '....#....', '.........', '....#....', '.........'],
    }
    return np.array([[ch == '#' for ch in r] for r in G[kind]], bool)

def button_raster(P, kind, st):
    img = np.zeros((22, 22, 4), np.uint8)
    col = {'close': P['crs'], 'maximize': P['sqr'], 'restore': P['sqr'], 'minimize': P['tri'], 'keepabove': P['cir']}.get(kind, P['text'])
    if st in ('inactive', 'deactivated'): col = mix(P['muted'], P['win'], 0.2 if st == 'inactive' else 0.6)
    hov = st.startswith('hover'); prs = st.startswith('pressed')
    if hov or prs:
        m = body_mask(22, 22, 0, 0, 22, 22, 2)
        inner = bevel(img, m, P, sunken=prs, width=2)
        img[inner] = rgba(P['t2'] if not prs else P['surf'])
    g = glyph_px(kind)
    ox = 2 + (1 if prs else 0)
    for j in range(9):
        for i in range(9):
            if g[j, i]:
                img[ox + j * 2: ox + j * 2 + 2, ox + i * 2: ox + i * 2 + 2] = rgba(col)
    return img

STATES = ['active', 'hover', 'pressed', 'inactive', 'hover-inactive', 'pressed-inactive', 'deactivated']
KINDS = ['close', 'minimize', 'maximize', 'restore', 'alldesktops', 'keepabove', 'keepbelow', 'shade', 'help']
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    s = SvgSheet()
    s.add_frame('decoration', deco(P, True)); s.add_frame('decoration-inactive', deco(P, False))
    s.add_frame('decoration-maximized', deco_max(P, True)); s.add_frame('decoration-maximized-inactive', deco_max(P, False))
    w(f'{AU}/decoration.svg', s.to_svg())
    for kind in KINDS:
        bs = SvgSheet()
        for st in STATES:
            bs.add(st, button_raster(P, kind, st))
        w(f'{AU}/{kind}.svg', bs.to_svg())
    aurorae_rc(AU, P['id'], {
        'ActiveTextColor': c(P['text']) + ',255', 'InactiveTextColor': c(P['muted']) + ',255', 'UseTextShadow': 'true' if P is BIOS else 'false',
        'ActiveTextShadowColor': '0,0,0,255', 'TextShadowOffsetX': 1, 'TextShadowOffsetY': 1,
        'TitleAlignment': 'Left', 'TitleVerticalAlignment': 'Center', 'Animation': 0, 'HaloActive': 'false', 'HaloInactive': 'false',
        'Shadow': 'true', 'DecorationPosition': 0, 'DecorationPositon': 0}, {
        'BorderLeft': BORD, 'BorderRight': BORD, 'BorderBottom': BORD,
        'TitleEdgeTop': 4, 'TitleEdgeBottom': 4, 'TitleEdgeLeft': 6, 'TitleEdgeRight': 6,
        'TitleEdgeTopMaximized': 4, 'TitleEdgeBottomMaximized': 4, 'TitleEdgeLeftMaximized': 6, 'TitleEdgeRightMaximized': 6,
        'TitleBorderLeft': 8, 'TitleBorderRight': 8, 'TitleHeight': 22,
        'ButtonWidth': 22, 'ButtonHeight': 22, 'ButtonSpacing': 2, 'ButtonMarginTop': 0, 'ButtonMarginTopMaximized': 0,
        'ExplicitButtonSpacer': 8, 'PaddingTop': 0, 'PaddingLeft': 0, 'PaddingRight': SH, 'PaddingBottom': SH})
    aurorae_meta(AU, P['id'], P['name'], 'Pixel bevel, dithered title, shape-symbol buttons')

# ------------------------------------------------------------------ wallpapers (2x pixels, dithered)
import cv2
def wall(P):
    def make(W, H):
        w2, h2 = W // 2, H // 2
        y, x = np.mgrid[0:h2, 0:w2].astype(np.float32)
        if P is GRAY:
            t = y / h2 * 0.6 + x / w2 * 0.4
            c0, c1 = np.array((214, 215, 221), np.float32), np.array((176, 178, 188), np.float32)
        else:
            t = (y / h2) * 0.8 + 0.2 * np.sin(x / w2 * 6 + y / h2 * 3)
            c0, c1 = np.array((44, 52, 140), np.float32), np.array((8, 8, 28), np.float32)
        t = np.clip(t, 0, 1)
        T4 = np.tile(B4, (h2 // 4 + 1, w2 // 4 + 1))[:h2, :w2]
        lv = 10; v = t * (lv - 1); lo = np.floor(v); k = (lo + ((v - lo) > T4)) / (lv - 1)
        img = c0 + (c1 - c0) * k[..., None]
        if P is GRAY:   # the lid: concentric grooves around a disc well
            cx, cy = 0.70 * w2, 0.46 * h2
            r = np.hypot(x - cx, y - cy)
            R = 0.30 * h2
            for rr in (R, R * 1.04, R * 1.08):
                img[np.abs(r - rr) < 0.8] = (150, 152, 162); img[np.abs(r - rr - 1.2) < 0.6] = (232, 233, 238)
            img[r < R * 0.98] = img[r < R * 0.98] * 0.965
        else:           # ribbons + floating outline shapes
            for k_, amp in [(0.35, 0.08), (0.55, 0.06)]:
                yy = (k_ + amp * np.sin(x / w2 * np.pi * 2.2 + k_ * 5)) * h2
                band = np.exp(-((y - yy) / (0.04 * h2)) ** 2)
                img += band[..., None] * np.array((80, 90, 200), np.float32) * 0.35
        out = np.clip(img, 0, 255).astype(np.uint8)
        if P is BIOS:
            pil = Image.fromarray(out)
            from PIL import ImageDraw
            d = ImageDraw.Draw(pil)
            s_ = h2 / 720
            shapes = [('tri', 0.62, 0.30, P['tri']), ('cir', 0.74, 0.24, P['cir']), ('crs', 0.82, 0.42, P['crs']), ('sqr', 0.69, 0.50, P['sqr'])]
            for kind, fx, fy, col in shapes:
                cx, cy, r = fx * w2, fy * h2, 34 * s_
                col = tuple(int(v * 0.8) for v in col)
                if kind == 'tri': d.polygon([(cx, cy - r), (cx + r * 0.95, cy + r * 0.7), (cx - r * 0.95, cy + r * 0.7)], outline=col, width=int(5 * s_))
                if kind == 'cir': d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=int(5 * s_))
                if kind == 'crs':
                    d.line((cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8), fill=col, width=int(6 * s_))
                    d.line((cx + r * 0.8, cy - r * 0.8, cx - r * 0.8, cy + r * 0.8), fill=col, width=int(6 * s_))
                if kind == 'sqr': d.rectangle((cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8), outline=col, width=int(5 * s_))
            out = np.array(pil)
        return Image.fromarray(out).resize((W, H), Image.NEAREST)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

# ------------------------------------------------------------------ splash + global themes
def splash(P):
    bg = '#000000'
    return f'''import QtQuick

Rectangle {{
    id: root
    color: "{bg}"
    property int stage
    property int beat: 0
    Timer {{ interval: 260; running: true; repeat: true; onTriggered: root.beat = (root.beat + 1) % 4 }}
    Column {{
        anchors.centerIn: parent
        spacing: 28
        Row {{
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 26
            Repeater {{
                model: [["△", "{hx(BIOS['tri'])}"], ["○", "{hx(BIOS['cir'])}"], ["✕", "{hx(BIOS['crs'])}"], ["□", "{hx(BIOS['sqr'])}"]]
                Text {{
                    text: modelData[0]; color: modelData[1]
                    font.pixelSize: 44; font.bold: true
                    y: root.beat === index ? -10 : 0
                    Behavior on y {{ NumberAnimation {{ duration: 160; easing.type: Easing.OutQuad }} }}
                }}
            }}
        }}
        Text {{
            anchors.horizontalCenter: parent.horizontalCenter
            text: "POLYGON 94"; color: "white"
            font.family: "monospace"; font.pixelSize: 28; font.bold: true; font.letterSpacing: 6
        }}
        Row {{
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 3
            Repeater {{
                model: 15
                Rectangle {{
                    width: 16; height: 16
                    color: index < root.stage * 2.5 ? "{hx(BIOS['crs'])}" : "#1a1d4a"
                    border.color: "#c8ceff"; border.width: 1
                }}
            }}
        }}
        Text {{
            anchors.horizontalCenter: parent.horizontalCenter
            text: "CHECKING MEMORY CARD..."; color: "#8c92c8"
            font.family: "monospace"; font.pixelSize: 13; font.letterSpacing: 2
        }}
    }}
}}
'''
for P in VARIANTS:
    lnf(PKG, f"org.kde.polygon94.{P['key']}.desktop", P['name'], 'Grey plastic and the BIOS screen.', P['id'], P['id'], P['id'], P['icons'], splash(P))

copy_static(os.path.join(HERE, 'widgets', 'org.kde.polygon94.memorycard'), f'{PKG}/plasma/plasmoids/org.kde.polygon94.memorycard')
for f in ['hud.sh', 'parse.js']:
    shutil.copy(os.path.join(HERE, '..', '..', '..', 'kit', 'static', 'probe', f), f'{PKG}/plasma/plasmoids/org.kde.polygon94.memorycard/contents/code/{f}')

env = dict(THEME='Polygon 94', SLUG='polygon94', VARIANTS='gray bios', DEFAULT='bios', ALIASES='grey=gray light=gray dark=bios',
           OWNED=' '.join(['plasma/desktoptheme/Polygon94Grey', 'plasma/desktoptheme/Polygon94Bios', 'aurorae/themes/Polygon94Grey',
                           'aurorae/themes/Polygon94Bios', 'color-schemes/Polygon94Grey.colors', 'color-schemes/Polygon94Bios.colors',
                           'konsole/Polygon94Grey.colorscheme', 'konsole/Polygon94Bios.colorscheme', 'wallpapers/Polygon94Grey',
                           'wallpapers/Polygon94Bios', 'plasma/look-and-feel/org.kde.polygon94.gray.desktop',
                           'plasma/look-and-feel/org.kde.polygon94.bios.desktop']),
           WIDGETS='org.kde.polygon94.memorycard@60,60,420,420')
for P in VARIANTS:
    k = P['key']
    env.update({f'V_{k}_COLORS': P['id'], f'V_{k}_PLASMA': P['id'], f'V_{k}_DECO': P['id'], f'V_{k}_LNF': f'org.kde.polygon94.{k}.desktop',
                f'V_{k}_WALL': P['id'], f'V_{k}_SOLID': SOLIDS[P['id']], f'V_{k}_KONSOLE': P['id'], f'V_{k}_ICONS': P['icons'], f'V_{k}_LABEL': P['label']})
theme_env(ROOT, env)
print('built', ROOT)
