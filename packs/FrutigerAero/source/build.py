"""Frutiger Aero — XP/7-era glass. Light 'Sky', dark 'Night'."""
import sys, os, json
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
WHITE, BLACK = (255, 255, 255), (0, 0, 0)

LIGHT = dict(key='light', label='Sky (light)', id='AeroSky', name='Frutiger Aero Sky',
    win=(240, 245, 251), view=(255, 255, 255), surf=(228, 237, 248), header=(225, 236, 248),
    text=(27, 42, 58), muted=(93, 113, 134), accent=(51, 153, 255), selbg=(51, 153, 255), seltext=WHITE,
    link=(0, 102, 204), visited=(102, 68, 170), pos=(60, 176, 67), neu=(230, 145, 30), neg=(214, 58, 58),
    hover=(102, 187, 255), comp_bg=(20, 32, 48), comp_text=(235, 243, 250), tip_bg=(250, 252, 255), icons='breeze',
    # glass
    g_top=(122, 178, 230), g_mid=(158, 202, 240), g_bot=(190, 220, 246), g_alpha=0.88, g_line=(42, 66, 98),
    gi_top=(214, 226, 238), gi_bot=(226, 234, 243), gloss=0.42, title=(18, 30, 46), title_in=(90, 104, 122), shadow=0.38)
DARK = dict(key='dark', label='Night (dark)', id='AeroNight', name='Frutiger Aero Night',
    win=(27, 37, 51), view=(18, 26, 36), surf=(36, 50, 70), header=(31, 43, 59),
    text=(232, 241, 251), muted=(142, 163, 186), accent=(79, 176, 255), selbg=(43, 134, 214), seltext=WHITE,
    link=(110, 180, 255), visited=(180, 150, 255), pos=(110, 210, 110), neu=(255, 180, 70), neg=(255, 100, 100),
    hover=(120, 200, 255), comp_bg=(12, 18, 26), comp_text=(232, 241, 251), tip_bg=(30, 42, 58), icons='breeze-dark',
    g_top=(30, 44, 64), g_mid=(40, 58, 82), g_bot=(48, 68, 94), g_alpha=0.90, g_line=(0, 0, 0),
    gi_top=(42, 48, 58), gi_bot=(48, 55, 66), gloss=0.16, title=(240, 246, 252), title_in=(140, 152, 168), shadow=0.55)
VARIANTS = (LIGHT, DARK)

# ------------------------------------------------------------------ colour schemes + konsole
KON = {}
ANSI_L = [((40, 48, 58), (110, 120, 135)), ((204, 51, 51), (236, 88, 88)), ((56, 146, 46), (88, 186, 76)),
          ((196, 136, 16), (226, 172, 48)), ((30, 110, 210), (70, 150, 240)), ((150, 70, 180), (188, 110, 218)),
          ((18, 146, 168), (58, 188, 204)), ((196, 206, 218), (238, 244, 250))]
ANSI_D = [((30, 40, 54), (96, 112, 132)), ((255, 96, 96), (255, 138, 138)), ((110, 210, 100), (150, 236, 140)),
          ((255, 196, 80), (255, 220, 130)), ((90, 170, 255), (140, 200, 255)), ((200, 130, 255), (222, 170, 255)),
          ((70, 214, 230), (130, 236, 245)), ((200, 214, 230), (245, 250, 255))]
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is LIGHT:
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], WHITE, P['text'], ANSI_L, bg_intense=(232, 240, 250))
    else:
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], (12, 22, 34), (225, 238, 250), ANSI_D, bg_intense=(24, 38, 56))

# ------------------------------------------------------------------ plasma style "FrutigerAero" (follows scheme)
DT = f'{PKG}/plasma/desktoptheme/FrutigerAero'
STYLE = {'Text': hx(LIGHT['text']), 'Background': hx(LIGHT['win']), 'Highlight': hx(LIGHT['selbg']),
         'NeutralText': hx(LIGHT['neu']), 'NegativeText': hx(LIGHT['neg']), 'PositiveText': hx(LIGHT['pos']),
         'ViewBackground': hx(LIGHT['view']), 'ViewText': hx(LIGHT['text'])}
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'NeutralText': hx(P['neu']),
            'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'ViewBackground': hx(P['view']), 'ViewText': hx(P['text'])}
BG = lambda a: cls('Background', a)

