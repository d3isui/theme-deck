"""Orrery — the White Cube (day) and the Dark Room (night). Palette and type from the Orrery score."""
import sys, os, json, shutil
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'

DAY = dict(key='day', label='Day · the White Cube', id='OrreryDay', name='Orrery Day',
    win=(242, 239, 232), view=(248, 246, 241), surf=(236, 232, 223), header=(242, 239, 232),
    text=(20, 19, 18), muted=(111, 106, 98), line=(217, 212, 202),
    accent=(42, 75, 215), selbg=(42, 75, 215), seltext=(248, 246, 241),
    link=(42, 75, 215), visited=(94, 72, 163), pos=(46, 156, 138), neu=(196, 140, 24), neg=(210, 58, 38),
    vermilion=(210, 58, 38), cobalt=(42, 75, 215), ochre=(232, 179, 58), verdigris=(46, 156, 138), violet=(94, 72, 163),
    comp_bg=(15, 14, 13), comp_text=(237, 233, 225), tip_bg=(248, 246, 241), icons='breeze', shadow=0.13)
NIGHT = dict(key='night', label='Night · the Dark Room', id='OrreryNight', name='Orrery Night',
    win=(15, 14, 13), view=(23, 22, 21), surf=(31, 29, 27), header=(15, 14, 13),
    text=(237, 233, 225), muted=(154, 149, 140), line=(46, 43, 40),
    accent=(88, 116, 240), selbg=(88, 116, 240), seltext=(15, 14, 13),
    link=(118, 142, 246), visited=(143, 122, 214), pos=(63, 184, 163), neu=(242, 193, 78), neg=(240, 85, 62),
    vermilion=(240, 85, 62), cobalt=(88, 116, 240), ochre=(242, 193, 78), verdigris=(63, 184, 163), violet=(143, 122, 214),
    comp_bg=(242, 239, 232), comp_text=(20, 19, 18), tip_bg=(23, 22, 21), icons='breeze-dark', shadow=0.55)
VARIANTS = (DAY, NIGHT)

# ------------------------------------------------------------------ schemes + konsole
KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is DAY:
        ansi = [((20, 19, 18), (111, 106, 98)), ((210, 58, 38), (232, 92, 70)), ((32, 132, 116), (46, 156, 138)),
                ((168, 120, 16), (206, 152, 34)), ((42, 75, 215), (88, 116, 240)), ((94, 72, 163), (130, 108, 200)),
                ((28, 112, 140), (56, 150, 178)), ((190, 184, 172), (248, 246, 241))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], (248, 246, 241), P['text'], ansi,
                               bg_intense=(236, 232, 223), fg_faint=P['muted'])
    else:
        ansi = [((31, 29, 27), (110, 105, 98)), ((240, 85, 62), (248, 128, 108)), ((63, 184, 163), (110, 212, 194)),
                ((242, 193, 78), (248, 214, 130)), ((88, 116, 240), (138, 158, 248)), ((143, 122, 214), (180, 164, 232)),
                ((86, 170, 200), (136, 202, 224)), ((200, 196, 188), (237, 233, 225))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['win'], P['text'], ansi,
                               bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style "Orrery" (follows scheme; square, hairlines)
DT = f'{PKG}/plasma/desktoptheme/Orrery'
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'ViewText': hx(P['text']), 'NegativeText': hx(P['neg']), 'NeutralText': hx(P['neu']), 'PositiveText': hx(P['pos'])}
STYLE = stylemap(DAY)
CARD = cls('ViewBackground'); HAIR = cls('Text', 0.16); INK = cls('Text', 0.92)
svgs = {}

s = Sheet(STYLE)
frame(s, '', 6, 6, 6, 6, fill=CARD, line=cls('Text', 0.22)); s.margins('', 12, 12, 12, 12)
shadow_frame(s, 'shadow', 20, 0, 0.16, dy=4)
svgs['dialogs/background.svg'] = s

