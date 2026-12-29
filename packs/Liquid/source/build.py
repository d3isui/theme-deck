"""Liquid — atmospheric liquid drum & bass. Light 'Dawn', dark 'Midnight'."""
import sys, os, json, shutil
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
WHITE, BLACK = (255, 255, 255), (0, 0, 0)

DAWN = dict(key='dawn', label='Dawn (light)', id='LiquidDawn', name='Liquid Dawn',
    win=(236, 243, 245), view=(247, 251, 252), surf=(223, 234, 238), header=(232, 240, 243),
    text=(20, 46, 58), muted=(92, 118, 130), accent=(22, 160, 176), selbg=(22, 150, 166), seltext=WHITE,
    link=(16, 128, 150), visited=(110, 90, 170), pos=(36, 156, 116), neu=(220, 140, 60), neg=(214, 78, 100),
    sun=(242, 166, 90), rose=(232, 115, 138), violet=(124, 116, 220),
    comp_bg=(13, 27, 40), comp_text=(214, 236, 244), icons='breeze', shadow=0.20, glass=0.86)
MIDNIGHT = dict(key='midnight', label='Midnight (dark)', id='LiquidMidnight', name='Liquid Midnight',
    win=(13, 27, 40), view=(9, 19, 30), surf=(20, 40, 58), header=(15, 30, 45),
    text=(214, 236, 244), muted=(122, 150, 166), accent=(63, 208, 217), selbg=(40, 168, 182), seltext=(4, 14, 22),
    link=(96, 214, 224), visited=(160, 150, 255), pos=(90, 220, 170), neu=(255, 179, 107), neg=(255, 112, 140),
    sun=(255, 179, 107), rose=(255, 128, 158), violet=(140, 140, 255),
    comp_bg=(236, 243, 245), comp_text=(20, 46, 58), icons='breeze-dark', shadow=0.55, glass=0.84)
VARIANTS = (DAWN, MIDNIGHT)