def glass_frame(s, pre, r, alpha, gloss_split, inner=True, outer_a=0.45, T=None, C=8):
    """Rounded glass: class fill + white gloss on the upper part (centre stretches) + double border."""
    T = T or max(r, 4)
    L = R = B = T
    def ex(n, x, y, w_, h_):
        out = []
        # gloss: only centre/top/left/right are tall enough to matter; centre is stretched so the gradient scales
        if n == 'center':
            d_, p_ = grad(x, y, x, y + h_, [(0, WHITE, 0.20), (gloss_split, WHITE, 0.08), (gloss_split + 0.001, WHITE, 0.0), (1, WHITE, 0.03)])
            out += [d_, rect(x, y, w_, h_, p_)]
        if n == 'top':
            out.append(rect(x, y + 1, w_, h_ - 1, hexp(WHITE, 0.20)))
        if inner:
            if n == 'top': out.append(rect(x, y + 1, w_, 1, hexp(WHITE, 0.45)))
            if n == 'bottom': out.append(rect(x, y + h_ - 2, w_, 1, hexp(WHITE, 0.18)))
            if n == 'left': out.append(rect(x + 1, y, 1, h_, hexp(WHITE, 0.28)))
            if n == 'right': out.append(rect(x + w_ - 2, y, 1, h_, hexp(WHITE, 0.28)))
        return out
    frame(s, pre, L, T, R, B, C, fill=BG(alpha), line=hexp(BLACK, outer_a), radius=(r, r, r, r), extra=ex)

svgs = {}
s = Sheet(STYLE)
glass_frame(s, '', 7, 0.94, 0.12, T=8); s.margins('', 10, 10, 10, 10)
shadow_frame(s, 'shadow', 22, 8, 0.38, dy=4)
svgs['dialogs/background.svg'] = s

s = Sheet(STYLE)
def hdr(n, x, y, w_, h_):
    out = []
    if n in ('top', 'topleft', 'topright'):
        out.append(rect(x + (1 if n == 'topleft' else 0), y + 1, w_ - (1 if n != 'top' else 0), 1, hexp(WHITE, 0.45)))
    if n == 'center':
        d_, p_ = grad(x, y, x, y + h_, [(0, WHITE, 0.16), (1, WHITE, 0.04)])
        out += [d_, rect(x, y, w_, h_, p_)]
    if n in ('left', 'right'):
        out.append(rect(x + (1 if n == 'left' else 0), y, w_ - 1, h_, hexp(WHITE, 0.08)))
    if n in ('bottom', 'bottomleft', 'bottomright'):
        out.append(rect(x + (1 if n == 'bottomleft' else 0), y + h_ - 2, w_ - (1 if n != 'bottom' else 0), 1, hexp(WHITE, 0.35)))
    return out
frame(s, 'header', 8, 8, 8, 2, fill=BG(0.94), line=hexp(BLACK, 0.45), radius=(7, 7, 0, 0), extra=hdr)
s.margins('header', 10, 10, 10, 10)
frame(s, 'footer', 8, 2, 8, 8, fill=BG(0.94), line=hexp(BLACK, 0.45), radius=(0, 0, 7, 7),
      extra=lambda n, x, y, w_, h_: [rect(x, y + 1, w_, 1, hexp(WHITE, 0.35))] if n in ('top',) else [])
s.margins('footer', 10, 10, 10, 10)
svgs['widgets/plasmoidheading.svg'] = s

# taskbar glass: thin edges, gloss split at 48% of the bar height in the stretched centre
s = Sheet(STYLE)
def bar_ex(n, x, y, w_, h_):
    out = []
    if n == 'center':
        d_, p_ = grad(x, y, x, y + h_, [(0, WHITE, 0.26), (0.47, WHITE, 0.10), (0.48, WHITE, 0.0), (1, WHITE, 0.06)])
        out += [d_, rect(x, y, w_, h_, p_)]
    if n in ('top', 'topleft', 'topright'):
        out.append(rect(x, y + 1, w_, 1, hexp(WHITE, 0.50)))
    return out
for pre in ['', 'north', 'south', 'east', 'west']:
    frame(s, pre, 4, 3, 4, 3, fill=BG(0.72), line=hexp(BLACK, 0.55), radius=(3, 3, 3, 3), extra=bar_ex)
    s.margins(pre, 3, 3, 3, 3)
shadow_frame(s, 'shadow', 14, 4, 0.30, dy=0)
svgs['widgets/panel-background.svg'] = s

# task buttons: rounded glass
s = Sheet(STYLE)
def task(fill_a, top_a, line_a, glow=None):
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'center':
            d_, p_ = grad(x, y, x, y + h_, [(0, WHITE, top_a), (0.48, WHITE, top_a * 0.4), (0.49, WHITE, 0.0), (1, WHITE, 0.0)])
            out += [d_, rect(x, y, w_, h_, p_)]
            if glow:
                c_, ga = glow
                d2, p2 = grad(x, y, x, y + h_, [(0, c_, 0.0), (0.55, c_, ga * 0.4), (1, c_, ga)])
                out += [d2, rect(x, y, w_, h_, p2)]
        if n == 'top': out.append(rect(x, y + 1, w_, 1, hexp(WHITE, line_a * 0.8)))
        return out
    return ex
