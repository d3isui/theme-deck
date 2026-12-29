"""Americana — Fourth-of-July bunting and a well-worn pair of jeans. Light 'Independence' (cream, navy, red ribbon
stripes, star buttons) and dark 'Denim' (indigo twill, orange top-stitching, copper rivets stamped with stars).
A floating parade-banner bar and a highway-sign widget with an uptime odometer."""
import sys, os, math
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
NAVY, RED, CREAM, COPPER = (28, 42, 86), (182, 34, 52), (248, 243, 232), (184, 115, 51)
INDEP = dict(key='independence', label='Independence (light)', id='AmericanaIndependence', name='Americana Independence', plasma='AmericanaIndependence',
    win=CREAM, view=(255, 252, 246), surf=(238, 230, 214), header=(244, 238, 224), text=(24, 36, 72), muted=(112, 118, 142),
    accent=RED, selbg=(36, 58, 120), seltext=(255, 255, 255), link=(36, 80, 170), visited=(140, 40, 90), pos=(40, 120, 70),
    neu=(196, 140, 30), neg=RED, hover=RED, comp_bg=(24, 36, 72), comp_text=CREAM, icons='breeze', bg=(244, 238, 224))
DENIM = dict(key='denim', label='Denim (dark)', id='AmericanaDenim', name='Americana Denim', plasma='AmericanaDenim',
    win=(36, 48, 82), view=(27, 37, 64), surf=(46, 60, 98), header=(40, 54, 90), text=(234, 228, 214), muted=(152, 162, 186),
    accent=(222, 146, 64), selbg=(176, 104, 46), seltext=(255, 255, 255), link=(150, 182, 240), visited=(232, 152, 182), pos=(132, 202, 132),
    neu=(230, 160, 70), neg=(230, 92, 92), hover=(222, 146, 64), comp_bg=CREAM, comp_text=(24, 36, 72), icons='breeze-dark', bg=(30, 42, 74))