# ------------------------------------------------------------------ schemes + konsole
KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is DAWN:
        ansi = [((30, 50, 62), (100, 124, 136)), ((206, 74, 100), (230, 116, 138)), ((30, 146, 112), (56, 178, 138)),
                ((190, 120, 36), (226, 156, 76)), ((28, 106, 176), (68, 146, 208)), ((116, 92, 198), (148, 128, 224)),
                ((16, 146, 162), (46, 182, 196)), ((184, 202, 208), (236, 243, 245))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])
    else:
        ansi = [((22, 40, 56), (84, 110, 128)), ((255, 112, 140), (255, 150, 172)), ((90, 220, 170), (140, 236, 198)),
                ((255, 179, 107), (255, 206, 150)), ((90, 160, 255), (140, 190, 255)), ((150, 140, 255), (186, 178, 255)),
                ((63, 208, 217), (130, 230, 236)), ((176, 200, 212), (232, 244, 248))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style "Liquid" (follows scheme; soft, rounded, blurred)
DT = f'{PKG}/plasma/desktoptheme/Liquid'
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos'])}
STYLE = stylemap(MIDNIGHT)
BG = lambda a: cls('Background', a); LINE = cls('Text', 0.10)
def sheen(n, x, y, w_, h_):
    if n != 'center': return []
    d_, p_ = grad(x, y, x, y + h_, [(0, WHITE, 0.06), (0.4, WHITE, 0.0), (1, WHITE, 0.0)])
    return [d_, rect(x, y, w_, h_, p_)]
svgs = {}

s = Sheet(STYLE)
frame(s, '', 14, 14, 14, 14, fill=BG(0.90), line=LINE, radius=(14, 14, 14, 14), extra=sheen); s.margins('', 14, 14, 14, 14)
shadow_frame(s, 'shadow', 26, 14, 0.30, dy=6)
svgs['dialogs/background.svg'] = s

s = Sheet(STYLE)
frame(s, 'header', 14, 14, 14, 2, fill=BG(0.55), line=LINE, radius=(14, 14, 0, 0), line_sides='ltr',
      extra=lambda n, x, y, w_, h_: [rect(x + (1 if n == 'bottomleft' else 0), y + h_ - 1, w_ - (1 if n != 'bottom' else 0), 1, cls('Text', 0.08))] if n.startswith('bottom') else [])
s.margins('header', 14, 14, 14, 14)
frame(s, 'footer', 14, 2, 14, 14, fill=BG(0.55), line=LINE, radius=(0, 0, 14, 14), line_sides='lbr',
      extra=lambda n, x, y, w_, h_: [rect(x + (1 if n == 'topleft' else 0), y, w_ - (1 if n != 'top' else 0), 1, cls('Text', 0.08))] if n.startswith('top') else [])
s.margins('footer', 14, 14, 14, 14)
svgs['widgets/plasmoidheading.svg'] = s

s = Sheet(STYLE)
for pre in ['', 'north', 'south', 'east', 'west']:
    frame(s, pre, 20, 20, 20, 20, fill=BG(0.80), line=LINE, radius=(20, 20, 20, 20), extra=sheen); s.margins(pre, 6, 6, 6, 6)
shadow_frame(s, 'shadow', 22, 20, 0.28, dy=5)
svgs['widgets/panel-background.svg'] = s

# task indicators: a rounded pill on the screen-edge side, with a soft glow above
s = Sheet(STYLE)
def semi(cx, cy, r, side, p_):
    k = K * r
    if side == 'l':   # left half-disc ending at cx
        d = f'M{cx},{cy - r} C{cx - k},{cy - r} {cx - r},{cy - k} {cx - r},{cy} C{cx - r},{cy + k} {cx - k},{cy + r} {cx},{cy + r} Z'
    elif side == 'r':
        d = f'M{cx},{cy - r} C{cx + k},{cy - r} {cx + r},{cy - k} {cx + r},{cy} C{cx + r},{cy + k} {cx + k},{cy + r} {cx},{cy + r} Z'
    elif side == 't':
        d = f'M{cx - r},{cy} C{cx - r},{cy - k} {cx - k},{cy - r} {cx},{cy - r} C{cx + k},{cy - r} {cx + r},{cy - k} {cx + r},{cy} Z'
    else:
        d = f'M{cx - r},{cy} C{cx - r},{cy + k} {cx - k},{cy + r} {cx},{cy + r} C{cx + k},{cy + r} {cx + r},{cy + k} {cx + r},{cy} Z'
    return path(d, p_)
def pill(paint, th, glow, side):
    r = th / 2
    def ex(n, x, y, w_, h_):
        out = []
        if side in 'tb':
            yy = y + h_ - 4 - th if side == 'b' else y + 4
            cy = yy + r
            if n == ('bottom' if side == 'b' else 'top'):
                out.append(rect(x, yy, w_, th, paint))
                if glow:
                    for a, off, hh in [(0.16, 3, 3), (0.08, 6, 3), (0.04, 10, 4)]:
                        gy = yy - off if side == 'b' else yy + th + off - hh
                        out.append(rect(x, gy, w_, hh, cls(paint.val, a)))
            if n == ('bottomleft' if side == 'b' else 'topleft'): out.append(semi(x + w_, cy, r, 'l', paint))
            if n == ('bottomright' if side == 'b' else 'topright'): out.append(semi(x, cy, r, 'r', paint))
        else:
            xx = x + w_ - 4 - th if side == 'r' else x + 4
            cx = xx + r
            if n == ('right' if side == 'r' else 'left'): out.append(rect(xx, y, th, h_, paint))
            if n == ('topright' if side == 'r' else 'topleft'): out.append(semi(cx, y + h_, r, 't', paint))
            if n == ('bottomright' if side == 'r' else 'bottomleft'): out.append(semi(cx, y, r, 'b', paint))
        return out
    return ex
TASKS = {  # paint, thickness, glow, inset, hover fill
    'normal': (cls('Text', 0.38), 3, False, 18, None), 'focus': (cls('Highlight'), 4, True, 12, None),
    'hover': (cls('Text', 0.45), 3, False, 18, cls('Text', 0.07)), 'attention': (cls('NeutralText'), 4, True, 12, None),
    'minimized': (cls('Text', 0.22), 3, False, 22, None)}
for name, (paint, th, glow, ins, fill) in TASKS.items():
    for loc in ['', 'south', 'north', 'east', 'west']:
        side = {'': 'b', 'south': 'b', 'north': 't', 'east': 'r', 'west': 'l'}[loc]
        L, T, R, B = (ins, 12, ins, 12) if side in 'tb' else (12, ins, 12, ins)
        pre = f'{loc}-{name}' if loc else name
        frame(s, pre, L, T, R, B, fill=fill, radius=(10, 10, 10, 10) if fill else (0, 0, 0, 0), extra=pill(paint, th, glow, side))
        s.margins(pre, 4, 4, 4, 4)
svgs['widgets/tasks.svg'] = s

s = Sheet(STYLE)
frame(s, '', 10, 10, 10, 10, fill=BG(0.94), line=LINE, radius=(10, 10, 10, 10)); s.margins('', 12, 8, 12, 8)
shadow_frame(s, 'shadow', 14, 10, 0.26, dy=3)
svgs['widgets/tooltip.svg'] = s

s = Sheet(STYLE)
frame(s, '', 18, 18, 18, 18, fill=BG(0.78), line=LINE, radius=(18, 18, 18, 18), extra=sheen); s.margins('', 18, 18, 18, 18)
shadow_frame(s, 'shadow', 24, 18, 0.24, dy=6)
svgs['widgets/background.svg'] = s

s = Sheet(STYLE)
frame(s, 'normal', 10, 10, 10, 10, fill=None); s.margins('normal', 10, 6, 10, 6)
for pre, fp in [('hover', cls('Text', 0.06)), ('focus', cls('Text', 0.06)), ('selected', cls('Highlight', 0.20)), ('selected+hover', cls('Highlight', 0.28))]:
    frame(s, pre, 10, 10, 10, 10, fill=fp, radius=(10, 10, 10, 10)); s.margins(pre, 10, 6, 10, 6)
svgs['widgets/viewitem.svg'] = s

for rel, sheet in svgs.items():
    w(f'{DT}/{rel}', sheet.svg())
desktoptheme_meta(DT, 'Liquid', 'Liquid', 'Soft rounded glass with glowing pills. Follows your colour scheme.', blur=True)
STYLE_SVGS = {k: f'{DT}/{k}' for k in svgs}

# ------------------------------------------------------------------ aurorae
PL, PR, PT, PB, SPREAD, DY = 22, 22, 16, 30, 22, 7
BORD, TT, RAD = 2, 38, 12
TL_W = PL + 200
def deco_set(P, s):
    tint = mix(P['win'], P['accent'], 0.05)
    for active in (True, False):
        L, T, R, B, C = TL_W, PT + TT, PR + RAD, PB + BORD + 2, 8
        H, W = T + C + B, L + C + R
        sdf = rounded_rect_sdf(H, W, PL, PT + DY, W - PR, H - PB + DY, RAD, 4)
        body = rounded_rect_sdf(H, W, PL, PT, W - PR, H - PB, RAD, 4)
        a = shadow_alpha(sdf, SPREAD, P['shadow'] * (1 if active else 0.6), body)
        img = np.zeros((H, W, 4), np.uint8); img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
        fill = hexp(P['win']); edge = hexp(P['accent'], 0.40) if active else hexp(P['text'], 0.10)
        def body(n, x, y, w_, h_):
            out = []
            bx0 = x + (PL if n in ('topleft', 'left', 'bottomleft') else 0)
            bw = w_ - (PL if n in ('topleft', 'left', 'bottomleft') else 0) - (PR if n in ('topright', 'right', 'bottomright') else 0)
            by0 = y + (PT if n in ('topleft', 'top', 'topright') else 0)
            bh = h_ - (PT if n in ('topleft', 'top', 'topright') else 0) - (PB if n in ('bottomleft', 'bottom', 'bottomright') else 0)
            if n in ('topleft', 'top', 'topright'):
                rl = RAD if n == 'topleft' else 0; rr = RAD if n == 'topright' else 0
                d_, p_ = grad(0, by0, 0, by0 + TT, [(0, tint, 1), (1, P['win'], 1)])
                body_path = rrect_path(bx0, by0, bw, bh, rl, rr, 0, 0)
                out += [d_, path(body_path, p_)]
                inner = rrect_path(bx0 + (1 if n == 'topleft' else 0), by0 + 1, bw - (1 if n == 'topleft' else 0) - (1 if n == 'topright' else 0), bh - 1,
                                   max(rl - 1, 0), max(rr - 1, 0), 0, 0)
                out.append(path(body_path + ' ' + inner, edge, evenodd=True))
                if n == 'topleft' and active:   # the ripple: a liquid wave fading out along the title bar
                    pts = []
                    for i in range(0, 181, 3):
                        t = i / 180
                        yy = by0 + TT - 7 + 2.4 * np.sin(t * np.pi * 3.2) * (1 - t)
                        pts.append(f'{bx0 + 14 + i:.2f},{yy:.2f}')
                    d2, p2 = grad(bx0 + 14, 0, bx0 + 194, 0, [(0, P['accent'], 0.9), (0.6, P['violet'], 0.5), (1, P['violet'], 0.0)])
                    out.append(d2)
                    out.append(f'<path d="M{" L".join(pts)}" style="fill:none;stroke:url(#{p2.val});stroke-width:2;stroke-linecap:round"/>')
            elif n in ('left', 'right', 'center'):
                out.append(rect(bx0, by0, bw, bh, fill))
                if n == 'left': out.append(rect(bx0, by0, 1, bh, edge))
                if n == 'right': out.append(rect(bx0 + bw - 1, by0, 1, bh, edge))
            else:
                out.append(rect(bx0, by0, bw, bh, fill))
                out.append(rect(bx0, by0 + bh - 1, bw, 1, edge))
                if n == 'bottomleft': out.append(rect(bx0, by0, 1, bh, edge))
                if n == 'bottomright': out.append(rect(bx0 + bw - 1, by0, 1, bh, edge))
            return out
        frame(s, 'decoration' + ('' if active else '-inactive'), L, T, R, B, C, fill=None, shadow_img=img, extra=body)
        if active:
            def mk(n, x, y, w_, h_):
                bx0 = x + (PL if n in ('topleft', 'left', 'bottomleft') else 0)
                bw = w_ - (PL if n in ('topleft', 'left', 'bottomleft') else 0) - (PR if n in ('topright', 'right', 'bottomright') else 0)
                by0 = y + (PT if n in ('topleft', 'top', 'topright') else 0)
                bh = h_ - (PT if n in ('topleft', 'top', 'topright') else 0) - (PB if n in ('bottomleft', 'bottom', 'bottomright') else 0)
                return [rect(bx0, by0, bw, bh, hexp(BLACK))]
            frame(s, 'mask', L, T, R, B, C, fill=None, extra=mk)
    for active in (True, False):
        frame(s, 'decoration-maximized' + ('' if active else '-inactive'), 2, TT, 2, 2, fill=hexp(P['win']))

def bubbles(P):
    def draw(kind, st, bw, bh):
        cx, cy = bw / 2, bh / 2
        col = {'close': P['rose'], 'maximize': P['accent'], 'restore': P['accent'], 'minimize': P['sun']}.get(kind, P['violet'])
        hov = st.startswith('hover'); prs = st.startswith('pressed')
        if st in ('inactive', 'deactivated'):
            op = 0.28 if st == 'inactive' else 0.14
            return f'<circle cx="{cx}" cy="{cy}" r="6" style="fill:none;stroke:{hx(P["text"])};stroke-opacity:{op};stroke-width:1.4"/>'
        r = 8 if (hov or prs) else 7
        c1, c2 = mix(col, WHITE, 0.45), mix(col, BLACK, 0.18 if not prs else 0.35)
        d_, p_ = rgrad(cx - r * 0.35, cy - r * 0.45, r * 1.5, [(0, c1, 1), (0.7, col, 1), (1, c2, 1)])
        out = [d_, f'<circle cx="{cx}" cy="{cy}" r="{r}" style="{p_.attrs()[7:-1]}"/>',
               f'<ellipse cx="{cx - r * 0.25}" cy="{cy - r * 0.45}" rx="{r * 0.45}" ry="{r * 0.25}" style="fill:#ffffff;fill-opacity:0.55"/>']
        if hov or prs:
            G = {'close': f'M{cx-2.8},{cy-2.8} L{cx+2.8},{cy+2.8} M{cx+2.8},{cy-2.8} L{cx-2.8},{cy+2.8}',
                 'minimize': f'M{cx-3.2},{cy+0.5} L{cx+3.2},{cy+0.5}',
                 'maximize': f'M{cx-3},{cy+1.5} L{cx},{cy-2} L{cx+3},{cy+1.5}',
                 'restore': f'M{cx-3},{cy-1.5} L{cx},{cy+2} L{cx+3},{cy-1.5}',
                 'keepabove': f'M{cx-3},{cy+1.5} L{cx},{cy-2} L{cx+3},{cy+1.5}', 'keepbelow': f'M{cx-3},{cy-1.5} L{cx},{cy+2} L{cx+3},{cy-1.5}',
                 'alldesktops': f'M{cx-0.6},{cy} L{cx+0.6},{cy}', 'shade': f'M{cx-3},{cy-1} L{cx+3},{cy-1}',
                 'help': f'M{cx-1.8},{cy-1.4} C{cx-1.8},{cy-3.6} {cx+2},{cy-3.6} {cx+2},{cy-1.4} C{cx+2},{cy} {cx},{cy} {cx},{cy+1.6}'}
            out.append(f'<path d="{G[kind]}" style="fill:none;stroke:#ffffff;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round"/>')
        return '\n'.join(out)
    return draw

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    s = Sheet(); deco_set(P, s); w(f'{AU}/decoration.svg', s.svg())
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, bubbles(P), size=(22, 22))
    aurorae_rc(AU, P['id'], {
        'ActiveTextColor': c(P['text']) + ',255', 'InactiveTextColor': c(P['muted']) + ',255', 'UseTextShadow': 'false',
        'TitleAlignment': 'Center', 'TitleVerticalAlignment': 'Center', 'Animation': 220, 'HaloActive': 'false',
        'HaloInactive': 'false', 'Shadow': 'true', 'DecorationPosition': 0, 'DecorationPositon': 0}, {
        'BorderLeft': BORD, 'BorderRight': BORD, 'BorderBottom': BORD,
        'TitleEdgeTop': 8, 'TitleEdgeBottom': 8, 'TitleEdgeLeft': 14, 'TitleEdgeRight': 12,
        'TitleEdgeTopMaximized': 8, 'TitleEdgeBottomMaximized': 8, 'TitleEdgeLeftMaximized': 14, 'TitleEdgeRightMaximized': 12,
        'TitleBorderLeft': 10, 'TitleBorderRight': 10, 'TitleHeight': 22,
        'ButtonWidth': 22, 'ButtonHeight': 22, 'ButtonSpacing': 4, 'ButtonMarginTop': 0, 'ButtonMarginTopMaximized': 0,
        'ExplicitButtonSpacer': 10, 'PaddingTop': PT, 'PaddingLeft': PL, 'PaddingRight': PR, 'PaddingBottom': PB})
    aurorae_meta(AU, P['id'], P['name'], 'Rounded liquid frame, ripple accent, droplet buttons')