TASKS = {
    'normal': (0.05, 0.14, 0.30, None),
    'focus': (0.16, 0.30, 0.60, ((90, 170, 255), 0.35)),
    'hover': (0.12, 0.26, 0.55, ((120, 200, 255), 0.55)),
    'attention': (0.10, 0.22, 0.55, ((255, 150, 40), 0.75)),
    'minimized': (0.03, 0.08, 0.20, None),
}
for name, (fa, ta, la, glow) in TASKS.items():
    for loc in ['', 'south', 'north', 'east', 'west']:
        pre = f'{loc}-{name}' if loc else name
        frame(s, pre, 5, 5, 5, 5, fill=hexp(WHITE, fa), line=hexp(BLACK, 0.35 + la * 0.3), radius=(4, 4, 4, 4), extra=task(fa, ta, la, glow))
        s.margins(pre, 5, 5, 5, 5)
svgs['widgets/tasks.svg'] = s

s = Sheet(STYLE)
def tip_ex(n, x, y, w_, h_):
    if n != 'center': return []
    d_, p_ = grad(x, y, x, y + h_, [(0, WHITE, 0.30), (1, WHITE, 0.0)])
    return [d_, rect(x, y, w_, h_, p_)]
frame(s, '', 6, 6, 6, 6, fill=BG(0.97), line=cls('Text', 0.35), radius=(4, 4, 4, 4), extra=tip_ex)
s.margins('', 8, 6, 8, 6)
shadow_frame(s, 'shadow', 10, 4, 0.30, dy=2)
svgs['widgets/tooltip.svg'] = s

s = Sheet(STYLE)
glass_frame(s, '', 9, 0.62, 0.35, T=10); s.margins('', 12, 12, 12, 12)
shadow_frame(s, 'shadow', 18, 10, 0.30, dy=3)
svgs['widgets/background.svg'] = s

s = Sheet(STYLE)
def vi(fa, la, gloss=0.35):
    def ex(n, x, y, w_, h_):
        if n == 'center':
            d_, p_ = grad(x, y, x, y + h_, [(0, WHITE, gloss), (1, WHITE, 0.0)])
            return [d_, rect(x, y, w_, h_, p_)]
        return []
    return ex
frame(s, 'normal', 4, 4, 4, 4, fill=None); s.margins('normal', 6, 4, 6, 4)
for pre, fa, la in [('hover', 0.10, 0.35), ('focus', 0.06, 0.45), ('selected', 0.20, 0.60), ('selected+hover', 0.28, 0.75)]:
    frame(s, pre, 4, 4, 4, 4, fill=cls('Highlight', fa), line=cls('Highlight', la), radius=(3, 3, 3, 3), extra=vi(fa, la))
    s.margins(pre, 6, 4, 6, 4)
svgs['widgets/viewitem.svg'] = s

for rel, sheet in svgs.items():
    w(f'{DT}/{rel}', sheet.svg())
desktoptheme_meta(DT, 'FrutigerAero', 'Frutiger Aero', 'Glossy glass in the XP/7 tradition. Follows your colour scheme.', blur=True)
STYLE_SVGS = {k: f'{DT}/{k}' for k in svgs}

