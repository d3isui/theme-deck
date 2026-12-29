"""Vector frame sheets for KSvg/Aurorae.

Only filled shapes (no strokes) so every element stays inside its bounding
rect; quarter circles are cubic Beziers (no arc commands). Colours either come
from Plasma's colour-scheme stylesheet classes (Plasma style follows the
active scheme) or are fixed hex (Aurorae)."""
import re, math
import io, base64
import numpy as np
from PIL import Image

K = 0.5522847498

def _corner_pts(w, h, r, x0=0.0, y0=0.0):
    """Region [x0,w]x[y0,h] with its top-left corner rounded (radius r>0) or cut
    at 45 degrees (r<0, cut size -r). Local coords."""
    if r < 0:
        c = -r
        return [('M', x0, y0 + c), ('L', x0 + c, y0), ('L', w, y0), ('L', w, h), ('L', x0, h), ('Z',)]
    if r == 0:
        return [('M', x0, y0), ('L', w, y0), ('L', w, h), ('L', x0, h), ('Z',)]
    return [('M', x0, y0 + r), ('C', x0, y0 + r - K*r, x0 + r - K*r, y0, x0 + r, y0),
            ('L', w, y0), ('L', w, h), ('L', x0, h), ('Z',)]

def _emit(pts, w, h, corner, ox, oy):
    fx = corner in ('tr', 'br'); fy = corner in ('bl', 'br')
    def X(v): return ox + (w - v if fx else v)
    def Y(v): return oy + (h - v if fy else v)
    out = []
    for p in pts:
        if p[0] == 'Z': out.append('Z')
        elif p[0] in 'ML': out.append(f'{p[0]}{X(p[1]):.3f},{Y(p[2]):.3f}')
        else:
            out.append('C' + ' '.join(f'{X(p[i]):.3f},{Y(p[i+1]):.3f}' for i in (1, 3, 5)))
    return ' '.join(out)

class Paint:
    """fill either ('cls', 'Text', opacity) or ('hex', (r,g,b), opacity)."""
    def __init__(self, kind, val, op=1.0):
        self.kind, self.val, self.op = kind, val, op
    def attrs(self):
        if self.kind == 'cls':
            return f'class="ColorScheme-{self.val}" style="fill:currentColor;fill-opacity:{self.op:.3f};stroke:none"'
        c = '#%02x%02x%02x' % tuple(self.val)
        return f'style="fill:{c};fill-opacity:{self.op:.3f};stroke:none"'

def cls(name, op=1.0): return Paint('cls', name, op)
def hexp(rgb, op=1.0): return Paint('hex', rgb, op)

def rect(x, y, w, h, paint):
    return f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" {paint.attrs()}/>'

def path(d, paint, evenodd=False):
    fr = ';fill-rule:evenodd' if evenodd else ''
    a = paint.attrs()
    if fr: a = a[:-1] + fr + '"'
    return f'<path d="{d}" {a}/>'

def corner_fill(ox, oy, w, h, r, corner, paint):
    return path(_emit(_corner_pts(w, h, r), w, h, corner, ox, oy), paint)

def corner_line(ox, oy, w, h, r, corner, paint, t=1.0):
    outer = _emit(_corner_pts(w, h, r), w, h, corner, ox, oy)
    if r < 0:
        ir = -max(-r - t * (2 - 2 ** 0.5), 0.01)
    else:
        ir = max(r - t, 0)
    inner = _emit(_corner_pts(w, h, ir, t, t), w, h, corner, ox, oy)
    return path(outer + ' ' + inner, paint, evenodd=True)

def png_image(x, y, rgba):
    buf = io.BytesIO(); Image.fromarray(rgba).save(buf, 'PNG')
    b = base64.b64encode(buf.getvalue()).decode()
    h, w = rgba.shape[:2]
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" xlink:href="data:image/png;base64,{b}"/>'