# ------------------------------------------------------------------ wallpapers: water light + droplets on glass
import cv2
def wall(P):
    night = P is MIDNIGHT
    def make(W, H):
        s_ = H / 1440
        rng = np.random.default_rng(11)
        y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        if night:
            top, mid, bot = np.array((4, 14, 26), np.float32), np.array((10, 40, 60), np.float32), np.array((14, 62, 78), np.float32)
        else:
            top, mid, bot = np.array((214, 236, 242), np.float32), np.array((236, 240, 238), np.float32), np.array((246, 226, 208), np.float32)
        img = np.where(y < 0.6, top + (mid - top) * (y / 0.6), mid + (bot - mid) * ((y - 0.6) / 0.4)) * np.ones((1, W, 1), np.float32)
        # soft light (moon / low sun)
        sx, sy = 0.68 * W, (0.30 if night else 0.62) * H
        yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
        glow = np.exp(-((xx - sx) ** 2 + (yy - sy) ** 2) / (2 * (260 * s_) ** 2))
        glow = cv2.resize(glow, (W, H))[..., None]
        img += glow * (np.array((90, 200, 220), np.float32) * 0.55 if night else np.array((255, 190, 130), np.float32) * 0.45)
        # caustic bands
        xg = np.arange(W, dtype=np.float32)[None, :]
        band = (np.sin(xg / W * 9 + y[..., 0] * 14) * np.sin(xg / W * 23 - y[..., 0] * 9) * 0.5 + 0.5) ** 6
        band = cv2.GaussianBlur(band, (0, 0), 6 * s_)[..., None] * np.clip(1.2 - y * 1.6, 0, 1)
        img += band * (np.array((60, 200, 210), np.float32) * 0.35 if night else np.array((255, 255, 255), np.float32) * 0.35)
        # droplets on glass: blurred field with a few sharp drops
        drops = np.zeros((H, W), np.float32); hl = np.zeros((H, W), np.float32)
        for _ in range(int(160 * (W / 3440))):
            cx, cy, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 18) * s_
            cv2.circle(drops, (int(cx), int(cy)), int(r), 1.0, -1, cv2.LINE_AA)
            cv2.circle(hl, (int(cx - r * 0.3), int(cy - r * 0.35)), max(1, int(r * 0.28)), 1.0, -1, cv2.LINE_AA)
        bokeh = cv2.GaussianBlur(drops, (0, 0), 1.2)
        img = img * (1 - bokeh[..., None] * 0.18) + bokeh[..., None] * (np.array((120, 220, 230), np.float32) * 0.18 if night else np.array((255, 255, 255), np.float32) * 0.18)
        img += cv2.GaussianBlur(hl, (0, 0), 0.8)[..., None] * (160 if not night else 120)
        img += rng.normal(0, 1.3, (H, W, 1)).astype(np.float32)
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

