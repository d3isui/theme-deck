"""Mobile — a kinetic sculpture in a white gallery: steel wire, sheet-metal discs and petals in red, black, yellow and
blue, balancing. Window buttons hang from wires; the focused app gets a little balanced arm. Light 'Gallery' and
dark 'Nocturne' (the same piece under a spotlight after hours)."""
import sys, os, math
import numpy as np
import cairocffi as cairo
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED, BLACK, YELLOW, BLUE = (206, 44, 32), (22, 22, 22), (238, 184, 24), (30, 72, 160)
GALLERY = dict(key='gallery', label='Gallery (light)', id='MobileGallery', name='Mobile Gallery',
    win=(247, 246, 242), view=(255, 255, 255), surf=(238, 236, 231), header=(247, 246, 242), text=(20, 20, 20), muted=(120, 118, 112),
    accent=RED, selbg=(22, 22, 22), seltext=(255, 255, 255), link=(30, 72, 160), visited=(120, 50, 130), pos=(30, 130, 80),
    neu=(196, 140, 10), neg=RED, hover=RED, comp_bg=(20, 20, 22), comp_text=(236, 234, 228), icons='breeze',
    wall=(240, 238, 233), wire=(24, 24, 24), shapes=[RED, BLACK, YELLOW, BLUE, BLACK, RED], shade=(0, 0, 0))
NOCTURNE = dict(key='nocturne', label='Nocturne (dark)', id='MobileNocturne', name='Mobile Nocturne',
    win=(21, 21, 23), view=(14, 14, 16), surf=(31, 31, 34), header=(21, 21, 23), text=(236, 234, 228), muted=(142, 140, 136),
    accent=(232, 72, 52), selbg=(236, 234, 228), seltext=(20, 20, 22), link=(120, 156, 240), visited=(200, 140, 220), pos=(110, 200, 140),
    neu=(244, 196, 60), neg=(232, 72, 52), hover=(232, 72, 52), comp_bg=(247, 246, 242), comp_text=(20, 20, 20), icons='breeze-dark',
    wall=(18, 18, 20), wire=(210, 206, 198), shapes=[(232, 72, 52), (236, 232, 222), (244, 196, 60), (70, 110, 210), (236, 232, 222), (232, 72, 52)], shade=(0, 0, 0))