def rounded_rect_sdf(H, W, x0, y0, x1, y1, r_top, r_bot):
    """Signed distance (px) from rounded rect; negative inside. Pixel centres."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32) + 0.5
    cx = np.clip(x, x0, x1); cy = np.clip(y, y0, y1)
    d = np.where((x >= x0) & (x <= x1) & (y >= y0) & (y <= y1),
                 -np.minimum.reduce([x - x0, x1 - x, y - y0, y1 - y]),
                 np.hypot(x - cx, y - cy))
    for (ccx, ccy, r, sx, sy) in [(x0 + r_top, y0 + r_top, r_top, -1, -1), (x1 - r_top, y0 + r_top, r_top, 1, -1),
                                  (x0 + r_bot, y1 - r_bot, r_bot, -1, 1), (x1 - r_bot, y1 - r_bot, r_bot, 1, 1)]:
        if r <= 0: continue
        m = ((x - ccx) * sx > 0) & ((y - ccy) * sy > 0)
        dd = np.hypot(x - ccx, y - ccy) - r
        d = np.where(m, dd, d)
    return d

def shadow_alpha(sdf, spread, a0, body=None):
    """sdf: the (offset) shadow shape; body: the element itself (defaults to the shadow shape).
    Nothing is drawn under the body: translucent windows/popups must not show their own shadow."""
    t = np.clip(sdf / spread, 0, 1)
    a = np.where(sdf <= 0, a0, a0 * (1 - t) ** 2.2)
    return np.where((sdf if body is None else body) <= -0.5, 0.0, a)

_RECT = re.compile(r'^<rect x="([-\d.]+)" y="([-\d.]+)" width="([-\d.]+)" height="([-\d.]+)"(.*)$', re.S)
def clip_rect(item, x, y, w, h):
    """trim a plain <rect> to the element's box (other shapes are checked by kit/svgaudit.py)"""
    m = _RECT.match(item.strip()) if isinstance(item, str) else None
    if not m: return item
    rx, ry, rw, rh = (float(v) for v in m.group(1, 2, 3, 4))
    x0, y0, x1, y1 = max(rx, x), max(ry, y), min(rx + rw, x + w), min(ry + rh, y + h)
    if x1 <= x0 or y1 <= y0: return ''
    return f'<rect x="{x0:.3f}" y="{y0:.3f}" width="{x1 - x0:.3f}" height="{y1 - y0:.3f}"' + m.group(5)

_SVGNS = '{http://www.w3.org/2000/svg}'
def _poly_clip(poly, x0, y0, x1, y1):
    """Sutherland-Hodgman against an axis-aligned box"""
    def cut(pts, inside, inter):
        out = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            if inside(b):
                if not inside(a): out.append(inter(a, b))
                out.append(b)
            elif inside(a): out.append(inter(a, b))
        return out
    ix = lambda c: (lambda a, b: (c, a[1] + (b[1] - a[1]) * (c - a[0]) / ((b[0] - a[0]) or 1e-9)))
    iy = lambda c: (lambda a, b: (a[0] + (b[0] - a[0]) * (c - a[1]) / ((b[1] - a[1]) or 1e-9), c))
    for inside, inter in ((lambda q: q[0] >= x0, ix(x0)), (lambda q: q[0] <= x1, ix(x1)), (lambda q: q[1] >= y0, iy(y0)), (lambda q: q[1] <= y1, iy(y1))):
        poly = cut(poly, inside, inter)
        if not poly: return []
    return poly
def _seg_clip(a, b, x0, y0, x1, y1):
    """Liang-Barsky: the part of segment ab inside the box, or None"""
    dx, dy = b[0] - a[0], b[1] - a[1]; t0, t1 = 0.0, 1.0
    for p_, q_ in ((-dx, a[0] - x0), (dx, x1 - a[0]), (-dy, a[1] - y0), (dy, y1 - a[1])):
        if p_ == 0:
            if q_ < 0: return None
        else:
            t = q_ / p_
            if p_ < 0: t0 = max(t0, t)
            else: t1 = min(t1, t)
    if t0 > t1: return None
    return (a[0] + t0 * dx, a[1] + t0 * dy), (a[0] + t1 * dx, a[1] + t1 * dy)