s = Sheet(STYLE)
frame(s, 'header', 6, 6, 6, 2, fill=CARD, line=cls('Text', 0.22), line_sides='ltr',
      extra=lambda n, x, y, w_, h_: [rect(x + (1 if n == 'bottomleft' else 0), y + h_ - 1, w_ - (1 if n in ('bottomleft', 'bottomright') else 0), 1, INK)] if n.startswith('bottom') else [])
s.margins('header', 12, 12, 12, 12)
frame(s, 'footer', 6, 2, 6, 6, fill=CARD, line=cls('Text', 0.22), line_sides='lbr',
      extra=lambda n, x, y, w_, h_: [rect(x + (1 if n == 'topleft' else 0), y, w_ - (1 if n in ('topleft', 'topright') else 0), 1, HAIR)] if n.startswith('top') else [])
s.margins('footer', 12, 12, 12, 12)
svgs['widgets/plasmoidheading.svg'] = s

s = Sheet(STYLE)
for pre in ['', 'north', 'south', 'east', 'west']:
    frame(s, pre, 3, 3, 3, 3, fill=CARD, line=cls('Text', 0.20)); s.margins(pre, 3, 3, 3, 3)
shadow_frame(s, 'shadow', 14, 0, 0.10, dy=0)
svgs['widgets/panel-background.svg'] = s

# task "level lines": thick ink + coloured hairline beneath (the Orrery mixer line), on the screen-edge side
s = Sheet(STYLE)
def level(thick, hair, side, dashed=False):
    def ex(n, x, y, w_, h_):
        out = []
        edge = {'b': 'bottom', 't': 'top', 'l': 'left', 'r': 'right'}[side]
        if n != edge: return out
        if side in 'tb':
            if dashed: return [rect(x, y + (h_ - 5 if side == 'b' else 4), 4, 1, thick)]
            yt = y + h_ - 6 if side == 'b' else y + 4
            yh = y + h_ - 2 if side == 'b' else y + 1
            out.append(rect(x, yt, w_, 2, thick))
            if hair is not None: out.append(rect(x, yh, w_, 1, hair))
        else:
            if dashed: return [rect(x + (w_ - 5 if side == 'r' else 4), y, 1, 4, thick)]
            xt = x + w_ - 6 if side == 'r' else x + 4
            xh = x + w_ - 2 if side == 'r' else x + 1
            out.append(rect(xt, y, 2, h_, thick))
            if hair is not None: out.append(rect(xh, y, 1, h_, hair))
        return out
    return ex
TASKS = {'normal': (cls('Text', 0.35), None, False, None), 'focus': (INK, cls('Highlight'), False, None),
         'hover': (cls('Text', 0.55), None, False, cls('Text', 0.05)), 'attention': (cls('NegativeText'), cls('NegativeText', 0.6), False, None),
         'minimized': (cls('Text', 0.45), None, True, None)}
for name, (thick, hair, dashed, fill) in TASKS.items():
    for loc in ['', 'south', 'north', 'east', 'west']:
        side = {'': 'b', 'south': 'b', 'north': 't', 'east': 'r', 'west': 'l'}[loc]
        pre = f'{loc}-{name}' if loc else name
        if side in 'tb': L, T, R, B = 10, 8, 10, 8
        else: L, T, R, B = 8, 10, 8, 10
        frame(s, pre, L, T, R, B, fill=fill, extra=level(thick, hair, side, dashed))
        s.margins(pre, 4, 4, 4, 4)
svgs['widgets/tasks.svg'] = s

s = Sheet(STYLE)
frame(s, '', 5, 5, 5, 5, fill=CARD, line=INK); s.margins('', 10, 7, 10, 7)
shadow_frame(s, 'shadow', 10, 0, 0.12, dy=2)
svgs['widgets/tooltip.svg'] = s