# ------------------------------------------------------------------ splash + global themes
def splash(P):
    bg, ink, acc = hx(P['view']), hx(P['text']), hx(P['accent'])
    return f'''import QtQuick

Rectangle {{
    id: root
    color: "{bg}"
    property int stage
    Item {{
        anchors.centerIn: parent
        width: 260; height: 260
        Repeater {{
            model: 4
            Rectangle {{
                id: ring
                anchors.centerIn: parent
                width: 20; height: width; radius: width / 2
                color: "transparent"; border.color: "{acc}"; border.width: 1.5
                opacity: 0
                SequentialAnimation {{
                    running: true; loops: Animation.Infinite
                    PauseAnimation {{ duration: index * 700 }}
                    ParallelAnimation {{
                        NumberAnimation {{ target: ring; property: "width"; from: 20; to: 260; duration: 2800; easing.type: Easing.OutSine }}
                        NumberAnimation {{ target: ring; property: "opacity"; from: 0.9; to: 0; duration: 2800; easing.type: Easing.InQuad }}
                    }}
                }}
            }}
        }}
        Rectangle {{ anchors.centerIn: parent; width: 14; height: 14; radius: 7; color: "{acc}" }}
    }}
    Text {{
        anchors.horizontalCenter: parent.horizontalCenter
        y: parent.height / 2 + 160
        text: "liquid"
        color: "{ink}"; opacity: 0.8
        font.pixelSize: 26; font.weight: Font.Light; font.letterSpacing: 8
    }}
    Rectangle {{
        anchors.horizontalCenter: parent.horizontalCenter
        y: parent.height / 2 + 206
        width: 160 * Math.min(root.stage, 6) / 6; height: 3; radius: 1.5; color: "{acc}"
        Behavior on width {{ NumberAnimation {{ duration: 500; easing.type: Easing.OutCubic }} }}
    }}
}}
'''
for P in VARIANTS:
    lnf(PKG, f"org.kde.liquid.{P['key']}.desktop", P['name'], 'Atmospheric liquid drum & bass.', P['id'], 'Liquid', P['id'], P['icons'], splash(P))