def _subpaths(el):
    """an SVG shape element as a list of (points, closed)"""
    import svgelements as se
    tag = el.tag.replace(_SVGNS, ''); a = el.attrib; f = lambda k: float(a.get(k, 0))
    if tag in ('circle', 'ellipse'):
        rx, ry = (f('r'), f('r')) if tag == 'circle' else (f('rx'), f('ry'))
        return [([(f('cx') + rx * math.cos(2 * math.pi * i / 48), f('cy') + ry * math.sin(2 * math.pi * i / 48)) for i in range(48)], True)]
    if tag == 'polygon':
        v = [float(t) for t in re.split(r'[ ,]+', a['points'].strip())]
        return [(list(zip(v[0::2], v[1::2])), True)]
    if tag != 'path': return None
    subs, cur, closed = [], [], False
    for seg in se.Path(a['d']):
        if isinstance(seg, se.Move):
            if cur: subs.append((cur, closed))
            cur, closed = [(seg.end.x, seg.end.y)], False
        elif isinstance(seg, se.Close):
            closed = True
        elif isinstance(seg, se.Line):
            cur.append((seg.end.x, seg.end.y))
        else:
            cur += [(pt.x, pt.y) for pt in (seg.point(i / 10) for i in range(1, 11))]
    if cur: subs.append((cur, closed))
    return subs
def clip_shape(item, x, y, w, h, tol=0.25):
    """Keep any drawing inside its element's box: rects are trimmed; other shapes that spill out are
    flattened and clipped (filled shapes as polygons, stroked lines as segments). QtSvg can't clip-path."""
    if not isinstance(item, str) or not item.lstrip().startswith(('<rect', '<path', '<circle', '<ellipse', '<polygon')): return item
    if item.lstrip().startswith('<rect') and 'transform=' not in item: return clip_rect(item, x, y, w, h)
    import xml.etree.ElementTree as ET
    try: el = ET.fromstring(item.strip().replace('<', '<', 1))
    except ET.ParseError: return item
    tf = el.attrib.get('transform')
    if tf:
        m = re.fullmatch(r'\s*rotate\(([-\d.]+)[ ,]+([-\d.]+)[ ,]+([-\d.]+)\)\s*', tf)
        if not (m and el.tag.endswith('rect')): return item
        a_, cx, cy = (float(v) for v in m.groups()); ca, sa = math.cos(math.radians(a_)), math.sin(math.radians(a_))
        rx, ry, rw, rh = (float(el.attrib[k]) for k in ('x', 'y', 'width', 'height'))
        pts = [((px - cx) * ca - (py - cy) * sa + cx, (px - cx) * sa + (py - cy) * ca + cy)
               for px, py in ((rx, ry), (rx + rw, ry), (rx + rw, ry + rh), (rx, ry + rh))]
        el = ET.fromstring('<polygon points="' + ' '.join(f'{px:.3f},{py:.3f}' for px, py in pts) + '" ' +
                           ' '.join(f'{k}="{v}"' for k, v in el.attrib.items() if k not in ('x', 'y', 'width', 'height', 'transform', 'rx', 'ry')) + '/>')
    subs = _subpaths(el)
    if not subs: return item
    st = el.attrib.get('style', '')
    m = re.search(r'stroke-width:([\d.]+)', st)
    stroked = 'fill:none' in st and 'stroke:' in st and 'stroke:none' not in st
    sw = (float(m.group(1)) if m else 1.0) if ('stroke:' in st and 'stroke:none' not in st) else 0.0
    pts = [q for sp, _ in subs for q in sp]
    bx0, by0, bx1, by1 = min(p[0] for p in pts) - sw / 2, min(p[1] for p in pts) - sw / 2, max(p[0] for p in pts) + sw / 2, max(p[1] for p in pts) + sw / 2
    if bx0 >= x - tol and by0 >= y - tol and bx1 <= x + w + tol and by1 <= y + h + tol: return item
    keep = {k: v for k, v in el.attrib.items() if k not in ('d', 'cx', 'cy', 'r', 'rx', 'ry', 'points')}
    attrs = ' '.join(f'{k}="{v}"' for k, v in keep.items())
    d = []
    if stroked:
        e = sw / 2; X0, Y0, X1, Y1 = x + e, y + e, x + w - e, y + h - e
        for sp, closed in subs:
            seq = sp + ([sp[0]] if closed else [])
            for a_, b_ in zip(seq, seq[1:]):
                c = _seg_clip(a_, b_, X0, Y0, X1, Y1)
                if c: d.append(f'M{c[0][0]:.2f},{c[0][1]:.2f} L{c[1][0]:.2f},{c[1][1]:.2f}')
    else:
        if sw: return ''   # filled + stroked and spilling: rare; drop rather than distort the frame
        for sp, closed in subs:
            q = _poly_clip(sp, x, y, x + w, y + h)
            if len(q) >= 3: d.append('M' + ' L'.join(f'{a_:.2f},{b_:.2f}' for a_, b_ in q) + ' Z')
    return f'<path d="{" ".join(d)}" {attrs}/>' if d else ''

