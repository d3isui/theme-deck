"""Higher-level generators: a full Plasma style from a 'look', an Aurorae decoration from a painter,
a splash screen from a few colours. Built on kvec/kcommon."""
import os
import numpy as np
from kvec import *
from kcommon import w, hx, mix, desktoptheme_meta

LOCS = ['', 'south', 'north', 'east', 'west']
SIDE = {'': 'b', 'south': 'b', 'north': 't', 'east': 'r', 'west': 'l'}

def _r4(r):
    return r if isinstance(r, tuple) else (r, r, r, r)

def style_pack(DT, sid, name, desc, STYLE, look, blur=False):
    """look keys: dialog, header, panel, tooltip, widget (dicts with L/T/R/B, r, fill, line, lw, extra, margins,
    shadow=(spread, r, a, dy[, rgb]) or glow=(spread, cut, a, rgb)), viewitem (dict), tasks (fn(name, side)->dict)."""
    svgs = {}

    def box(s, pre, d):
        L, T, R, B = d.get('borders', (12, 12, 12, 12))
        # a corner can't be rounder than its corner piece is big: anything past it spills into the edge pieces,
        # which Plasma then stretches (the banding/notches around icons and bars)
        caps = (min(L, T), min(R, T), min(L, B), min(R, B))   # (tl, tr, bl, br), as frame() takes them
        rad = tuple(max(-c, min(c, v)) for v, c in zip(_r4(d.get('r', 0)), caps))
        frame(s, pre, L, T, R, B, d.get('C', 8), fill=d.get('fill'), line=d.get('line'), lw=d.get('lw', 1),
              radius=rad, extra=d.get('extra'), line_sides=d.get('line_sides', 'ltrb'))
        s.margins(pre, *d.get('margins', (L, T, R, B)))
        if d.get('tile_center'): s.hint(f'{pre}-hint-tile-center' if pre else 'hint-tile-center', 1, 1)

    def shadow(s, d, prefix='shadow'):
        if 'hard' in d:
            off, r, rgb = d['hard']
            hard_shadow_frame(s, prefix, off, max(r, 0), rgb)
        elif 'shadow' in d:
            sp, r, a, dy, *rgb = d['shadow']
            shadow_frame(s, prefix, sp, max(r, 0), a, rgb=rgb[0] if rgb else (0, 0, 0), dy=dy)
        elif 'glow' in d:
            sp, cut, a, rgb = d['glow']
            glow_frame(s, prefix, sp, cut, a, rgb)

    s = Sheet(STYLE); box(s, '', look['dialog']); shadow(s, look['dialog']); svgs['dialogs/background.svg'] = s
    s = Sheet(STYLE)
    h = look['header']; box(s, 'header', h['header']); box(s, 'footer', h['footer'])
    svgs['widgets/plasmoidheading.svg'] = s
    s = Sheet(STYLE)
    for pre in LOCS: box(s, pre, look.get('panel_by_loc', {}).get(pre, look['panel']))
    shadow(s, look['panel']); svgs['widgets/panel-background.svg'] = s
    s = Sheet(STYLE); box(s, '', look['tooltip']); shadow(s, look['tooltip']); svgs['widgets/tooltip.svg'] = s
    s = Sheet(STYLE); box(s, '', look['widget']); shadow(s, look['widget'])
    svgs['widgets/background.svg'] = s
    s = Sheet(STYLE)
    vi = look['viewitem']
    for st in ['normal', 'hover', 'focus', 'selected', 'selected+hover']:
        d = {'borders': vi.get('borders', (6, 6, 6, 6))}
        if vi.get('margins'): d['margins'] = vi['margins']
        d.update(vi.get(st) or {})
        box(s, st, d)
    svgs['widgets/viewitem.svg'] = s
    s = Sheet(STYLE)
    for name_ in ['normal', 'focus', 'hover', 'attention', 'minimized']:
        for loc in LOCS:
            d = dict(look['tasks'](name_, SIDE[loc]))
            if 'margins' not in d and look.get('task_pad'):
                # icon padding: edge side leaves room for the indicator, far side stays tight
                e, f = look['task_pad']; L, T, R, B = d['borders']; sd = SIDE[loc]
                d['margins'] = {'b': (min(L, 12), f, min(R, 12), e), 't': (min(L, 12), e, min(R, 12), f),
                                'l': (e, min(T, 12), f, min(B, 12)), 'r': (f, min(T, 12), e, min(B, 12))}[sd]
            box(s, f'{loc}-{name_}' if loc else name_, d)
    svgs['widgets/tasks.svg'] = s
    for rel, sheet in svgs.items():
        w(f'{DT}/{rel}', sheet.svg())
    desktoptheme_meta(DT, sid, name, desc, blur=blur)
    return {k: f'{DT}/{k}' for k in svgs}

