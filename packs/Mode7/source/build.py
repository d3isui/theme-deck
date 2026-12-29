"""Mode 7 — 16-bit console era: JRPG text-box windows, banded gradients, ABXY buttons.
Light 'Console' (grey & lavender shell), dark 'Night' (blue text boxes)."""
import sys, os, shutil
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kcommon import *
from kpixel import *
from kgen import splash_qml

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
A_, B_, X_, Y_ = (220, 40, 48), (240, 190, 30), (40, 90, 210), (30, 160, 80)

CONSOLE = dict(key='console', label='Console (light)', id='Mode7Console', name='Mode 7 Console',
    win=(214, 214, 222), view=(234, 234, 240), surf=(198, 198, 210), header=(206, 206, 216),
    text=(36, 32, 60), muted=(100, 96, 128), accent=(88, 72, 176), selbg=(88, 72, 176), seltext=(255, 255, 255),
    link=(70, 60, 170), visited=(140, 70, 150), pos=(30, 140, 70), neu=(200, 130, 20), neg=(200, 40, 52),
    tb_top=(232, 230, 244), tb_bot=(196, 192, 222), border=(96, 80, 184), outline=(36, 32, 60), shadow=(60, 56, 90),
    title_text=(36, 32, 60), comp_bg=(20, 18, 48), comp_text=(240, 240, 255), icons='breeze')
NIGHT = dict(key='night', label='Night (dark)', id='Mode7Night', name='Mode 7 Night',
    win=(22, 26, 92), view=(12, 12, 40), surf=(34, 40, 120), header=(26, 30, 100),
    text=(244, 244, 255), muted=(158, 162, 214), accent=(150, 130, 255), selbg=(96, 80, 220), seltext=(255, 255, 255),
    link=(170, 180, 255), visited=(220, 150, 230), pos=(90, 220, 130), neu=(255, 200, 60), neg=(255, 90, 100),
    tb_top=(52, 72, 196), tb_bot=(10, 12, 70), border=(244, 244, 255), outline=(0, 0, 0), shadow=(0, 0, 0),
    title_text=(255, 255, 255), comp_bg=(214, 214, 222), comp_text=(36, 32, 60), icons='breeze-dark')