class Sheet:
    def __init__(self, plasma_style=None):
        self.items = []; self.x = 0; self.y = 0; self.rowh = 0; self.maxw = 0
        self.style = plasma_style

    def _place(self, w, h):
        if self.x + w > 600:
            self.newrow()
        p = (self.x, self.y); self.x += w + 6
        self.rowh = max(self.rowh, h); self.maxw = max(self.maxw, self.x)
        return p

    def newrow(self):
        if self.x:
            self.x = 0; self.y += self.rowh + 6; self.rowh = 0

    def add(self, eid, w, h, draw=None):
        x, y = self._place(w, h)
        body = draw(x, y) if draw else []
        body = [clip_shape(b, x, y, w, h) for b in body]   # anything spilling outside an element makes Plasma stretch it
        self.items.append(f'<g id="{eid}">\n<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:#000000;fill-opacity:0;stroke:none"/>\n' + '\n'.join(body) + '\n</g>')

    def hint(self, eid, w, h):
        x, y = self._place(w, h)
        self.items.append(f'<rect id="{eid}" x="{x}" y="{y}" width="{w}" height="{h}" style="fill:#ff00ff;fill-opacity:0;stroke:none"/>')

    def margins(self, prefix, l, t, r, b):
        pre = f'{prefix}-' if prefix else ''
        self.hint(pre + 'hint-left-margin', l, 1); self.hint(pre + 'hint-top-margin', 1, t)
        self.hint(pre + 'hint-right-margin', r, 1); self.hint(pre + 'hint-bottom-margin', 1, b)
        self.newrow()

    def svg(self):
        W = max(self.maxw, 8); H = self.y + self.rowh + 6
        style = ''
        if self.style:
            style = '<style type="text/css" id="current-color-scheme">\n' + '\n'.join(
                f'.ColorScheme-{k} {{ color:{v}; }}' for k, v in self.style.items()) + '\n</style>\n'
        return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" '
                f'xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
                + style + '\n'.join(self.items) + '\n</svg>\n')

NAMES = ['topleft', 'top', 'topright', 'left', 'center', 'right', 'bottomleft', 'bottom', 'bottomright']