copy_static(os.path.join(HERE, 'widgets', 'org.kde.liquid.nowplaying'), f'{PKG}/plasma/plasmoids/org.kde.liquid.nowplaying')
# the system probe for its graphics line (its own parse.js reads the player, so the probe's goes in as hud.js)
shutil.copy(os.path.join(HERE, '..', '..', '..', 'kit', 'static', 'probe', 'hud.sh'), f'{PKG}/plasma/plasmoids/org.kde.liquid.nowplaying/contents/code/hud.sh')
shutil.copy(os.path.join(HERE, '..', '..', '..', 'kit', 'static', 'probe', 'parse.js'), f'{PKG}/plasma/plasmoids/org.kde.liquid.nowplaying/contents/code/hud.js')

env = dict(THEME='Liquid', SLUG='liquid', VARIANTS='dawn midnight', DEFAULT='midnight', ALIASES='light=dawn dark=midnight',
           OWNED=' '.join(['plasma/desktoptheme/Liquid', 'aurorae/themes/LiquidDawn', 'aurorae/themes/LiquidMidnight',
                           'color-schemes/LiquidDawn.colors', 'color-schemes/LiquidMidnight.colors', 'konsole/LiquidDawn.colorscheme',
                           'konsole/LiquidMidnight.colorscheme', 'wallpapers/LiquidDawn', 'wallpapers/LiquidMidnight',
                           'plasma/look-and-feel/org.kde.liquid.dawn.desktop', 'plasma/look-and-feel/org.kde.liquid.midnight.desktop']),
           WIDGETS='org.kde.liquid.nowplaying@60,60,420,300')
for P in VARIANTS:
    k = P['key']
    env.update({f'V_{k}_COLORS': P['id'], f'V_{k}_PLASMA': 'Liquid', f'V_{k}_DECO': P['id'], f'V_{k}_LNF': f'org.kde.liquid.{k}.desktop',
                f'V_{k}_WALL': P['id'], f'V_{k}_SOLID': SOLIDS[P['id']], f'V_{k}_KONSOLE': P['id'], f'V_{k}_ICONS': P['icons'], f'V_{k}_LABEL': P['label']})
theme_env(ROOT, env)
print('built', ROOT)