VARIANTS = (GALLERY, NOCTURNE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NOCTURNE:
        ansi = [((40, 40, 44), (120, 118, 114)), ((232, 72, 52), (246, 122, 104)), ((110, 200, 140), (156, 224, 176)), ((244, 196, 60), (250, 220, 130)),
                ((96, 134, 226), (146, 176, 246)), ((196, 120, 200), (222, 164, 226)), ((90, 186, 196), (146, 214, 222)), ((210, 206, 198), (250, 248, 244))]
    else:
        ansi = [((20, 20, 20), (120, 118, 112)), ((196, 40, 28), (226, 80, 62)), ((30, 128, 76), (60, 160, 104)), ((176, 128, 0), (210, 160, 20)),
                ((30, 72, 160), (64, 106, 200)), ((128, 50, 130), (164, 86, 166)), ((20, 116, 130), (50, 150, 164)), ((200, 198, 192), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: hairline gallery cards; the focus marker is a balanced arm
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def arm(side, weight, counter, th=1.4, inset=5, rr=4.0, rc=2.6):
    """a wire along the inner edge with a weight disc at one end and a smaller counterweight at the other"""
    def ex(n, x, y, w_, h_):
        out = []
        if side in 'tb':
            yy = y + h_ - inset if side == 'b' else y + inset
            if n == ('bottom' if side == 'b' else 'top'): out.append(rect(x, yy - th / 2, w_, th, INK()))
            if n == ('bottomleft' if side == 'b' else 'topleft'):
                out += [rect(x + rr + 1, yy - th / 2, w_ - rr - 1, th, INK()), f'<circle cx="{x+rr+1}" cy="{yy}" r="{rr}" {weight.attrs()}/>']
            if n == ('bottomright' if side == 'b' else 'topright'):
                out += [rect(x, yy - th / 2, w_ - rc - 1, th, INK()), f'<circle cx="{x+w_-rc-1}" cy="{yy}" r="{rc}" {counter.attrs()}/>']
        else:
            xx = x + w_ - inset if side == 'r' else x + inset
            if n == ('right' if side == 'r' else 'left'): out.append(rect(xx - th / 2, y, th, h_, INK()))
            if n == ('topright' if side == 'r' else 'topleft'):
                out += [rect(xx - th / 2, y + rr + 1, th, h_ - rr - 1, INK()), f'<circle cx="{xx}" cy="{y+rr+1}" r="{rr}" {weight.attrs()}/>']
            if n == ('bottomright' if side == 'r' else 'bottomleft'):
                out += [rect(xx - th / 2, y, th, h_ - rc - 1, INK()), f'<circle cx="{xx}" cy="{y+h_-rc-1}" r="{rc}" {counter.attrs()}/>']
        return out
    return ex
INNER = {'t': 'b', 'b': 't', 'l': 'r', 'r': 'l'}   # the arm hangs on the side facing the screen
card = lambda r, m, fill=0.99: dict(borders=(r + 2,) * 4, r=r, fill=cls('Background', fill), line=INK(0.16), lw=1, margins=m,
                                    shadow=(22, r, 0.12, 6, (0, 0, 0)))
def edge_bar(face):
    """a bar fixed to a screen edge: hairlines on the three free sides"""
    sides = {'b': 'lbr', 't': 'ltr', 'l': 'tlb', 'r': 'trb'}[face]
    return dict(borders=(6, 6, 6, 6), r=0, fill=cls('Background', 0.99), line=INK(0.18), lw=1, line_sides=sides, margins=(10, 4, 10, 4))
look = dict(
    dialog=card(2, (16, 16, 16, 16)),
    header=dict(header=dict(borders=(4, 4, 4, 2), r=0, fill=cls('Background', 0.99), line=INK(0.16), lw=1, line_sides='ltr', margins=(16, 16, 16, 14)),
                footer=dict(borders=(4, 2, 4, 4), r=0, fill=cls('Background', 0.99), line=INK(0.16), lw=1, line_sides='lbr', margins=(16, 14, 16, 16))),
    panel=edge_bar('b'), panel_by_loc={'north': edge_bar('b'), 'south': edge_bar('t'), 'west': edge_bar('r'), 'east': edge_bar('l'), '': edge_bar('b')},
    tooltip=card(2, (12, 8, 12, 8)),
    widget=card(2, (22, 20, 22, 20), 0.97),
    viewitem=dict(borders=(4, 4, 4, 4), margins=(10, 5, 10, 5),
                  hover=dict(r=2, fill=INK(0.05)), focus=dict(r=2, line=INK(0.5)),
                  selected=dict(r=2, fill=cls('Highlight', 0.16), line=INK(0.6)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.22), line=INK(0.7))}),
    task_pad=(4, 4),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 12, 9)),
        'focus': dict(borders=task_borders(side, 12, 9), extra=arm(INNER[side], cls('NegativeText'), INK())),
        'hover': dict(borders=task_borders(side, 12, 9), r=2, fill=INK(0.05)),
        'attention': dict(borders=task_borders(side, 12, 9), extra=arm(INNER[side], cls('NeutralText'), cls('NeutralText'))),
        'minimized': dict(borders=task_borders(side, 12, 9), extra=pill_extra(INNER[side], INK(0.25), 1.2, 5)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Mobile'
STYLE_SVGS = style_pack(DT, 'Mobile', 'Mobile', 'Hairline gallery cards; the focused app gets a little balanced arm. Follows your colour scheme.',
                        stylemap(GALLERY), look)

# ------------------------------------------------------------------ aurorae: a square card; the buttons hang from wires
def petal_d(cx, cy, L, wdt, ang):
    """a lens-shaped petal centred on (cx, cy), length L, width wdt, rotated ang degrees"""
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux
    p0 = (cx - ux * L / 2, cy - uy * L / 2); p1 = (cx + ux * L / 2, cy + uy * L / 2)
    c0 = (cx + vx * wdt, cy + vy * wdt); c1 = (cx - vx * wdt, cy - vy * wdt)
    return f'M{p0[0]:.2f},{p0[1]:.2f} Q{c0[0]:.2f},{c0[1]:.2f} {p1[0]:.2f},{p1[1]:.2f} Q{c1[0]:.2f},{c1[1]:.2f} {p0[0]:.2f},{p0[1]:.2f} Z'
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=24, PR=24, PT=16, PB=34, TT=38, BORD=1, TLW=24 + 8, TRW=24 + 8, BH=34 + 1 + 8, rtop=0,
             shadow=(26, 0.13 if P is GALLERY else 0.55, 0.06 if P is GALLERY else 0.3, 8, (0, 0, 0)))
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['text'], 0.20 if a else 0.10), rtop=0,
                       title_rule=lambda a, P=P: hexp(P['text'], 0.10))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        cx = bw / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else 1
        col = {'close': P['shapes'][0], 'maximize': P['shapes'][1], 'restore': P['shapes'][1], 'minimize': P['shapes'][2]}.get(kind, P['shapes'][3])
        wire = P['wire']
        out = []
        tilt = 14 if (hov or prs) else 0
        g_ = f'<g transform="rotate({tilt} {cx} 0)">'
        # the wire from the top of the title bar, then the shape
        out.append(g_)
        sy = 21
        out.append(f'<path d="M{cx},0 L{cx},{sy-7}" style="fill:none;stroke:{hx(wire)};stroke-width:1.2;stroke-opacity:{(0.35 if dim else 0.9)*op}"/>')
        if dim:
            sh = lambda d_: f'<path d="{d_}" style="fill:none;stroke:{hx(P["muted"])};stroke-width:1.4;stroke-opacity:{op}"/>'
        else:
            sh = lambda d_: f'<path d="{d_}" style="fill:{hx(col)};fill-opacity:{op}"/>'
        if kind == 'close':
            out.append(sh(f'M{cx-7},{sy} a7,7 0 1,0 14,0 a7,7 0 1,0 -14,0 Z'))
        elif kind in ('maximize', 'restore'):
            out.append(sh(petal_d(cx, sy, 17, 6.5, 90 if kind == 'maximize' else 0)))
        elif kind == 'minimize':
            out.append(sh(f'M{cx-6.5},{sy-3} L{cx+6.5},{sy-3} A6.5,6.5 0 0,1 {cx-6.5},{sy-3} Z'))   # a half-disc, flat side up
        else:
            out.append(sh(f'M{cx-4.5},{sy} a4.5,4.5 0 1,0 9,0 a4.5,4.5 0 1,0 -9,0 Z'))
        if (hov or prs) and not dim:
            ink = '#ffffff' if (kind != 'minimize' and not (P is NOCTURNE and kind in ('maximize', 'restore'))) else '#141414'
            G = {'close': f'M{cx-2.6},{sy-2.6} L{cx+2.6},{sy+2.6} M{cx+2.6},{sy-2.6} L{cx-2.6},{sy+2.6}',
                 'maximize': f'M{cx},{sy-3.5} L{cx},{sy+3.5} M{cx-3.5},{sy} L{cx+3.5},{sy}', 'restore': f'M{cx-3.5},{sy} L{cx+3.5},{sy}',
                 'minimize': f'M{cx-3},{sy-1} L{cx+3},{sy-1}'}.get(kind)
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{ink};stroke-width:1.5;stroke-linecap:round"/>')
        out.append('</g>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 34))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'),
               rc_layout(g, (0, 4), (16, 16), 34, 24, 34, 8, (14, 14)))
    aurorae_meta(AU, P['id'], P['name'], 'A square gallery card; the buttons hang from wires and swing on hover')