def frame(sheet, prefix, L, T, R, B, C=8, *, fill, line=None, radius=(0, 0, 0, 0),
          shadow_img=None, extra=None, line_sides='ltrb', lw=1):
    """radius = (tl, tr, bl, br). shadow_img: full mini raster (T+C+B, L+C+R, 4) drawn first.
    extra(name, x, y, w, h) -> list of svg strings drawn last."""
    pre = f'{prefix}-' if prefix else ''
    rtl, rtr, rbl, rbr = radius
    geo = {'topleft': (0, 0, L, T), 'top': (L, 0, C, T), 'topright': (L + C, 0, R, T),
           'left': (0, T, L, C), 'center': (L, T, C, C), 'right': (L + C, T, R, C),
           'bottomleft': (0, T + C, L, B), 'bottom': (L, T + C, C, B), 'bottomright': (L + C, T + C, R, B)}
    for n in NAMES:
        mx, my, w, h = geo[n]
        def draw(x, y, n=n, mx=mx, my=my, w=w, h=h):
            out = []
            if shadow_img is not None:
                out.append(png_image(x, y, np.ascontiguousarray(shadow_img[my:my + h, mx:mx + w])))
            if fill is not None and w > 0 and h > 0:
                if n in ('topleft', 'topright', 'bottomleft', 'bottomright'):
                    c = {'topleft': 'tl', 'topright': 'tr', 'bottomleft': 'bl', 'bottomright': 'br'}[n]
                    r = {'tl': rtl, 'tr': rtr, 'bl': rbl, 'br': rbr}[c]
                    out.append(corner_fill(x, y, w, h, r, c, fill))
                    if line is not None:
                        out.append(corner_line(x, y, w, h, r, c, line, lw))
                else:
                    out.append(rect(x, y, w, h, fill))
                    if line is not None:
                        if n == 'top' and 't' in line_sides: out.append(rect(x, y, w, lw, line))
                        if n == 'bottom' and 'b' in line_sides: out.append(rect(x, y + h - lw, w, lw, line))
                        if n == 'left' and 'l' in line_sides: out.append(rect(x, y, lw, h, line))
                        if n == 'right' and 'r' in line_sides: out.append(rect(x + w - lw, y, lw, h, line))
            if extra:
                out += extra(n, x, y, w, h)
            return out
        sheet.add(pre + n, w, h, draw)
    sheet.newrow()