s = Sheet(STYLE)
frame(s, '', 6, 6, 6, 6, fill=CARD, line=cls('Text', 0.18)); s.margins('', 16, 16, 16, 16)
shadow_frame(s, 'shadow', 14, 0, 0.08, dy=2)
svgs['widgets/background.svg'] = s

s = Sheet(STYLE)
frame(s, 'normal', 4, 4, 4, 4, fill=None); s.margins('normal', 8, 5, 8, 5)
frame(s, 'hover', 4, 4, 4, 4, fill=cls('Text', 0.05)); s.margins('hover', 8, 5, 8, 5)
frame(s, 'focus', 4, 4, 4, 4, fill=None, line=cls('Text', 0.5)); s.margins('focus', 8, 5, 8, 5)
rule = lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, cls('Highlight'))] if n.startswith('bottom') else []
frame(s, 'selected', 4, 4, 4, 4, fill=cls('Text', 0.06), extra=rule); s.margins('selected', 8, 5, 8, 5)
frame(s, 'selected+hover', 4, 4, 4, 4, fill=cls('Text', 0.09), extra=rule); s.margins('selected+hover', 8, 5, 8, 5)
svgs['widgets/viewitem.svg'] = s

for rel, sheet in svgs.items():
    w(f'{DT}/{rel}', sheet.svg())
desktoptheme_meta(DT, 'Orrery', 'Orrery', 'Square cards, hairlines and the Orrery level line. Follows your colour scheme.')
STYLE_SVGS = {k: f'{DT}/{k}' for k in svgs}

# ------------------------------------------------------------------ aurorae
PL, PR, PT, PB, SPREAD, DY = 14, 14, 10, 20, 16, 4
BORD, TT = 3, 40
def deco_set(P, s):
    for active in (True, False):
        L, T, R, B, C = PL + BORD, PT + TT, PR + BORD, PB + BORD, 8
        H, W = T + C + B, L + C + R
        sdf = rounded_rect_sdf(H, W, PL, PT + DY, W - PR, H - PB + DY, 0, 0)
        body = rounded_rect_sdf(H, W, PL, PT, W - PR, H - PB, 0, 0)
        a = shadow_alpha(sdf, SPREAD, P['shadow'] * (1 if active else 0.55), body)
        img = np.zeros((H, W, 4), np.uint8); img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
        fill = hexp(P['win']); edge = hexp(P['text'], 0.20 if active else 0.12)
        rule = hexp(P['text'], 0.9) if active else hexp(P['line'])
        def body(n, x, y, w_, h_):
            bx0 = x + (PL if n in ('topleft', 'left', 'bottomleft') else 0)
            bw = w_ - (PL if n in ('topleft', 'left', 'bottomleft') else 0) - (PR if n in ('topright', 'right', 'bottomright') else 0)
            by0 = y + (PT if n in ('topleft', 'top', 'topright') else 0)
            bh = h_ - (PT if n in ('topleft', 'top', 'topright') else 0) - (PB if n in ('bottomleft', 'bottom', 'bottomright') else 0)
            out = [rect(bx0, by0, bw, bh, fill)]
            if n in ('topleft', 'left', 'bottomleft'): out.append(rect(bx0, by0, 1, bh, edge))
            if n in ('topright', 'right', 'bottomright'): out.append(rect(bx0 + bw - 1, by0, 1, bh, edge))
            if n in ('topleft', 'top', 'topright'):
                out.append(rect(bx0, by0, bw, 1, edge))
                out.append(rect(bx0 + (BORD if n == 'topleft' else 0), by0 + TT - 1, bw - (BORD if n in ('topleft', 'topright') else 0), 1, rule))
            if n in ('bottomleft', 'bottom', 'bottomright'): out.append(rect(bx0, by0 + bh - 1, bw, 1, edge))
            return out
        frame(s, 'decoration' + ('' if active else '-inactive'), L, T, R, B, C, fill=None, shadow_img=img, extra=body)
    for active in (True, False):
        frame(s, 'decoration-maximized' + ('' if active else '-inactive'), 2, TT, 2, 2, fill=hexp(P['win']),
              extra=lambda n, x, y, w_, h_, a_=active: [rect(x, y + h_ - 1, w_, 1, hexp(P['text'], 0.9) if a_ else hexp(P['line']))] if n.startswith('top') else [])