def edge_rect(side, x, y, w_, h_, thick, inset=0):
    """Rect hugging an element's screen-edge side."""
    if side == 'b': return (x, y + h_ - thick - inset, w_, thick)
    if side == 't': return (x, y + inset, w_, thick)
    if side == 'r': return (x + w_ - thick - inset, y, thick, h_)
    return (x + inset, y, thick, h_)

EDGE = {'b': 'bottom', 't': 'top', 'l': 'left', 'r': 'right'}
CAPS = {'b': ('bottomleft', 'bottomright'), 't': ('topleft', 'topright'), 'l': ('topleft', 'bottomleft'), 'r': ('topright', 'bottomright')}

def task_borders(side, along, across=8):
    return (along, across, along, across) if side in 'tb' else (across, along, across, along)

# ------------------------------------------------------------------ aurorae
def deco_pack(sheet, P, g, painter, mask=False):
    """g: PL PR PT PB TT BORD TLW TRW (topleft/topright element widths incl. padding) BH (bottom element height incl. padding)
    shadow=(spread, a_active, a_inactive, dy, rgb) or glow=(spread, a_active, a_inactive, rgb), rtop, rbot.
    painter(n, active, bx0, by0, bw, bh) -> svg strings; body box already excludes padding."""
    PL, PR, PT, PB = g['PL'], g['PR'], g['PT'], g['PB']
    for active in (True, False):
        L, T, R, B, C = g['TLW'], PT + g['TT'], g['TRW'], g['BH'], g.get('C', 8)
        H, W = T + C + B, L + C + R
        img = None
        if 'hard' in g:     # solid offset shadow (neo-brutalist)
            off, rgb_a, rgb_i = g['hard']
            rt, rb = max(g.get('rtop', 0), 0), max(g.get('rbot', 0), 0)
            sdf = rounded_rect_sdf(H, W, PL + off, PT + off, W - PR + off, H - PB + off, rt, rb)
            body = rounded_rect_sdf(H, W, PL, PT, W - PR, H - PB, rt, rb)
            a = np.clip(0.5 - sdf, 0, 1)
            a = np.where(body <= -0.5, 0.0, a)
            img = np.zeros((H, W, 4), np.uint8); img[..., :3] = rgb_a if active else rgb_i; img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
        elif 'shadow' in g:
            sp, aa, ai, dy, rgb = g['shadow']
            sdf = rounded_rect_sdf(H, W, PL, PT + dy, W - PR, H - PB + dy, max(g.get('rtop', 0), 0), max(g.get('rbot', 0), 0))
            body = rounded_rect_sdf(H, W, PL, PT, W - PR, H - PB, max(g.get('rtop', 0), 0), max(g.get('rbot', 0), 0))
            a = shadow_alpha(sdf, sp, aa if active else ai, body)
            img = np.zeros((H, W, 4), np.uint8); img[..., :3] = rgb; img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
        elif 'glow' in g:
            sp, aa, ai, rgb = g['glow']
            cut = g.get('rtop', 0)
            pts = poly_body(H, W, PL, PT, W - PR, H - PB, (-cut if cut < 0 else 0, -cut if cut < 0 else 0, 0, 0))
            img = glow_raster(H, W, pts, sp, aa if active else ai, rgb)
        def body(n, x, y, w_, h_, active=active):
            bx0 = x + (PL if n in ('topleft', 'left', 'bottomleft') else 0)
            bw = w_ - (PL if n in ('topleft', 'left', 'bottomleft') else 0) - (PR if n in ('topright', 'right', 'bottomright') else 0)
            by0 = y + (PT if n in ('topleft', 'top', 'topright') else 0)
            bh = h_ - (PT if n in ('topleft', 'top', 'topright') else 0) - (PB if n in ('bottomleft', 'bottom', 'bottomright') else 0)
            return painter(n, active, bx0, by0, bw, bh)
        frame(sheet, 'decoration' + ('' if active else '-inactive'), L, T, R, B, C, fill=None, shadow_img=img, extra=body)
        if active and mask:
            def mk(n, x, y, w_, h_):
                bx0 = x + (PL if n in ('topleft', 'left', 'bottomleft') else 0)
                bw = w_ - (PL if n in ('topleft', 'left', 'bottomleft') else 0) - (PR if n in ('topright', 'right', 'bottomright') else 0)
                by0 = y + (PT if n in ('topleft', 'top', 'topright') else 0)
                bh = h_ - (PT if n in ('topleft', 'top', 'topright') else 0) - (PB if n in ('bottomleft', 'bottom', 'bottomright') else 0)
                return [rect(bx0, by0, bw, bh, hexp((0, 0, 0)))]
            frame(sheet, 'mask', L, T, R, B, C, fill=None, extra=mk)
    for active in (True, False):
        def mx(n, x, y, w_, h_, active=active):
            return painter('max-' + n, active, x, y, w_, h_)
        frame(sheet, 'decoration-maximized' + ('' if active else '-inactive'), max(2, g['TLW'] - PL), g['TT'], max(2, g['TRW'] - PR), 2,
              g.get('C', 8), fill=None, extra=mx)