VARIANTS = (INDEP, DENIM)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is DENIM:
        ansi = [((46, 60, 98), (120, 132, 162)), ((236, 104, 104), (250, 146, 146)), ((132, 202, 132), (176, 226, 170)), ((236, 186, 96), (250, 214, 140)),
                ((130, 166, 240), (172, 198, 250)), ((210, 140, 200), (232, 178, 226)), ((110, 196, 206), (160, 222, 228)), ((222, 216, 202), (255, 252, 244))]
    else:
        ansi = [((24, 36, 72), (112, 118, 142)), ((182, 34, 52), (214, 70, 86)), ((40, 120, 70), (70, 152, 98)), ((168, 112, 20), (200, 146, 40)),
                ((36, 70, 160), (70, 104, 196)), ((128, 50, 120), (160, 84, 150)), ((30, 116, 130), (60, 148, 160)), ((214, 206, 190), (255, 252, 246))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def star_d(cx, cy, R, r=None, rot=-90):
    r = r if r is not None else R * 0.42
    pts = []
    for i in range(10):
        a = math.radians(rot + i * 36); rr = R if i % 2 == 0 else r
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z'

# ------------------------------------------------------------------ plasma styles: ribbon stripes (Independence) / top-stitched denim
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def stitch(inset, paint):
    """a dashed thread line `inset` px in from the outer edge; dash 5, gap 3 = the 8px tile period of frame edges"""
    def ex(n, x, y, w_, h_):
        out = []
        if n in ('top', 'bottom'):
            yy = y + inset if n == 'top' else y + h_ - inset - 1.5
            out += [rect(x + k, yy, 5, 1.5, paint) for k in range(0, int(w_), 8)]
        if n in ('left', 'right'):
            xx = x + inset if n == 'left' else x + w_ - inset - 1.5
            out += [rect(xx, y + k, 1.5, 5, paint) for k in range(0, int(h_), 8)]
        return out
    return ex
def ribbon(n, x, y, w_, h_):
    """three thin stripes, red-cream-red, along the bottom edge"""
    if not n.startswith('bottom'): return []
    return [rect(x, y + h_ - 8, w_, 2.5, cls('NegativeText')), rect(x, y + h_ - 5.5, w_, 2, cls('ViewBackground')), rect(x, y + h_ - 3.5, w_, 2.5, cls('NegativeText'))]
def look_for(P):
    denim = P is DENIM
    if denim:
        thread = cls('NeutralText', 0.9)
        card = lambda r, m: dict(borders=(r + 2,) * 4, r=r, fill=cls('Background', 0.98), line=INK(0.25), lw=1, margins=m,
                                 extra=stitch(5, thread), shadow=(16, r, 0.40, 4, (0, 0, 0)))
        panel = dict(borders=(14, 12, 14, 12), r=12, fill=cls('Background', 0.97), line=INK(0.25), lw=1, margins=(14, 5, 14, 5),
                     extra=stitch(5, thread), shadow=(14, 12, 0.40, 3, (0, 0, 0)))
    else:
        card = lambda r, m: dict(borders=(r + 2,) * 4, r=r, fill=cls('Background', 0.99), line=INK(), lw=2, margins=m,
                                 extra=chain(lambda n, x, y, w_, h_: [rect(x, y + 5, w_, 1, cls('NegativeText'))] if n == 'top' else [],
                                             lambda n, x, y, w_, h_: [rect(x, y + h_ - 6, w_, 1, cls('NegativeText'))] if n == 'bottom' else []),
                                 shadow=(16, r, 0.16, 4, (24, 36, 72)))
        panel = dict(borders=(8, 6, 8, 12), r=6, fill=cls('Background', 0.99), line=INK(), lw=2, margins=(12, 4, 12, 10),
                     extra=chain(lambda n, x, y, w_, h_: [rect(x, y, w_, 5, INK())] if n.startswith('top') and n == 'top' else [], ribbon),
                     shadow=(14, 6, 0.22, 3, (24, 36, 72)))
    return dict(
        dialog=card(8, (16, 16, 16, 16)),
        header=dict(header=dict(borders=(10, 10, 10, 3), r=(8, 8, 0, 0), fill=cls('Background', 0.99), line=INK(0.5), lw=1, line_sides='ltr', margins=(16, 16, 16, 14)),
                    footer=dict(borders=(10, 3, 10, 10), r=(0, 0, 8, 8), fill=cls('Background', 0.99), line=INK(0.5), lw=1, line_sides='lbr', margins=(16, 14, 16, 16))),
        panel=panel,
        tooltip=card(6, (12, 8, 12, 8)),
        widget=card(10, (20, 18, 20, 18)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.14)), focus=dict(r=6, line=cls('Highlight')),
                      selected=dict(r=6, fill=cls('Highlight', 0.40)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.50))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 8)),
            'focus': dict(borders=task_borders(side, 10, 8), r=8, fill=cls('Highlight', 0.30 if denim else 0.16), line=cls('Highlight'), lw=2),
            'hover': dict(borders=task_borders(side, 10, 8), r=8, fill=cls('Highlight', 0.14)),
            'attention': dict(borders=task_borders(side, 10, 8), r=8, fill=cls('NegativeText', 0.40)),
            'minimized': dict(borders=task_borders(side, 10, 8), r=8, line=cls('Highlight', 0.5), lw=1),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Parade-banner panels with ribbon stripes, or top-stitched denim.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    denim = P is DENIM
    B_ = 6 if denim else 2
    g = dict(PL=22, PR=22, PT=14, PB=30, TT=40, BORD=B_, TLW=22 + 16, TRW=22 + 16, BH=30 + B_ + 8, rtop=10, C=8,
             shadow=(24, 0.5 if denim else 0.22, 0.25 if denim else 0.10, 6, (0, 0, 0) if denim else (24, 36, 72)))
    def extras(n, active, bx0, by0, bw, bh, P=P, denim=denim, B_=B_):
        nn = n[4:] if n.startswith('max-') else n
        a = 1.0 if active else 0.5
        out = []
        top = nn in ('topleft', 'top', 'topright')
        x0 = bx0 + (B_ if nn in ('topleft', 'left', 'bottomleft') and not n.startswith('max-') else 0)
        x1 = bx0 + bw - (B_ if nn in ('topright', 'right', 'bottomright') and not n.startswith('max-') else 0)
        if denim:
            th = hexp((230, 160, 70), 0.9 * a)
            if top:
                # twill: fine 45-degree lines, 4px apart (divides every element width)
                for k in range(-40, int(bw) + 40, 4):
                    out.append(f'<path d="M{bx0+k},{by0+40} L{bx0+k+40},{by0}" style="fill:none;stroke:#ffffff;stroke-opacity:0.035;stroke-width:1"/>')
                for k in range(0, int(bw), 8):   # the seam under the title
                    if bx0 + k + 5 <= x1 and bx0 + k >= x0: out.append(rect(bx0 + k, by0 + 40 - 6, 5, 1.5, th))
                out.append(rect(x0, by0 + 40 - 2, x1 - x0, 2, hexp((0, 0, 0), 0.25)))
            if not n.startswith('max-'):
                if nn == 'left': out += [rect(bx0 + 2.5, by0 + k, 1.5, 5, th) for k in range(0, int(bh), 8)]
                if nn == 'right': out += [rect(bx0 + bw - 4, by0 + k, 1.5, 5, th) for k in range(0, int(bh), 8)]
                if nn == 'bottom': out += [rect(bx0 + k, by0 + bh - 4, 5, 1.5, th) for k in range(0, int(bw), 8)]
        else:
            if top:   # a red-cream-red ribbon under the title
                y = by0 + 40 - 7
                out += [rect(x0, y, x1 - x0, 2, hexp(RED, a)), rect(x0, y + 2, x1 - x0, 1.5, hexp(CREAM, a)), rect(x0, y + 3.5, x1 - x0, 2, hexp(RED, a)),
                        rect(x0, y + 5.5, x1 - x0, 1.5, hexp(NAVY, 0.25 * a))]
        return out
    title_band = lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win']))
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, denim=denim: hexp((0, 0, 0), 0.5 if act else 0.3) if denim else hexp(NAVY, 0.9 if act else 0.4),
                       title_fill=title_band, rtop=10, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, denim=denim):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else 1
        G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'minimize': f'M{cx-3.5},{cy+0.5} L{cx+3.5},{cy+0.5}',
             'maximize': f'M{cx-3},{cy-3} L{cx+3},{cy-3} L{cx+3},{cy+3} L{cx-3},{cy+3} Z', 'restore': f'M{cx-3.5},{cy+2} L{cx},{cy-2} L{cx+3.5},{cy+2}'}.get(kind)
        out = []
        if denim:   # a copper rivet stamped with a star; hover polishes it and shows the action
            base = (196, 70, 60) if kind == 'close' else COPPER
            if dim: base = mix(base, P['win'], 0.5)
            hi, lo = mix(base, (255, 236, 200), 0.5 if (hov or prs) else 0.3), mix(base, (0, 0, 0), 0.35)
            out.append(f'<defs><radialGradient id="rv{kind}{st}" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stop-color="{hx(hi)}"/><stop offset="1" stop-color="{hx(lo)}"/></radialGradient></defs>')
            out.append(f'<circle cx="{cx}" cy="{cy+0.8}" r="10" style="fill:#000000;fill-opacity:{0.35*op}"/>')
            out.append(f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:url(#rv{kind}{st});fill-opacity:{op}"/>')
            out.append(f'<circle cx="{cx}" cy="{cy}" r="7.2" style="fill:none;stroke:{hx(lo)};stroke-width:1;stroke-opacity:{0.7*op}"/>')
            if (hov or prs) and G:
                out.append(f'<path d="{G}" style="fill:none;stroke:#2a1a0e;stroke-width:1.8;stroke-linecap:round;stroke-opacity:{op}"/>')
            else:
                out.append(f'<path d="{star_d(cx, cy, 5.2)}" style="fill:{hx(lo)};fill-opacity:{0.85*op}"/>')
        else:       # a star: red for close, navy for the rest; hover fills a navy medallion behind it
            col = RED if kind == 'close' else NAVY
            if dim: col = mix(col, P['win'], 0.55)
            if hov or prs:
                out.append(f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:{hx(col)};fill-opacity:{op}"/>')
                if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(CREAM)};stroke-width:1.8;stroke-linecap:round;stroke-opacity:{op}"/>')
            else:
                out.append(f'<path d="{star_d(cx, cy + 0.6, 9.5)}" style="fill:{hx(col)};fill-opacity:{op};stroke:{hx(col)};stroke-width:1;stroke-linejoin:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(26, 26))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'),
               rc_layout(g, (7, 7), (16, 16), 26, 26, 26, 6, (16, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A ribbon-striped title with star buttons, or stitched denim with copper rivets')

# ------------------------------------------------------------------ wallpapers: bunting swags / a denim yoke with patches
import cv2
def draw_star(d, cx, cy, R, fill, rot=-90, r=None):
    r = R * 0.42 if r is None else r
    pts = [(cx + (R if i % 2 == 0 else r) * math.cos(math.radians(rot + i * 36)), cy + (R if i % 2 == 0 else r) * math.sin(math.radians(rot + i * 36))) for i in range(10)]
    d.polygon(pts, fill=fill)
def wall(P):
    def make(W, H):
        s_ = H / 1440
        rng = np.random.default_rng(7)
        if P is INDEP:
            SS = 2
            img = Image.new('RGB', (W * SS, H * SS), P['bg']); d = ImageDraw.Draw(img)
            # faint broad stripes in the lower half
            for k in range(7):
                if k % 2 == 0: d.rectangle([0, int((H * 0.58 + k * 58 * s_) * SS), W * SS, int((H * 0.58 + (k + 1) * 58 * s_) * SS)], fill=(240, 224, 214))
            # bunting: fan swags hanging from the top edge
            n = 4; sw = W / n
            for i in range(n):
                cx = (i + 0.5) * sw; R = sw * 0.42; top = 20 * s_
                bands = [(NAVY, 0.36), (CREAM, 0.44), (RED, 0.58), (CREAM, 0.72), (RED, 0.86), (CREAM, 1.0)]
                for col, f in reversed(bands):
                    rr = R * f
                    d.pieslice([(cx - rr) * SS, (top - rr) * SS, (cx + rr) * SS, (top + rr) * SS], 0, 180, fill=col)
                d.arc([(cx - R) * SS, (top - R) * SS, (cx + R) * SS, (top + R) * SS], 0, 180, fill=(200, 190, 170), width=int(3 * s_ * SS))
                for j in range(5):   # stars in the navy band
                    a = math.radians(22 + j * 34); rr = R * 0.25
                    draw_star(d, (cx + rr * math.cos(a)) * SS, (top + rr * math.sin(a)) * SS, 16 * s_ * SS, CREAM)
                d.ellipse([(cx - 14 * s_) * SS, (-14 * s_) * SS, (cx + 14 * s_) * SS, (14 * s_) * SS], fill=NAVY)   # the rosette knot
            # a few big outline stars, lower right
            for cx, cy, R in [(0.80, 0.70, 120), (0.90, 0.84, 70), (0.70, 0.86, 46)]:
                draw_star(d, W * cx * SS, H * cy * SS, R * s_ * SS, NAVY)
                draw_star(d, W * cx * SS, H * cy * SS, (R - 7) * s_ * SS, P['bg'])
            img = img.resize((W, H), Image.LANCZOS)
            a = np.asarray(img).astype(np.int16) + rng.integers(-5, 6, (H, W, 1)).astype(np.int16)   # paper
            return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        # denim: twill + noise, a yoke seam with double top-stitching, rivets, embroidered star patches
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        tw = (np.sin((xx + yy) * (2 * math.pi / (5 * max(s_, 0.6)))) * 0.5 + 0.5)
        base = np.zeros((H, W, 3), np.float32) + np.array(P['bg'], np.float32)
        base *= (0.86 + 0.22 * tw[..., None])
        base += rng.normal(0, 6, (H, W, 1)) + np.array([0, 0, 6], np.float32) * rng.random((H, W, 1))
        # fading: lighter worn area at the lower right
        fade = np.exp(-(((xx - W * 0.72) / (W * 0.35)) ** 2 + ((yy - H * 0.75) / (H * 0.45)) ** 2))
        base += fade[..., None] * np.array([30, 40, 60], np.float32)
        img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
        # the yoke seam: a shallow V across the top third
        seam = lambda x: H * 0.30 + abs(x - W * 0.5) / W * H * 0.12
        xs = np.arange(0, W, 2)
        pts = [(x, seam(x)) for x in xs]
        d.line(pts, fill=(18, 26, 48), width=max(2, int(4 * s_)))
        for off in (-12, -24):
            for i in range(0, len(pts) - 6, 8):
                (x0, y0), (x1, y1) = pts[i], pts[i + 5]
                d.line([(x0, y0 + off * s_), (x1, y1 + off * s_)], fill=(226, 150, 64), width=max(2, int(3 * s_)))
        for rx in (0.12, 0.88):   # rivets on the seam
            cx, cy = W * rx, seam(W * rx) - 18 * s_; R = 16 * s_
            d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(150, 92, 40)); d.ellipse([cx - R * 0.7, cy - R * 0.8, cx + R * 0.6, cy + R * 0.5], fill=(206, 140, 70))
            draw_star(d, cx, cy, R * 0.45, (130, 76, 34))
        # embroidered stars: satin stitch = many parallel thread lines clipped to the star
        for cx, cy, R, col in [(0.78, 0.62, 150, CREAM), (0.62, 0.80, 90, (204, 54, 64)), (0.90, 0.86, 70, CREAM)]:
            cx, cy, R = W * cx, H * cy, R * s_
            m = Image.new('L', (W, H), 0); draw_star(ImageDraw.Draw(m), cx, cy, R, 255)
            thr = Image.new('RGB', (W, H), col); td = ImageDraw.Draw(thr)
            for k in range(int(-R * 2), int(R * 2), max(2, int(3 * s_))):
                td.line([(cx + k - R, cy - R), (cx + k + R, cy + R)], fill=tuple(int(c * 0.82) for c in col), width=1)
            img.paste(thr, (0, 0), m)
            pts = [(cx + (R if i % 2 == 0 else R * 0.42) * math.cos(math.radians(-90 + i * 36)), cy + (R if i % 2 == 0 else R * 0.42) * math.sin(math.radians(-90 + i * 36))) for i in range(10)]
            d.line(pts + [pts[0]], fill=tuple(int(c * 0.62) for c in col), width=max(2, int(4 * s_)), joint='curve')   # the split-stitch edge
        a = np.asarray(img)
        return Image.fromarray(cv2.GaussianBlur(a, (0, 0), 0.6))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.americana.{P['key']}.desktop", P['name'], 'Bunting and blue jeans.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(hx(P['bg']), hx(P['text']), hx(P['accent']), 'americana', 'on the road', 'Overpass', 'dots', letter=3, weight='Font.ExtraBold', size=52))

install_widget(HERE, PKG, 'org.kde.americana.highway')
write_env(ROOT, 'Americana', 'americana', VARIANTS, 'independence', 'light=independence dark=denim day=independence night=denim jeans=denim',
          lambda P: P['plasma'], widgets='org.kde.americana.highway@120,110,460,400',
          extra={'WM_FONT': 'Overpass,11,-1,5,800,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