def buttons(P):
    ink, mut, ver, cob, och = hx(P['text']), hx(P['muted']), hx(P['vermilion']), hx(P['cobalt']), hx(P['ochre'])
    bone = hx(P['view'])
    def draw(kind, st, bw, bh):
        cx, cy = bw / 2, bh / 2
        act = st in ('active',); hov = st.startswith('hover'); prs = st.startswith('pressed')
        dim = st in ('inactive', 'deactivated')
        col = mut if dim else ink
        op = 0.45 if st == 'deactivated' else 1
        S = lambda d, w_=1.3, c_=col: f'<path d="{d}" style="fill:none;stroke:{c_};stroke-opacity:{op};stroke-width:{w_};stroke-linecap:butt;stroke-linejoin:miter"/>'
        F = lambda d, c_: f'<path d="{d}" style="fill:{c_};fill-opacity:{op};stroke:none"/>'
        circ = lambda r, c_, fillit: (f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{c_ if fillit else "none"};'
                                     f'stroke:{c_};stroke-width:1.3;fill-opacity:{op};stroke-opacity:{op}"/>')
        if kind == 'close':
            if dim: return circ(5.5, mut, False)                       # hollow dot = muted
            r = 6.5 if (hov or prs) else 6
            out = circ(r, ver if not prs else hx(mix(P['vermilion'], (0, 0, 0), 0.25)), True)
            if hov or prs:
                out += f'<path d="M{cx-2.6},{cy-2.6} L{cx+2.6},{cy+2.6} M{cx+2.6},{cy-2.6} L{cx-2.6},{cy+2.6}" style="fill:none;stroke:{bone};stroke-width:1.4"/>'
            return out
        if kind == 'minimize':
            out = S(f'M{cx-6},{cy+0.5} L{cx+6},{cy+0.5}', 1.6)
            if hov or prs: out += F(f'M{cx-6},{cy+3} L{cx+2},{cy+3} L{cx+2},{cy+4} L{cx-6},{cy+4} Z', cob)  # coloured hairline under the rule
            return out
        if kind in ('maximize', 'restore'):
            if hov or prs:
                o = F(f'M{cx-6},{cy-6} L{cx+6},{cy-6} L{cx+6},{cy+6} L{cx-6},{cy+6} Z', cob if not prs else hx(P['violet']))
                return o + F(f'M{cx-2.5},{cy-2.5} L{cx+2.5},{cy-2.5} L{cx+2.5},{cy+2.5} L{cx-2.5},{cy+2.5} Z', och)   # after Albers
            if kind == 'maximize':
                return S(f'M{cx-5.5},{cy-5.5} L{cx+5.5},{cy-5.5} L{cx+5.5},{cy+5.5} L{cx-5.5},{cy+5.5} Z')
            return S(f'M{cx-5.5},{cy-5.5} L{cx+5.5},{cy-5.5} L{cx+5.5},{cy+5.5} L{cx-5.5},{cy+5.5} Z') + \
                   F(f'M{cx-2},{cy-2} L{cx+2},{cy-2} L{cx+2},{cy+2} L{cx-2},{cy+2} Z', mut if dim else och)
        if kind == 'keepabove':
            tri = f'M{cx},{cy-5.5} L{cx+6},{cy+4.5} L{cx-6},{cy+4.5} Z'
            return F(tri, och) if (prs or hov) else S(tri)
        if kind == 'keepbelow':
            tri = f'M{cx},{cy+5.5} L{cx+6},{cy-4.5} L{cx-6},{cy-4.5} Z'
            return F(tri, och) if (prs or hov) else S(tri)
        if kind == 'alldesktops':   # after Agnes Martin: dot grid, one red
            o = ''
            for i in range(3):
                for j in range(3):
                    c_ = ver if (i, j) == (1, 1) and not dim else col
                    o += f'<circle cx="{cx - 4 + i * 4}" cy="{cy - 4 + j * 4}" r="{1.3 if (i, j) == (1, 1) else 0.9}" style="fill:{c_};fill-opacity:{op}"/>'
            return o
        if kind == 'shade':
            return S(f'M{cx-6},{cy-3} L{cx+6},{cy-3}', 1.6) + S(f'M{cx-6},{cy+2} L{cx+2},{cy+2}', 1.0)
        if kind == 'help':
            return S(f'M{cx-3},{cy-2.5} C{cx-3},{cy-6} {cx+3.5},{cy-6} {cx+3.5},{cy-2.5} C{cx+3.5},{cy} {cx},{cy} {cx},{cy+2.5}') + \
                   f'<circle cx="{cx}" cy="{cy+5}" r="0.9" style="fill:{col};fill-opacity:{op}"/>'
        return ''
    return draw

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    s = Sheet(); deco_set(P, s); w(f'{AU}/decoration.svg', s.svg())
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, buttons(P), size=(24, 24))
    aurorae_rc(AU, P['id'], {
        'ActiveTextColor': c(P['text']) + ',255', 'InactiveTextColor': c(P['muted']) + ',255', 'UseTextShadow': 'false',
        'TitleAlignment': 'Left', 'TitleVerticalAlignment': 'Center', 'Animation': 120, 'HaloActive': 'false',
        'HaloInactive': 'false', 'Shadow': 'true', 'DecorationPosition': 0, 'DecorationPositon': 0}, {
        'BorderLeft': BORD, 'BorderRight': BORD, 'BorderBottom': BORD,
        'TitleEdgeTop': 8, 'TitleEdgeBottom': 8, 'TitleEdgeLeft': 18, 'TitleEdgeRight': 14,
        'TitleEdgeTopMaximized': 8, 'TitleEdgeBottomMaximized': 8, 'TitleEdgeLeftMaximized': 18, 'TitleEdgeRightMaximized': 14,
        'TitleBorderLeft': 12, 'TitleBorderRight': 12, 'TitleHeight': 24,
        'ButtonWidth': 24, 'ButtonHeight': 24, 'ButtonSpacing': 6, 'ButtonMarginTop': 0, 'ButtonMarginTopMaximized': 0,
        'ExplicitButtonSpacer': 12, 'PaddingTop': PT, 'PaddingLeft': PL, 'PaddingRight': PR, 'PaddingBottom': PB})
    aurorae_meta(AU, P['id'], P['name'], 'Square card, ink rule under the title, the play-dot close button')