# ------------------------------------------------------------------ wallpaper: a mobile and its shadow on the wall
def mobile_tree(rng, depth, span):
    """returns a nested arm: (span, left, right, drop) where children are arms or ('shape', kind, size)"""
    if depth == 0 or (depth < 3 and rng.random() < 0.3):
        return ('shape', ['disc', 'petal', 'disc', 'crescent', 'petal'][int(rng.integers(5))], rng.uniform(0.6, 1.3))
    right = (mobile_tree(rng, 2, span * 0.4) if depth >= 4 and rng.random() < 0.6 else
             ('shape', ['disc', 'petal'][int(rng.integers(2))], rng.uniform(0.8, 1.5)))
    return ('arm', span, mobile_tree(rng, depth - 1, span * rng.uniform(0.45, 0.65)), right, rng.uniform(0.35, 0.6))
def draw_mobile(ctx, node, x, y, unit, cols, ci, wire_rgb, lw, tilt=0.0, top=False):
    if node[0] == 'shape':
        _, kind, sz = node
        r = unit * 0.5 * sz
        col = cols[ci[0] % len(cols)]; ci[0] += 1
        ctx.set_source_rgb(*[c / 255 for c in wire_rgb]); ctx.set_line_width(lw)
        ctx.move_to(x, y); ctx.line_to(x, y + unit * 0.4); ctx.stroke()
        cy = y + unit * 0.4 + r
        ctx.save(); ctx.translate(x, cy)
        if kind == 'disc':
            ctx.arc(0, 0, r, 0, 2 * math.pi)
        elif kind == 'petal':
            ctx.rotate(tilt * 2 + 0.6); ctx.move_to(-r * 1.5, 0); ctx.curve_to(-r * 0.5, -r * 1.1, r * 0.5, -r * 1.1, r * 1.5, 0)
            ctx.curve_to(r * 0.5, r * 1.1, -r * 0.5, r * 1.1, -r * 1.5, 0)
        else:
            ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.arc_negative(r * 0.45, -r * 0.2, r * 0.8, 2 * math.pi, 0)
        ctx.set_source_rgb(*[c / 255 for c in col]); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.fill()
        ctx.restore()
        return
    _, span, left, right, frac = node
    drop = unit * (4.4 if top else 1.0)
    ctx.set_source_rgb(*[c / 255 for c in wire_rgb]); ctx.set_line_width(lw)
    ctx.move_to(x, y); ctx.line_to(x, y + drop); ctx.stroke()
    py = y + drop
    lx, rx = x - span * frac, x + span * (1 - frac)
    ly, ry = py + math.sin(tilt) * span * frac * 0.25, py - math.sin(tilt) * span * (1 - frac) * 0.25
    ctx.move_to(lx, ly); ctx.curve_to(lx + span * 0.3, py - unit * 0.12, rx - span * 0.3, py - unit * 0.12, rx, ry); ctx.stroke()
    draw_mobile(ctx, left, lx, ly, unit * 0.8, cols, ci, wire_rgb, lw, tilt * 0.7 + 0.08)
    draw_mobile(ctx, right, rx, ry, unit, cols, ci, wire_rgb, lw, tilt * 0.7 - 0.05)