VARIANTS = (CONSOLE, NIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CONSOLE:
        ansi = [((36, 32, 60), (100, 96, 128)), ((200, 36, 44), (232, 80, 88)), ((26, 140, 70), (50, 170, 96)), ((180, 130, 10), (220, 170, 40)),
                ((36, 80, 200), (80, 120, 232)), ((110, 80, 190), (150, 120, 220)), ((30, 130, 160), (60, 170, 200)), ((180, 180, 196), (250, 250, 255))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])
    else:
        ansi = [((20, 22, 70), (90, 96, 160)), ((255, 90, 100), (255, 140, 146)), ((90, 220, 130), (150, 240, 176)), ((255, 210, 70), (255, 230, 140)),
                ((100, 140, 255), (160, 186, 255)), ((190, 140, 255), (220, 186, 255)), ((90, 210, 240), (150, 232, 250)), ((200, 202, 236), (255, 255, 255))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def textbox(img, W, H, P, ins=(0, 0, 0, 0), body='flat', sh=0, open_bottom=False, band=None):
    il, it, ir, ib = ins
    y, x = np.mgrid[0:H, 0:W]
    y1 = H - ib + (6 if open_bottom else 0)
    if sh:
        s = stair_mask(H, W, il + sh, it + sh, W - ir + sh, y1 + sh, 3)
        img[s] = rgba(P['shadow'], 120)
    m0 = stair_mask(H, W, il, it, W - ir, y1, 3)
    m1 = stair_mask(H, W, il + 1, it + 1, W - ir - 1, y1 - 1, 2)
    m2 = stair_mask(H, W, il + 3, it + 3, W - ir - 3, y1 - 3, 1)
    img[m0] = rgba(P['outline']); img[m1] = rgba(P['border'])
    if body == 'band':
        banded(img, 0, it + 3, W, band or (y1 - 3), P['tb_top'], P['tb_bot'], 8, mask=m2)
        if band: img[m2 & (y >= band)] = rgba(P['win'])
    else:
        img[m2] = rgba(P['win'] if body == 'flat' else body)
    return m2

def cursor(img, x, y, col, outline):
    shape = ['#.....', '##....', '###...', '####..', '###...', '##....', '#.....']
    for j, row in enumerate(shape):
        for i, ch in enumerate(row):
            if ch == '#':
                img[y + j, x + i] = rgba(col)
                for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    yy, xx = y + j + dy, x + i + dx
                    if 0 <= yy < img.shape[0] and 0 <= xx < img.shape[1] and img[yy, xx, 3] == 0:
                        img[yy, xx] = rgba(outline)

STYLE_SVGS = {}
def build_style(P):
    sid = P['id']; DT = f'{PKG}/plasma/desktoptheme/{sid}'; out = {}
    s = SvgSheet()
    add_frame(s, '', frame_raster(7, 7, 10, 10, paint=lambda img, W, H: textbox(img, W, H, P, (0, 0, 3, 3), sh=3)), (10, 10, 13, 13))
    out['dialogs/background.svg'] = s
    s = SvgSheet()
    def hdr(img, W, H):
        m = textbox(img, W, H, P, open_bottom=True, body='band', band=H)
        img[H - 1, 3:W - 3] = rgba(P['border'])
    add_frame(s, 'header', frame_raster(7, 7, 7, 7, paint=hdr), (10, 10, 10, 10))
    def ftr(img, W, H):
        flip = np.zeros_like(img); textbox(flip, W, H, P, open_bottom=True); img[:] = flip[::-1]
        img[0, 3:W - 3] = rgba(P['border'])
    add_frame(s, 'footer', frame_raster(7, 7, 7, 7, paint=ftr), (10, 10, 10, 10))
    out['widgets/plasmoidheading.svg'] = s
    s = SvgSheet()
    for pre in ['', 'north', 'south', 'east', 'west']:
        add_frame(s, pre, frame_raster(8, 8, 8, 8, paint=lambda img, W, H: textbox(img, W, H, P, body='band')), (4, 4, 4, 4))
    out['widgets/panel-background.svg'] = s
    s = SvgSheet()
    def task(kind):
        def paint(img, W, H):
            if kind in ('focus', 'hover'):
                y, x = np.mgrid[0:H, 0:W]
                m = stair_mask(H, W, 1, 2, W - 1, H - 2, 2)
                img[m] = rgba(P['border'] if P is CONSOLE else P['tb_top'], 70 if kind == 'hover' else 110)
            if kind == 'focus': cursor(img, 3, H // 2 - 3, (255, 255, 255), P['outline'])
            if kind == 'hover': cursor(img, 3, H // 2 - 3, P['muted'], P['outline'])
            if kind == 'normal': img[H // 2 - 1:H // 2 + 1, 4:6] = rgba(P['text'], 200)
            if kind == 'minimized': img[H // 2 - 1:H // 2 + 1, 4:6] = rgba(P['muted'], 140)
            if kind == 'attention':
                img[H // 2 - 5:H // 2 + 1, 4:6] = rgba(A_); img[H // 2 + 2:H // 2 + 4, 4:6] = rgba(A_)
        return paint
    for name in ['normal', 'focus', 'hover', 'attention', 'minimized']:
        pieces = frame_raster(12, 8, 6, 8, paint=task(name))
        for loc in ['', 'south', 'north', 'east', 'west']:
            add_frame(s, f'{loc}-{name}' if loc else name, pieces, (12, 4, 4, 4))
    out['widgets/tasks.svg'] = s
    s = SvgSheet()
    add_frame(s, '', frame_raster(7, 7, 9, 9, paint=lambda img, W, H: textbox(img, W, H, P, (0, 0, 2, 2), sh=2)), (10, 8, 12, 10))
    out['widgets/tooltip.svg'] = s
    s = SvgSheet()
    add_frame(s, '', frame_raster(7, 7, 10, 10, paint=lambda img, W, H: textbox(img, W, H, P, (0, 0, 3, 3), sh=3)), (12, 12, 15, 15))
    out['widgets/background.svg'] = s
    s = SvgSheet()
    add_frame(s, 'normal', frame_raster(12, 4, 4, 4, paint=lambda img, W, H: None), (14, 4, 6, 4))
    def vi(kind):
        def paint(img, W, H):
            m = stair_mask(H, W, 0, 0, W, H, 2)
            if kind.startswith('selected'):
                banded(img, 0, 0, W, H, mix(P['selbg'], (255, 255, 255), 0.25), P['selbg'], 4, mask=m)
                cursor(img, 3, H // 2 - 3, (255, 255, 255), P['outline'])
            else:
                img[m] = rgba(P['text'], 26)
        return paint
    for st in ['hover', 'focus', 'selected', 'selected+hover']:
        add_frame(s, st, frame_raster(12, 6, 4, 6, paint=vi(st)), (14, 4, 6, 4))
    out['widgets/viewitem.svg'] = s
    for rel, sheet in out.items():
        w(f'{DT}/{rel}', sheet.to_svg())
    desktoptheme_meta(DT, sid, P['name'], 'JRPG text boxes and banded gradients.')
    STYLE_SVGS[sid] = {k: f'{DT}/{k}' for k in out}
for P in VARIANTS:
    build_style(P)

# ------------------------------------------------------------------ aurorae
BORD, TT, SH = 4, 30, 4
def deco(P, active):
    L, T, R, B, C = BORD, TT, BORD + SH, BORD + SH, 8
    W, H = L + C + R, T + C + B
    img = np.zeros((H, W, 4), np.uint8)
    Pa = P if active else dict(P, border=mix(P['border'], P['win'], 0.55), tb_top=mix(P['tb_top'], P['win'], 0.6), tb_bot=mix(P['tb_bot'], P['win'], 0.6))
    textbox(img, W, H, Pa, (0, 0, SH, SH), body='band', band=TT - 1, sh=SH if active else 2)
    img[TT - 1, 3:W - SH - 3] = rgba(Pa['border'])
    return slice9(img, L, T, R, B, C)
def deco_max(P, active):
    L, T, R, B, C = 2, TT, 2, 2, 8
    W, H = L + C + R, T + C + B
    img = np.zeros((H, W, 4), np.uint8); img[:] = rgba(P['win'])
    banded(img, 0, 0, W, TT - 1, P['tb_top'] if active else P['win'], P['tb_bot'] if active else P['win'], 8)
    img[TT - 1, :] = rgba(P['border'])
    return slice9(img, L, T, R, B, C)
def disc(size):
    y, x = np.mgrid[0:size, 0:size] + 0.5
    r = size / 2
    return np.hypot(x - r, y - r) <= r - 0.3
def button_raster(P, kind, st):
    img = np.zeros((22, 22, 4), np.uint8)
    col = {'close': A_, 'maximize': Y_, 'restore': Y_, 'minimize': X_, 'keepabove': B_}.get(kind, (150, 150, 170))
    if st in ('inactive', 'deactivated'): col = mix(P['muted'], P['win'], 0.15 if st == 'inactive' else 0.55)
    hov, prs = st.startswith('hover'), st.startswith('pressed')
    d = disc(18); o = disc(20)
    img[1:21, 1:21][o] = rgba(P['outline'])
    c2 = mix(col, (0, 0, 0), 0.3) if prs else col
    img[2:20, 2:20][d] = rgba(c2)
    if not prs:   # 16-bit highlight
        img[5:7, 6:10] = rgba(mix(col, (255, 255, 255), 0.6)); img[7:9, 5:7] = rgba(mix(col, (255, 255, 255), 0.4))
    if hov or prs:
        G = {'close': ['#...#', '.#.#.', '..#..', '.#.#.', '#...#'], 'minimize': ['.....', '.....', '#####', '.....', '.....'],
             'maximize': ['#####', '#...#', '#...#', '#...#', '#####'], 'restore': ['.####', '.#..#', '####.', '#..#.', '####.'],
             'keepabove': ['..#..', '.###.', '#####', '..#..', '..#..'], 'keepbelow': ['..#..', '..#..', '#####', '.###.', '..#..'],
             'alldesktops': ['##.##', '##.##', '.....', '##.##', '##.##'], 'shade': ['#####', '.....', '.###.', '.....', '..#..'],
             'help': ['.###.', '#...#', '..##.', '.....', '..#..']}[kind]
        for j, row in enumerate(G):
            for i, ch in enumerate(row):
                if ch == '#': img[6 + j * 2:8 + j * 2, 6 + i * 2:8 + i * 2] = rgba((255, 255, 255))
    return img
STATES = BUTTON_STATES
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    s = SvgSheet()
    s.add_frame('decoration', deco(P, True)); s.add_frame('decoration-inactive', deco(P, False))
    s.add_frame('decoration-maximized', deco_max(P, True)); s.add_frame('decoration-maximized-inactive', deco_max(P, False))
    w(f'{AU}/decoration.svg', s.to_svg())
    for kind in BUTTON_KINDS:
        bs = SvgSheet()
        for st in STATES: bs.add(st, button_raster(P, kind, st))
        w(f'{AU}/{kind}.svg', bs.to_svg())
    aurorae_rc(AU, P['id'], {
        'ActiveTextColor': c(P['title_text']) + ',255', 'InactiveTextColor': c(P['muted']) + ',255',
        'UseTextShadow': 'true' if P is NIGHT else 'false', 'ActiveTextShadowColor': '0,0,0,255', 'TextShadowOffsetX': 1, 'TextShadowOffsetY': 1,
        'TitleAlignment': 'Left', 'TitleVerticalAlignment': 'Center', 'Animation': 0, 'HaloActive': 'false', 'HaloInactive': 'false',
        'Shadow': 'true', 'DecorationPosition': 0, 'DecorationPositon': 0}, {
        'BorderLeft': BORD, 'BorderRight': BORD, 'BorderBottom': BORD, 'TitleEdgeTop': 4, 'TitleEdgeBottom': 4,
        'TitleEdgeLeft': 8, 'TitleEdgeRight': 6, 'TitleEdgeTopMaximized': 4, 'TitleEdgeBottomMaximized': 4,
        'TitleEdgeLeftMaximized': 8, 'TitleEdgeRightMaximized': 6, 'TitleBorderLeft': 8, 'TitleBorderRight': 8, 'TitleHeight': 22,
        'ButtonWidth': 22, 'ButtonHeight': 22, 'ButtonSpacing': 3, 'ButtonMarginTop': 0, 'ButtonMarginTopMaximized': 0,
        'ExplicitButtonSpacer': 8, 'PaddingTop': 0, 'PaddingLeft': 0, 'PaddingRight': SH, 'PaddingBottom': SH})
    aurorae_meta(AU, P['id'], P['name'], 'Text-box frame, banded title, ABXY buttons')

# ------------------------------------------------------------------ wallpaper: a Mode-7 floor
def wall(P):
    def make(W, H):
        w2, h2 = W // 2, H // 2
        y, x = np.mgrid[0:h2, 0:w2].astype(np.float32)
        hz = 0.46 * h2
        img = np.zeros((h2, w2, 3), np.float32)
        if P is CONSOLE: sky_t, sky_b, f1, f2 = (150, 140, 220), (236, 232, 250), (178, 170, 220), (120, 104, 196)
        else: sky_t, sky_b, f1, f2 = (8, 8, 40), (60, 70, 190), (40, 50, 150), (14, 16, 70)
        t = np.clip(y / hz, 0, 0.999); band = np.floor(t * 10) / 9
        img[:] = (np.array(sky_t) * (1 - band[..., None]) + np.array(sky_b) * band[..., None])
        # distant hills, pixel silhouette
        hill = hz - (np.abs(np.sin(x / w2 * 9)) * 18 + np.abs(np.sin(x / w2 * 23 + 1)) * 8) * (h2 / 720)
        img[(y < hz) & (y > hill)] = np.array(f2) * 0.85
        # floor: perspective checkerboard
        fl = y >= hz
        dz = np.maximum(y - hz, 1)
        Z = (h2 * 0.9) / dz
        X = (x - w2 / 2) * Z / (w2 * 0.5)
        chk = ((np.floor(X * 3) + np.floor(Z * 1.5)) % 2) == 0
        fog = np.clip(dz / (h2 - hz), 0, 1)[..., None]
        col = np.where(chk[..., None], np.array(f1, np.float32), np.array(f2, np.float32))
        img = np.where(fl[..., None], col * (0.55 + 0.45 * fog) + np.array(sky_b) * (1 - fog) * 0.45, img)
        if P is NIGHT:
            rng = np.random.default_rng(16)
            st = (rng.random((h2, w2)) < 0.002) & (y < hz * 0.9)
            img[st] = (255, 255, 255)
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.NEAREST)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    bg = '#0c0c28' if P is NIGHT else '#d6d6de'; fg = '#ffffff' if P is NIGHT else '#24203c'
    lnf(PKG, f"org.kde.mode7.{P['key']}.desktop", P['name'], 'JRPG text boxes and a Mode 7 floor.', P['id'], P['id'], P['id'], P['icons'],
        splash_qml(bg, fg, hx(P['accent']), 'MODE 7', 'NOW LOADING', 'monospace', 'blocks', letter=8, weight='Font.Bold', size=48))

copy_static(os.path.join(HERE, 'widgets', 'org.kde.mode7.party'), f'{PKG}/plasma/plasmoids/org.kde.mode7.party')
for f in ['hud.sh', 'parse.js']:
    shutil.copy(os.path.join(HERE, '..', '..', '..', 'kit', 'static', 'probe', f), f'{PKG}/plasma/plasmoids/org.kde.mode7.party/contents/code/{f}')

env = dict(THEME='Mode 7', SLUG='mode7', VARIANTS='console night', DEFAULT='night', ALIASES='light=console dark=night',
           OWNED=' '.join([f'plasma/desktoptheme/{p["id"]}' for p in VARIANTS] + [f'aurorae/themes/{p["id"]}' for p in VARIANTS] +
                          [f'color-schemes/{p["id"]}.colors' for p in VARIANTS] + [f'konsole/{p["id"]}.colorscheme' for p in VARIANTS] +
                          [f'wallpapers/{p["id"]}' for p in VARIANTS] + [f'plasma/look-and-feel/org.kde.mode7.{p["key"]}.desktop' for p in VARIANTS]),
           WIDGETS='org.kde.mode7.party@60,60,440,420')
for P in VARIANTS:
    k = P['key']
    env.update({f'V_{k}_COLORS': P['id'], f'V_{k}_PLASMA': P['id'], f'V_{k}_DECO': P['id'], f'V_{k}_LNF': f'org.kde.mode7.{k}.desktop',
                f'V_{k}_WALL': P['id'], f'V_{k}_SOLID': SOLIDS[P['id']], f'V_{k}_KONSOLE': P['id'], f'V_{k}_ICONS': P['icons'], f'V_{k}_LABEL': P['label']})
theme_env(ROOT, env)
print('built', ROOT)