def std_body(P, g, fill, line, title_fill=None, rtop=0, title_rule=None, extras=None):
    """A ready painter: rounded/cut top corners, title band fill (paint or (top,bottom) colours), border line,
    optional rule under the title and per-element extras(n, active, bx0, by0, bw, bh)."""
    TT, BORD = g['TT'], g['BORD']
    def painter(n, active, bx0, by0, bw, bh):
        out = []
        F = fill(active) if callable(fill) else fill
        Lp = line(active) if callable(line) else line
        if n.startswith('max-'):
            nn = n[4:]
            if nn in ('topleft', 'top', 'topright'):
                tf = title_fill(active, by0, TT) if title_fill else ([], F)
                out += tf[0] + [rect(bx0, by0, bw, bh, tf[1])]
                if title_rule: out.append(rect(bx0, by0 + bh - 1, bw, 1, title_rule(active)))
            else:
                out.append(rect(bx0, by0, bw, bh, F))
            if extras: out += extras(n, active, bx0, by0, bw, bh)
            return out
        top = n in ('topleft', 'top', 'topright')
        if top:
            rl = rtop if n == 'topleft' else 0; rr = rtop if n == 'topright' else 0
            tf = title_fill(active, by0, TT) if title_fill else ([], F)
            out += tf[0]
            if rtop < 0:  # chamfer
                c = -rtop
                pts = [(bx0 + (c if n == 'topleft' else 0), by0), (bx0 + bw - (c if n == 'topright' else 0), by0),
                       (bx0 + bw, by0 + (c if n == 'topright' else 0)), (bx0 + bw, by0 + bh), (bx0, by0 + bh), (bx0, by0 + (c if n == 'topleft' else 0))]
                pth = 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z'
            else:
                pth = rrect_path(bx0, by0, bw, bh, rl, rr, 0, 0)
            out.append(path(pth, tf[1]))
            # border on the outer edges
            if Lp is not None:
                if rtop < 0:
                    c = -rtop
                    corner = 'tl' if n == 'topleft' else ('tr' if n == 'topright' else None)
                    if corner:
                        out.append(corner_line(bx0, by0, bw, bh + 0.0, -c, corner, Lp, BORD and 1))
                    else:
                        out.append(rect(bx0, by0, bw, 1, Lp))
                else:
                    inner = rrect_path(bx0 + (1 if n == 'topleft' else 0), by0 + 1, bw - (1 if n == 'topleft' else 0) - (1 if n == 'topright' else 0),
                                       bh - 1, max(rl - 1, 0), max(rr - 1, 0), 0, 0)
                    out.append(path(pth + ' ' + inner, Lp, evenodd=True))
            if title_rule:
                ix0 = bx0 + (BORD if n == 'topleft' else 0); iw = bw - (BORD if n == 'topleft' else 0) - (BORD if n == 'topright' else 0)
                out.append(rect(ix0, by0 + TT - 1, iw, 1, title_rule(active)))
        else:
            out.append(rect(bx0, by0, bw, bh, F))
            if Lp is not None:
                if n in ('left', 'bottomleft'): out.append(rect(bx0, by0, 1, bh, Lp))
                if n in ('right', 'bottomright'): out.append(rect(bx0 + bw - 1, by0, 1, bh, Lp))
                if n.startswith('bottom'): out.append(rect(bx0, by0 + bh - 1, bw, 1, Lp))
        if extras: out += extras(n, active, bx0, by0, bw, bh)
        return out
    return painter