def shadow_frame(sheet, prefix, spread, r, a0, rgb=(0, 0, 0), dy=0, C=8):
    """Plasma 'shadow-' elements: tiles sized spread+r; hint margins = outside extent."""
    S = spread
    L = T = R = B = S + r
    H, W = T + C + B, L + C + R
    # the element sits at (S, S - dy)..(W - S, H - S - dy) in tile space (see the margins below);
    # its shadow is the same shape moved down by dy
    sdf = rounded_rect_sdf(H, W, S, S, W - S, H - S, r, r)
    body = rounded_rect_sdf(H, W, S, S - dy, W - S, H - S - dy, r, r)
    a = shadow_alpha(sdf, S, a0, body)
    img = np.zeros((H, W, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = rgb
    img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    frame(sheet, prefix, L, T, R, B, C, fill=None, shadow_img=img)
    sheet.margins(prefix, S, S - dy, S, S + dy)


def hard_shadow_frame(sheet, prefix, off, r, rgb, a0=1.0, C=8):
    """neo-brutalist shadow: the element's own shape, solid, moved off px right and down, no blur"""
    S = off + 2
    L = T = R = B = S + r
    H, W = T + C + B, L + C + R
    sdf = rounded_rect_sdf(H, W, S, S, W - S, H - S, r, r)
    body = rounded_rect_sdf(H, W, S - off, S - off, W - S - off, H - S - off, r, r)
    a = np.clip(0.5 - sdf, 0, 1) * a0
    a = np.where(body <= -0.5, 0.0, a)
    img = np.zeros((H, W, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = rgb
    img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    frame(sheet, prefix, L, T, R, B, C, fill=None, shadow_img=img)
    sheet.margins(prefix, S - off, S - off, S + off, S + off)


def poly_body(H, W, x0, y0, x1, y1, cuts):
    """cuts = (tl, tr, bl, br) chamfer sizes (0 = square). Returns polygon points."""
    tl, tr, bl, br = cuts
    return [(x0 + tl, y0), (x1 - tr, y0), (x1, y0 + tr), (x1, y1 - br), (x1 - br, y1),
            (x0 + bl, y1), (x0, y1 - bl), (x0, y0 + tl)]

def glow_raster(H, W, pts, spread, a0, rgb, ss=4):
    import cv2
    m = np.zeros((H * ss, W * ss), np.uint8)
    cv2.fillPoly(m, [np.round(np.array(pts) * ss).astype(np.int32)], 255)
    inside = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA) > 127
    dist = cv2.distanceTransform((~inside).astype(np.uint8), cv2.DIST_L2, 5)
    a = np.where(inside, a0, a0 * np.exp(-3.2 * dist / spread) * np.clip(1 - dist / spread, 0, 1))
    img = np.zeros((H, W, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = rgb
    img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    return img

def glow_frame(sheet, prefix, spread, cut, a0, rgb, C=8):
    """Plasma 'shadow-' elements used as a neon glow. cut = (tl,tr,bl,br) chamfers."""
    S = spread
    k = max(cut) + 2
    L = T = R = B = S + k
    H, W = T + C + B, L + C + R
    img = glow_raster(H, W, poly_body(H, W, S, S, W - S, H - S, cut), S, a0, rgb)
    frame(sheet, prefix, L, T, R, B, C, fill=None, shadow_img=img)
    sheet.margins(prefix, S, S, S, S)

# ---------------------------------------------------------------- gradients
_gid = [0]
class Url(Paint):
    def __init__(self, gid): self.kind, self.val, self.op = 'url', gid, 1.0
    def attrs(self): return f'style="fill:url(#{self.val});stroke:none"'

def grad(x1, y1, x2, y2, stops):
    """Linear gradient in user space. stops: [(offset, (r,g,b), alpha), ...] -> (defs_svg, paint)."""
    _gid[0] += 1
    gid = f'g{_gid[0]}'
    st = ''.join(f'<stop offset="{o:.3f}" style="stop-color:{hx_(c)};stop-opacity:{a:.3f}"/>' for o, c, a in stops)
    return (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1:.2f}" y1="{y1:.2f}" '
            f'x2="{x2:.2f}" y2="{y2:.2f}">{st}</linearGradient></defs>', Url(gid))

def rgrad(cx, cy, r, stops, fx=None, fy=None):
    _gid[0] += 1
    gid = f'g{_gid[0]}'
    st = ''.join(f'<stop offset="{o:.3f}" style="stop-color:{hx_(c)};stop-opacity:{a:.3f}"/>' for o, c, a in stops)
    f = f' fx="{fx:.2f}" fy="{fy:.2f}"' if fx is not None else ''
    return (f'<defs><radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"{f}>'
            f'{st}</radialGradient></defs>', Url(gid))

def hx_(c): return '#%02x%02x%02x' % tuple(c)

def vgrad_rect(x, y, w, h, stops):
    d, p = grad(x, y, x, y + h, stops)
    return [d, rect(x, y, w, h, p)]

def rrect_path(x, y, w, h, rtl, rtr, rbr, rbl):
    """Rounded rectangle path (per-corner radii) using cubic beziers."""
    k = K
    p = [f'M{x + rtl:.3f},{y:.3f}', f'L{x + w - rtr:.3f},{y:.3f}']
    if rtr: p.append(f'C{x + w - rtr + k*rtr:.3f},{y:.3f} {x + w:.3f},{y + rtr - k*rtr:.3f} {x + w:.3f},{y + rtr:.3f}')
    p.append(f'L{x + w:.3f},{y + h - rbr:.3f}')
    if rbr: p.append(f'C{x + w:.3f},{y + h - rbr + k*rbr:.3f} {x + w - rbr + k*rbr:.3f},{y + h:.3f} {x + w - rbr:.3f},{y + h:.3f}')
    p.append(f'L{x + rbl:.3f},{y + h:.3f}')
    if rbl: p.append(f'C{x + rbl - k*rbl:.3f},{y + h:.3f} {x:.3f},{y + h - rbl + k*rbl:.3f} {x:.3f},{y + h - rbl:.3f}')
    p.append(f'L{x:.3f},{y + rtl:.3f}')
    if rtl: p.append(f'C{x:.3f},{y + rtl - k*rtl:.3f} {x + rtl - k*rtl:.3f},{y:.3f} {x + rtl:.3f},{y:.3f}')
    p.append('Z')
    return ' '.join(p)