# ------------------------------------------------------------------ aurorae (glass, per variant)
PL, PR, PT, PB, SPREAD, DY = 18, 18, 12, 24, 18, 4
BORD, TT, RAD = 7, 30, 7
TL_W = PL + 150     # wide top-left corner: carries the glass streaks
TR_W = 140 + PR
def deco_set(P, s):
    def build(active, maximized=False):
        if maximized:
            col = P['g_mid'] if active else P['gi_top']
            frame(s, 'decoration-maximized' + ('' if active else '-inactive'), 2, TT, 2, 2,
                  fill=hexp(col, 1.0), extra=lambda n, x, y, w_, h_: ([*vgrad_rect(x, y, w_, h_ // 2, [(0, WHITE, P['gloss'] * 0.6), (1, WHITE, 0.05)])] if n in ('top', 'topleft', 'topright') and active else []))
            return
        L, T, R, B, C = TL_W, PT + TT, TR_W, BORD + PB, 8
        H, W = T + C + B, L + C + R
        sdf = rounded_rect_sdf(H, W, PL, PT + DY, W - PR, H - PB + DY, RAD, 2)
        body = rounded_rect_sdf(H, W, PL, PT, W - PR, H - PB, RAD, 2)
        a = shadow_alpha(sdf, SPREAD, P['shadow'] * (1 if active else 0.6), body)
        img = np.zeros((H, W, 4), np.uint8); img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
        top, mid, bot = (P['g_top'], P['g_mid'], P['g_bot']) if active else (P['gi_top'], P['gi_top'], P['gi_bot'])
        ga = P['g_alpha'] if active else P['g_alpha'] - 0.06
        line = hexp(P['g_line'], 0.62 if active else 0.38)
        def body(n, x, y, w_, h_):
            out = []
            bx0 = x + (PL if n in ('topleft', 'left', 'bottomleft') else 0)
            bw = w_ - (PL if n in ('topleft', 'left', 'bottomleft') else 0) - (PR if n in ('topright', 'right', 'bottomright') else 0)
            if n in ('topleft', 'top', 'topright'):
                by0 = y + PT
                d_, p_ = grad(0, by0, 0, by0 + TT, [(0, top, ga), (0.55, mid, ga), (1, bot, ga)])
                rr = (RAD if n == 'topleft' else 0, RAD if n == 'topright' else 0)
                out += [d_, path(rrect_path(bx0, by0, bw, h_ - PT, rr[0], rr[1], 0, 0), p_)]
                # gloss over the upper title
                d2, p2 = grad(0, by0, 0, by0 + TT, [(0, WHITE, P['gloss']), (0.5, WHITE, P['gloss'] * 0.35), (0.51, WHITE, 0.0), (1, WHITE, 0.0)])
                gx0 = bx0 + (1 if n == 'topleft' else 0); gw = bw - (1 if n == 'topleft' else 0) - (1 if n == 'topright' else 0)
                out += [d2, path(rrect_path(gx0, by0 + 1, gw, TT // 2, max(rr[0] - 1, 0), max(rr[1] - 1, 0), 0, 0), p2)]
                out.append(path(rrect_path(bx0, by0, bw, h_ - PT, rr[0], rr[1], 0, 0) + ' ' +
                                rrect_path(bx0 + (1 if n == 'topleft' else 0), by0 + 1, bw - (1 if n != 'top' else 0), h_ - PT - 1,
                                           max(rr[0] - 1, 0), max(rr[1] - 1, 0), 0, 0), line, evenodd=True))
                out.append(rect(bx0 + (2 if n == 'topleft' else 0), by0 + 1, bw - (2 if n != 'top' else 0) - (1 if n == 'topright' else 0), 1, hexp(WHITE, 0.55 if active else 0.3)))
                if n == 'topleft' and active:   # diagonal glass streaks
                    for k, (sx, sw, sa) in enumerate([(40, 18, 0.16), (66, 8, 0.12), (110, 26, 0.10)]):
                        X = bx0 + sx
                        out.append(path(f'M{X},{by0 + 1} L{X + sw},{by0 + 1} L{X + sw - 22},{by0 + TT} L{X - 22},{by0 + TT} Z', hexp(WHITE, sa * (1.6 if P is DARK else 1))))
                if n == 'top' or n == 'topright' or n == 'topleft':  # inner border line at client top
                    ix0 = bx0 + (BORD if n == 'topleft' else 0)
                    iw = bw - (BORD if n == 'topleft' else 0) - (BORD if n == 'topright' else 0)
                    out.append(rect(ix0, by0 + TT - 1, iw, 1, hexp(BLACK, 0.30)))
            else:
                d_, p_ = grad(0, 0, 1, 0, [(0, bot, ga), (1, bot, ga)])
                if n in ('left', 'right'):
                    out.append(rect(bx0, y, bw, h_, hexp(bot, ga)))
                    if n == 'left':
                        out += [rect(bx0, y, 1, h_, line), rect(bx0 + 1, y, 1, h_, hexp(WHITE, 0.35)), rect(bx0 + BORD - 1, y, 1, h_, hexp(BLACK, 0.30))]
                    else:
                        out += [rect(bx0 + bw - 1, y, 1, h_, line), rect(bx0 + bw - 2, y, 1, h_, hexp(WHITE, 0.35)), rect(bx0 + bw - BORD, y, 1, h_, hexp(BLACK, 0.30))]
                elif n == 'center':
                    out.append(rect(x, y, w_, h_, hexp(bot, ga)))
                else:  # bottom row
                    bh = h_ - PB
                    out.append(rect(bx0, y, bw, bh, hexp(bot, ga)))
                    out.append(rect(bx0, y + bh - 1, bw, 1, line))
                    out.append(rect(bx0, y + bh - 2, bw, 1, hexp(WHITE, 0.25)))
                    if n == 'bottomleft': out += [rect(bx0, y, 1, bh, line), rect(bx0 + BORD - 1, y, 1, bh - BORD + 1, hexp(BLACK, 0.30))]
                    if n == 'bottomright': out += [rect(bx0 + bw - 1, y, 1, bh, line), rect(bx0 + bw - BORD, y, 1, bh - BORD + 1, hexp(BLACK, 0.30))]
                    if n in ('bottom', 'bottomleft', 'bottomright'):
                        ix0 = bx0 + (BORD - 1 if n == 'bottomleft' else 0)
                        iw = bw - (BORD - 1 if n == 'bottomleft' else 0) - (BORD - 1 if n == 'bottomright' else 0)
                        out.append(rect(ix0, y + bh - BORD, iw, 1, hexp(BLACK, 0.30)))
            return out
        frame(s, 'decoration' + ('' if active else '-inactive'), L, T, R, B, C, fill=None, shadow_img=img, extra=body)
        if active:  # blur region = body, same padding
            def mk(n, x, y, w_, h_):
                bx0 = x + (PL if n in ('topleft', 'left', 'bottomleft') else 0)
                bw = w_ - (PL if n in ('topleft', 'left', 'bottomleft') else 0) - (PR if n in ('topright', 'right', 'bottomright') else 0)
                by0 = y + (PT if n in ('topleft', 'top', 'topright') else 0)
                bh = h_ - (PT if n in ('topleft', 'top', 'topright') else 0) - (PB if n in ('bottomleft', 'bottom', 'bottomright') else 0)
                return [rect(bx0, by0, bw, bh, hexp(BLACK))]
            frame(s, 'mask', L, T, R, B, C, fill=None, extra=mk)
    build(True); build(False); build(True, True); build(False, True)

def caption(P):
    light = P is LIGHT
    def draw(kind, st, bw, bh):
        close = kind == 'close'
        inactive = st in ('inactive', 'deactivated')
        hov = st.startswith('hover'); prs = st.startswith('pressed')
        rl = 4 if kind in ('minimize', 'help', 'shade', 'alldesktops', 'keepabove', 'keepbelow') else 0
        rr = 4 if kind in ('close', 'help', 'shade', 'alldesktops', 'keepabove', 'keepbelow') else 0
        if close:
            stops = [(0, (236, 152, 132), 1), (0.48, (214, 104, 84), 1), (0.5, (196, 70, 52), 1), (1, (214, 96, 70), 1)]
            if hov: stops = [(0, (255, 178, 150), 1), (0.48, (244, 110, 80), 1), (0.5, (230, 64, 40), 1), (1, (255, 120, 80), 1)]
            if prs: stops = [(0, (190, 90, 70), 1), (0.5, (150, 40, 28), 1), (1, (180, 60, 40), 1)]
            if inactive: stops = [(0, WHITE, 0.30), (0.5, WHITE, 0.12), (1, WHITE, 0.18)]
        else:
            stops = [(0, WHITE, 0.55), (0.48, WHITE, 0.22), (0.5, (120, 160, 210), 0.20), (1, (170, 205, 240), 0.35)]
            if not light: stops = [(0, WHITE, 0.30), (0.48, WHITE, 0.10), (0.5, BLACK, 0.10), (1, (90, 130, 180), 0.25)]
            if hov: stops = [(0, (200, 236, 255), 0.95), (0.48, (120, 196, 250), 0.9), (0.5, (60, 150, 230), 0.9), (1, (120, 220, 255), 0.95)]
            if prs: stops = [(0, (110, 160, 210), 1), (0.5, (40, 90, 160), 1), (1, (70, 140, 210), 1)]
            if inactive: stops = [(0, WHITE, 0.25), (0.5, WHITE, 0.08), (1, WHITE, 0.12)]
        d_, p_ = grad(0, 0, 0, bh, stops)
        out = [d_, path(rrect_path(0.5, 0, bw - 1, bh - 0.5, 0, 0, rr, rl), p_)]
        out.append(f'<path d="{rrect_path(0.5, 0, bw - 1, bh - 0.5, 0, 0, rr, rl)}" style="fill:none;stroke:{hx(P["g_line"])};stroke-opacity:{0.55 if not inactive else 0.3};stroke-width:1"/>')
        out.append(f'<path d="{rrect_path(1.5, 0.5, bw - 3, bh - 2, 0, 0, max(rr - 1, 0), max(rl - 1, 0))}" style="fill:none;stroke:#ffffff;stroke-opacity:{0.45 if not inactive else 0.2};stroke-width:1"/>')
        cx, cy = bw / 2, bh / 2
        G = {
            'close': f'M{cx - 4.5},{cy - 4} L{cx + 4.5},{cy + 4} M{cx + 4.5},{cy - 4} L{cx - 4.5},{cy + 4}',
            'minimize': f'M{cx - 4.5},{cy + 3.5} L{cx + 4.5},{cy + 3.5}',
            'maximize': f'M{cx - 5},{cy - 4} L{cx + 5},{cy - 4} L{cx + 5},{cy + 4} L{cx - 5},{cy + 4} Z M{cx - 5},{cy - 2.5} L{cx + 5},{cy - 2.5}',
            'restore': f'M{cx - 5},{cy - 1} L{cx + 2},{cy - 1} L{cx + 2},{cy + 5} L{cx - 5},{cy + 5} Z M{cx - 2},{cy - 1} L{cx - 2},{cy - 4} L{cx + 5},{cy - 4} L{cx + 5},{cy + 2} L{cx + 2},{cy + 2}',
            'keepabove': f'M{cx - 4},{cy + 2} L{cx},{cy - 3} L{cx + 4},{cy + 2}',
            'keepbelow': f'M{cx - 4},{cy - 2} L{cx},{cy + 3} L{cx + 4},{cy - 2}',
            'alldesktops': f'M{cx - 3},{cy - 3} L{cx + 3},{cy - 3} L{cx + 3},{cy + 3} L{cx - 3},{cy + 3} Z',
            'shade': f'M{cx - 4.5},{cy - 3} L{cx + 4.5},{cy - 3} M{cx - 4},{cy + 3} L{cx},{cy - 0.5} L{cx + 4},{cy + 3}',
            'help': f'M{cx - 2.5},{cy - 2} C{cx - 2.5},{cy - 4.5} {cx + 3},{cy - 4.5} {cx + 3},{cy - 1.5} C{cx + 3},{cy + 0.5} {cx},{cy} {cx},{cy + 2} M{cx},{cy + 4} L{cx},{cy + 4.5}',
        }
        sw = 2.2 if close else 1.8
        gop = 0.35 if inactive else 1.0
        gcol = '#ffffff' if (close or not light or hov or prs) else '#ffffff'
        out.append(f'<path d="{G[kind]}" transform="translate(0,1)" style="fill:none;stroke:#0a1a2e;stroke-opacity:{0.55 * gop:.2f};stroke-width:{sw + 1.2};stroke-linecap:round;stroke-linejoin:round"/>')
        out.append(f'<path d="{G[kind]}" style="fill:none;stroke:{gcol};stroke-opacity:{gop:.2f};stroke-width:{sw};stroke-linecap:round;stroke-linejoin:round"/>')
        return '\n'.join(out)
    return draw

AURO = {}
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    s = Sheet()
    deco_set(P, s)
    w(f'{AU}/decoration.svg', s.svg())
    widths = {'close': 46}
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, caption(P), size=(28, 20), widths=widths)
    dark = P is DARK
    aurorae_rc(AU, P['id'], {
        'ActiveTextColor': c(P['title']) + ',255', 'InactiveTextColor': c(P['title_in']) + ',255',
        'UseTextShadow': 'true' if dark else 'false', 'ActiveTextShadowColor': '0,0,0,200', 'InactiveTextShadowColor': '0,0,0,0',
        'TextShadowOffsetX': 0, 'TextShadowOffsetY': 1, 'TitleAlignment': 'Left', 'TitleVerticalAlignment': 'Center',
        'Animation': 150, 'HaloActive': 'false' if dark else 'true', 'HaloInactive': 'false', 'Shadow': 'true',
        'DecorationPosition': 0, 'DecorationPositon': 0}, {
        'BorderLeft': BORD, 'BorderRight': BORD, 'BorderBottom': BORD,
        'TitleEdgeTop': 0, 'TitleEdgeBottom': 4, 'TitleEdgeLeft': 8, 'TitleEdgeRight': 6,
        'TitleEdgeTopMaximized': 0, 'TitleEdgeBottomMaximized': 4, 'TitleEdgeLeftMaximized': 8, 'TitleEdgeRightMaximized': 4,
        'TitleBorderLeft': 6, 'TitleBorderRight': 10, 'TitleHeight': 26,
        'ButtonWidth': 28, 'ButtonWidthMinimize': 28, 'ButtonWidthMaximizeRestore': 28, 'ButtonWidthClose': 46,
        'ButtonHeight': 20, 'ButtonSpacing': 0, 'ButtonMarginTop': 0, 'ButtonMarginTopMaximized': 0, 'ExplicitButtonSpacer': 8,
        'PaddingTop': PT, 'PaddingLeft': PL, 'PaddingRight': PR, 'PaddingBottom': PB})
    aurorae_meta(AU, P['id'], P['name'], 'Glossy XP/7 glass frame with caption buttons')

# ------------------------------------------------------------------ launcher orb (generic glossy sphere)
ORB = '''<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
<defs>
<radialGradient id="b" cx="32" cy="40" r="30" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#7fe0ff"/><stop offset="0.55" stop-color="#1e88d8"/><stop offset="1" stop-color="#0b3f86"/></radialGradient>
<radialGradient id="g" cx="32" cy="52" r="20" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#9dff7a" stop-opacity="0.9"/><stop offset="1" stop-color="#3cc43c" stop-opacity="0"/></radialGradient>
<linearGradient id="h" x1="0" y1="6" x2="0" y2="34" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#ffffff" stop-opacity="0.95"/><stop offset="1" stop-color="#ffffff" stop-opacity="0.05"/></linearGradient>
</defs>
<circle cx="32" cy="32" r="29" fill="url(#b)" stroke="#0a2c5c" stroke-width="2"/>
<circle cx="32" cy="32" r="29" fill="url(#g)"/>
<path d="M32 23 C38 23 42 27 42 32 C42 37 38 41 32 41 C26 41 22 37 22 32 C22 27 26 23 32 23 Z" fill="#ffffff" fill-opacity="0.18"/>
<path d="M26 26 L38 26 L38 38 L26 38 Z" fill="none" stroke="#ffffff" stroke-opacity="0.85" stroke-width="2.4" transform="rotate(45 32 32)"/>
<ellipse cx="32" cy="19" rx="21" ry="13" fill="url(#h)"/>
</svg>
'''
w(f'{ROOT}/assets/frutiger-orb.svg', ORB)

# ------------------------------------------------------------------ wallpapers
import cairocffi as cairo, cv2
def wall(P):
    dark = P is DARK
    def make(W, H):
        s_ = H / 1440
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
        g = cairo.LinearGradient(0, 0, 0, H)
        for o, col in ([(0, (6, 20, 46)), (0.55, (14, 52, 96)), (1, (8, 34, 60))] if dark else
                       [(0, (32, 120, 212)), (0.5, (128, 200, 244)), (0.78, (220, 244, 255)), (1, (200, 236, 250))]):
            g.add_color_stop_rgb(o, *[v / 255 for v in col])
        ctx.set_source(g); ctx.paint()
        # light rays from upper right
        cx, cy = 0.78 * W, -0.1 * H
        for k in range(14):
            a0 = np.pi * (0.48 + k * 0.045); a1 = a0 + 0.018 + 0.01 * (k % 3)
            ctx.move_to(cx, cy); ctx.line_to(cx + np.cos(a0) * 2 * W, cy + np.sin(a0) * 2 * W)
            ctx.line_to(cx + np.cos(a1) * 2 * W, cy + np.sin(a1) * 2 * W); ctx.close_path()
            ctx.set_source_rgba(1, 1, 1, 0.05 if not dark else 0.025); ctx.fill()
        if dark:   # aurora ribbon
            for k in range(3):
                ctx.move_to(0, 0.32 * H + k * 20 * s_)
                ctx.curve_to(0.3 * W, 0.18 * H, 0.6 * W, 0.42 * H, W, 0.24 * H + k * 16 * s_)
                ctx.set_line_width((90 - k * 25) * s_); ctx.set_source_rgba(0.3, 1, 0.7, 0.05 + 0.03 * k); ctx.stroke()
        # hills
        def hill(y0, amp, ph, c1, c2):
            ctx.move_to(0, H)
            pts = [(x / 40 * W, y0 * H + amp * H * np.sin(x / 40 * np.pi * 1.6 + ph)) for x in range(41)]
            ctx.line_to(*pts[0])
            for x, y in pts[1:]: ctx.line_to(x, y)
            ctx.line_to(W, H); ctx.close_path()
            gg = cairo.LinearGradient(0, (y0 - amp) * H, 0, H); gg.add_color_stop_rgb(0, *[v / 255 for v in c1]); gg.add_color_stop_rgb(1, *[v / 255 for v in c2])
            ctx.set_source(gg); ctx.fill_preserve()
            ctx.set_source_rgba(1, 1, 1, 0.0); ctx.new_path()
            ctx.move_to(*pts[0])
            for x, y in pts[1:]: ctx.line_to(x, y)
            ctx.set_line_width(6 * s_); ctx.set_source_rgba(1, 1, 1, 0.35 if not dark else 0.18); ctx.stroke()
        if dark:
            hill(0.74, 0.04, 0.6, (16, 92, 96), (4, 30, 40)); hill(0.84, 0.05, 2.4, (20, 120, 100), (4, 36, 40))
        else:
            hill(0.72, 0.04, 0.6, (128, 210, 80), (52, 150, 40)); hill(0.83, 0.05, 2.4, (100, 198, 60), (30, 120, 30))
        # bubbles
        rng = np.random.default_rng(7)
        for _ in range(26):
            bx, by, br = rng.uniform(0.05, 0.95) * W, rng.uniform(0.08, 0.7) * H, rng.uniform(14, 70) * s_
            rg = cairo.RadialGradient(bx - br * 0.3, by - br * 0.35, br * 0.05, bx, by, br)
            rg.add_color_stop_rgba(0, 1, 1, 1, 0.55 if not dark else 0.35); rg.add_color_stop_rgba(0.6, 1, 1, 1, 0.06)
            rg.add_color_stop_rgba(0.92, 0.6, 0.95, 1, 0.22 if not dark else 0.3); rg.add_color_stop_rgba(1, 0.6, 0.95, 1, 0)
            ctx.arc(bx, by, br, 0, 2 * np.pi); ctx.set_source(rg); ctx.fill()
        buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, [2, 1, 0]].copy()
        glow = cv2.GaussianBlur(buf, (0, 0), 3)
        out = cv2.addWeighted(buf, 0.8, glow, 0.2, 0)
        return Image.fromarray(out)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

# ------------------------------------------------------------------ splash + global themes
def splash(P):
    dark = P is DARK
    bg1, bg2 = ('#0b1a33', '#123a6b') if dark else ('#2f86d6', '#a8daf7')
    return f'''import QtQuick

Rectangle {{
    id: root
    property int stage
    gradient: Gradient {{
        GradientStop {{ position: 0; color: "{bg1}" }}
        GradientStop {{ position: 1; color: "{bg2}" }}
    }}
    Column {{
        anchors.centerIn: parent
        spacing: 26
        Image {{
            id: orb
            anchors.horizontalCenter: parent.horizontalCenter
            source: "images/orb.svg"
            sourceSize.width: 110
            sourceSize.height: 110
            SequentialAnimation on scale {{
                loops: Animation.Infinite
                NumberAnimation {{ from: 0.94; to: 1.04; duration: 900; easing.type: Easing.InOutSine }}
                NumberAnimation {{ from: 1.04; to: 0.94; duration: 900; easing.type: Easing.InOutSine }}
            }}
        }}
        Text {{
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Welcome"
            color: "white"
            font.pixelSize: 30
            font.weight: Font.Light
            style: Text.Raised
            styleColor: "#40000000"
        }}
        Row {{
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 6
            Repeater {{
                model: 6
                Rectangle {{
                    width: 10; height: 10; radius: 5
                    color: index < root.stage ? "#7fe0ff" : "#40ffffff"
                    border.color: "#80ffffff"
                }}
            }}
        }}
    }}
}}
'''
for P in VARIANTS:
    lid = f"org.kde.frutigeraero.{P['key']}.desktop"
    L = lnf(PKG, lid, P['name'], 'Glossy glass, sky and bubbles.', P['id'], 'FrutigerAero', P['id'], P['icons'], splash(P))
    w(f'{L}/contents/splash/images/orb.svg', ORB)

# ------------------------------------------------------------------ widgets
copy_static(os.path.join(HERE, 'widgets', 'org.kde.frutigeraero.meter'), f'{PKG}/plasma/plasmoids/org.kde.frutigeraero.meter')
copy_static(os.path.join(HERE, 'widgets', 'org.kde.frutigeraero.clock'), f'{PKG}/plasma/plasmoids/org.kde.frutigeraero.clock')
import shutil
for f in ['hud.sh', 'parse.js']:   # the clock shows graphics load too
    shutil.copy(os.path.join(HERE, '..', '..', '..', 'kit', 'static', 'probe', f), f'{PKG}/plasma/plasmoids/org.kde.frutigeraero.clock/contents/code/{f}')
for f in ['hud.sh', 'parse.js']:
    shutil.copy(os.path.join(HERE, '..', '..', '..', 'kit', 'static', 'probe', f), f'{PKG}/plasma/plasmoids/org.kde.frutigeraero.meter/contents/code/{f}')

# ------------------------------------------------------------------ installer env
env = dict(THEME='Frutiger Aero', SLUG='frutigeraero', VARIANTS='light dark', DEFAULT='light',
           ALIASES='sky=light night=dark',
           OWNED=' '.join(['plasma/desktoptheme/FrutigerAero', 'aurorae/themes/AeroSky', 'aurorae/themes/AeroNight',
                           'color-schemes/AeroSky.colors', 'color-schemes/AeroNight.colors', 'konsole/AeroSky.colorscheme',
                           'konsole/AeroNight.colorscheme', 'wallpapers/AeroSky', 'wallpapers/AeroNight',
                           'plasma/look-and-feel/org.kde.frutigeraero.light.desktop', 'plasma/look-and-feel/org.kde.frutigeraero.dark.desktop']),
           WIDGETS='org.kde.frutigeraero.meter@60,60,300,330 org.kde.frutigeraero.clock@380,70,230,230',
           KICKOFF_ICON='assets/frutiger-orb.svg')
for P in VARIANTS:
    k = P['key']
    env.update({f'V_{k}_COLORS': P['id'], f'V_{k}_PLASMA': 'FrutigerAero', f'V_{k}_DECO': P['id'],
                f'V_{k}_LNF': f"org.kde.frutigeraero.{k}.desktop", f'V_{k}_WALL': P['id'], f'V_{k}_SOLID': SOLIDS[P['id']], f'V_{k}_KONSOLE': P['id'],
                f'V_{k}_ICONS': P['icons'], f'V_{k}_LABEL': P['label']})
theme_env(ROOT, env)
print('built', ROOT)