def rc_layout(g, title_edge=(6, 6), edges=(10, 10), title_h=22, bw=22, bh=22, spacing=4, title_borders=(10, 10), extra=None):
    d = {'BorderLeft': g['BORD'], 'BorderRight': g['BORD'], 'BorderBottom': g['BORD'],
         'TitleEdgeTop': title_edge[0], 'TitleEdgeBottom': title_edge[1], 'TitleEdgeLeft': edges[0], 'TitleEdgeRight': edges[1],
         'TitleEdgeTopMaximized': title_edge[0], 'TitleEdgeBottomMaximized': title_edge[1],
         'TitleEdgeLeftMaximized': edges[0], 'TitleEdgeRightMaximized': edges[1],
         'TitleBorderLeft': title_borders[0], 'TitleBorderRight': title_borders[1], 'TitleHeight': title_h,
         'ButtonWidth': bw, 'ButtonHeight': bh, 'ButtonSpacing': spacing, 'ButtonMarginTop': 0, 'ButtonMarginTopMaximized': 0,
         'ExplicitButtonSpacer': 10, 'PaddingTop': g['PT'], 'PaddingLeft': g['PL'], 'PaddingRight': g['PR'], 'PaddingBottom': g['PB']}
    assert title_edge[0] + title_h + title_edge[1] == g['TT'], 'title geometry mismatch'
    d.update(extra or {})
    return d

def rc_general(text, muted, align='Center', shadow=None, extra=None):
    d = {'ActiveTextColor': '%d,%d,%d,255' % tuple(text[:3]), 'InactiveTextColor': '%d,%d,%d,255' % tuple(muted[:3]),
         'UseTextShadow': 'true' if shadow else 'false', 'TitleAlignment': align, 'TitleVerticalAlignment': 'Center',
         'Animation': 150, 'HaloActive': 'false', 'HaloInactive': 'false', 'Shadow': 'true', 'DecorationPosition': 0, 'DecorationPositon': 0}
    if shadow:
        d.update({'ActiveTextShadowColor': '%d,%d,%d,%d' % shadow, 'InactiveTextShadowColor': '0,0,0,0', 'TextShadowOffsetX': 0, 'TextShadowOffsetY': 1})
    d.update(extra or {})
    return d

# ------------------------------------------------------------------ splash
def splash_qml(bg, fg, accent, title, sub='', font='sans-serif', style='bar', bg2=None, letter=4, weight='Font.Normal', size=40):
    grad = (f'gradient: Gradient {{ GradientStop {{ position: 0; color: "{bg}" }} GradientStop {{ position: 1; color: "{bg2}" }} }}'
            if bg2 else f'color: "{bg}"')
    if style == 'dots':
        prog = f'''Row {{ anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater {{ model: 6; Rectangle {{ width: 10; height: 10; radius: 5; color: index < root.stage ? "{accent}" : Qt.rgba(0.5,0.5,0.5,0.3) }} }} }}'''
    elif style == 'blocks':
        prog = f'''Row {{ anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater {{ model: 12; Rectangle {{ width: 14; height: 14; color: index < root.stage * 2 ? "{accent}" : Qt.rgba(0.5,0.5,0.5,0.25) }} }} }}'''
    else:
        prog = f'''Item {{ anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle {{ anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }}
            Rectangle {{ width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "{accent}"
                Behavior on width {{ NumberAnimation {{ duration: 400; easing.type: Easing.OutCubic }} }} }} }}'''
    return f'''import QtQuick

Rectangle {{
    id: root
    {grad}
    property int stage
    Column {{
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity {{ from: 0; to: 1; duration: 700; running: true }}
        Text {{
            anchors.horizontalCenter: parent.horizontalCenter
            text: "{title}"; color: "{fg}"
            font.family: "{font}"; font.pixelSize: {size}; font.weight: {weight}; font.letterSpacing: {letter}
        }}
        {prog}
        Text {{
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "{sub}"; color: "{accent}"; opacity: 0.85
            font.family: "{font}"; font.pixelSize: 13; font.letterSpacing: 3
        }}
    }}
}}
'''