# ------------------------------------------------------------------ wallpapers: a hung painting / a Turrell aperture
import cairocffi as cairo, cv2
def wall(P):
    night = P is NIGHT
    def make(W, H):
        s_ = H / 1440
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
        ctx.set_source_rgb(*[v / 255 for v in P['win']]); ctx.paint()
        if not night:
            # floor line + a hung painting with its label
            ctx.set_source_rgb(*[v / 255 for v in (226, 222, 213)]); ctx.rectangle(0, 0.88 * H, W, 0.12 * H); ctx.fill()
            S = 380 * s_; px, py = 0.66 * W, 0.24 * H
            ctx.set_source_rgba(0, 0, 0, 0.10); ctx.rectangle(px + 10 * s_, py + 14 * s_, S, S); ctx.fill()
            ctx.set_source_rgb(0.04, 0.04, 0.04); ctx.rectangle(px, py, S, S); ctx.fill()
            cx, cy = px + S / 2, py + S / 2
            ctx.set_line_width(1.2 * s_); ctx.set_source_rgba(0.85, 0.82, 0.78, 0.35)
            for r in (0.34, 0.22, 0.11):
                ctx.arc(cx, cy, r * S, 0, 2 * np.pi); ctx.stroke()
            ctx.move_to(cx, cy - 0.11 * S); ctx.line_to(cx + 0.11 * S, cy); ctx.line_to(cx, cy + 0.11 * S); ctx.line_to(cx - 0.11 * S, cy); ctx.close_path(); ctx.stroke()
            for (a, r, rad, col) in [(-0.6, 0.34, 0.08, (0.12, 0.17, 0.5)), (2.4, 0.34, 0.065, (0.42, 0.12, 0.09)), (0, 0, 0.042, (0.42, 0.33, 0.75))]:
                ctx.arc(cx + np.cos(a) * r * S, cy + np.sin(a) * r * S, rad * S, 0, 2 * np.pi); ctx.set_source_rgb(*col); ctx.fill()
            # label: three hairline blocks
            ctx.set_source_rgba(0.08, 0.07, 0.07, 0.85); ctx.rectangle(px, py + S + 26 * s_, 120 * s_, 7 * s_); ctx.fill()
            ctx.set_source_rgba(0.08, 0.07, 0.07, 0.35)
            for k, ww in enumerate([230, 190, 150]): ctx.rectangle(px, py + S + 46 * s_ + k * 14 * s_, ww * s_, 3 * s_); ctx.fill()
        else:
            # Turrell aperture: a soft glowing lavender square in a dark room
            S = 340 * s_; px, py = 0.66 * W, 0.26 * H
            glow = np.zeros((H, W, 3), np.float32)
            g = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); gc = cairo.Context(g)
            gc.set_source_rgb(0.72, 0.64, 0.98); gc.rectangle(px, py, S, S); gc.fill()
            arr = np.frombuffer(g.get_data(), np.uint8).reshape(H, W, 4)[:, :, [2, 1, 0]].astype(np.float32)
            small = cv2.resize(arr, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
            halo = cv2.resize(cv2.GaussianBlur(small, (0, 0), 40 * s_), (W, H))
            mid = cv2.GaussianBlur(arr, (0, 0), 18 * s_)
            base = np.full((H, W, 3), P['win'], np.float32)
            img = base + halo * 0.55 + mid * 0.5 + arr * 0.35
            img += np.random.default_rng(3).normal(0, 1.2, (H, W, 1))
            return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, [2, 1, 0]].astype(np.int16)
        buf += np.random.default_rng(3).normal(0, 1.4, (H, W, 1)).astype(np.int16)
        return Image.fromarray(np.clip(buf, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

# ------------------------------------------------------------------ splash + global themes
def splash(P):
    bg, ink, mut = hx(P['win']), hx(P['text']), hx(P['muted'])
    return f'''import QtQuick

Rectangle {{
    id: root
    color: "{bg}"
    property int stage
    readonly property string serif: Qt.fontFamilies().indexOf("Instrument Serif") >= 0 ? "Instrument Serif" : "serif"
    readonly property string sans: Qt.fontFamilies().indexOf("Instrument Sans") >= 0 ? "Instrument Sans" : "sans-serif"

    Column {{
        anchors.centerIn: parent
        spacing: 26
        Item {{
            width: 220; height: 220
            anchors.horizontalCenter: parent.horizontalCenter
            Repeater {{
                model: 3
                Rectangle {{
                    anchors.centerIn: parent
                    width: 70 + index * 70; height: width; radius: width / 2
                    color: "transparent"; border.color: "{mut}"; border.width: 1; opacity: 0.5
                }}
            }}
            Rectangle {{ anchors.centerIn: parent; width: 24; height: 24; rotation: 45; color: "transparent"; border.color: "{ink}"; border.width: 1 }}
            Rectangle {{ anchors.centerIn: parent; width: 12; height: 12; radius: 6; color: "{hx(P['violet'])}" }}
            Repeater {{
                model: [{{ r: 35, s: 10, c: "{hx(P['ochre'])}", d: 1600 }}, {{ r: 70, s: 16, c: "{hx(P['vermilion'])}", d: 3200 }}, {{ r: 105, s: 22, c: "{hx(P['cobalt'])}", d: 6400 }}]
                Item {{
                    anchors.fill: parent
                    RotationAnimation on rotation {{ from: index * 120; to: index * 120 + 360; duration: modelData.d; loops: Animation.Infinite }}
                    Rectangle {{
                        x: parent.width / 2 + modelData.r - modelData.s / 2; y: parent.height / 2 - modelData.s / 2
                        width: modelData.s; height: modelData.s; radius: modelData.s / 2; color: modelData.c
                    }}
                }}
            }}
        }}
        Text {{ anchors.horizontalCenter: parent.horizontalCenter; text: "Orrery"; color: "{ink}"; font.family: root.serif; font.pixelSize: 44 }}
        Row {{
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 0
            Rectangle {{ width: 180 * Math.min(root.stage, 6) / 6; height: 2; color: "{ink}"; Behavior on width {{ NumberAnimation {{ duration: 400 }} }} }}
            Rectangle {{ width: 180 - 180 * Math.min(root.stage, 6) / 6; height: 2; color: "{hx(P['line'])}" }}
        }}
        Text {{ anchors.horizontalCenter: parent.horizontalCenter; text: "TUNING THE SCORE"; color: "{mut}"; font.family: root.sans; font.pixelSize: 11; font.letterSpacing: 3 }}
    }}
}}
'''
for P in VARIANTS:
    lnf(PKG, f"org.kde.orrery.{P['key']}.desktop", P['name'], f"Orrery, {P['label']}.", P['id'], 'Orrery', P['id'], P['icons'], splash(P))

# ------------------------------------------------------------------ widgets
for wid in ['org.kde.orrery.clock', 'org.kde.orrery.score']:
    copy_static(os.path.join(HERE, 'widgets', wid), f'{PKG}/plasma/plasmoids/{wid}')
for f in ['hud.sh', 'parse.js']:
    for wid in ['org.kde.orrery.score', 'org.kde.orrery.clock']:
        shutil.copy(os.path.join(HERE, '..', '..', '..', 'kit', 'static', 'probe', f), f'{PKG}/plasma/plasmoids/{wid}/contents/code/{f}')

GF = 'https://raw.githubusercontent.com/google/fonts/main/ofl'
env = dict(THEME='Orrery', SLUG='orrery', VARIANTS='day night', DEFAULT='day', ALIASES='light=day dark=night',
           OWNED=' '.join(['plasma/desktoptheme/Orrery', 'aurorae/themes/OrreryDay', 'aurorae/themes/OrreryNight',
                           'color-schemes/OrreryDay.colors', 'color-schemes/OrreryNight.colors', 'konsole/OrreryDay.colorscheme',
                           'konsole/OrreryNight.colorscheme', 'wallpapers/OrreryDay', 'wallpapers/OrreryNight',
                           'plasma/look-and-feel/org.kde.orrery.day.desktop', 'plasma/look-and-feel/org.kde.orrery.night.desktop']),
           WIDGETS='org.kde.orrery.clock@60,60,330,470 org.kde.orrery.score@420,60,420,520',
           WM_FONT='Instrument Serif,14,-1,5,400,0,0,0,0,0,0,0,0,0,0,1')
for P in VARIANTS:
    k = P['key']
    env.update({f'V_{k}_COLORS': P['id'], f'V_{k}_PLASMA': 'Orrery', f'V_{k}_DECO': P['id'], f'V_{k}_LNF': f'org.kde.orrery.{k}.desktop',
                f'V_{k}_WALL': P['id'], f'V_{k}_SOLID': SOLIDS[P['id']], f'V_{k}_KONSOLE': P['id'], f'V_{k}_ICONS': P['icons'], f'V_{k}_LABEL': P['label']})
theme_env(ROOT, env)
print('built', ROOT)