def wall(P):
    def make(W, H):
        s_ = H / 1440
        def layer(shadow):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
            rng = np.random.default_rng(23)
            tree = mobile_tree(rng, 5, W * 0.32)
            cols = [(0, 0, 0)] if shadow else P['shapes']
            draw_mobile(ctx, tree, W * 0.68, -10 * s_, 150 * s_, cols, [0], (0, 0, 0) if shadow else P['wire'], 3.0 * s_, 0.10, top=True)
            a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0, 3]].copy()
            return a
        fg, sh = layer(False), layer(True)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        base = np.zeros((H, W, 3), np.float32) + np.array(P['wall'], np.float32)
        if P is NOCTURNE:   # a spotlight from above
            spot = np.exp(-(((xx - W * 0.6) / (W * 0.30)) ** 2 + ((yy - H * 0.45) / (H * 0.75)) ** 2))
            base += spot[..., None] * np.array([38, 36, 34], np.float32)
        else:
            base *= (1.02 - 0.05 * ((xx / W - 0.6) ** 2 + (yy / H - 0.4) ** 2))[..., None]
        # the shadow: shifted, blurred, faint (done at quarter size)
        a_sh = sh[..., 3].astype(np.float32) / 255
        q = cv2.resize(a_sh, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        q = cv2.GaussianBlur(q, (0, 0), 5 * s_)
        M = np.float32([[1, 0, 70 * s_ / 4], [0, 1, 90 * s_ / 4]]); q = cv2.warpAffine(q, M, (W // 4, H // 4))
        a_sh = cv2.resize(q, (W, H))
        base *= (1 - a_sh[..., None] * (0.16 if P is GALLERY else 0.5))
        a = fg[..., 3:4].astype(np.float32) / 255
        out = base * (1 - a) + fg[..., :3].astype(np.float32) * a
        out += np.random.default_rng(5).normal(0, 1.6, (H, W, 1))
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    return make
import cv2
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.mobile.{P['key']}.desktop", P['name'], 'A kinetic sculpture in a white gallery.', P['id'], 'Mobile', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['text']), hx(P['accent']), 'mobile', 'balancing', 'Syne', 'dots', letter=6, weight='Font.DemiBold', size=44))

install_widget(HERE, PKG, 'org.kde.mobile.balance')
write_env(ROOT, 'Mobile', 'mobile', VARIANTS, 'gallery', 'light=gallery dark=nocturne day=gallery night=nocturne', lambda P: 'Mobile',
          widgets='org.kde.mobile.balance@140,90,460,520',
          extra={'WM_FONT': 'Syne,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
