"""Vector frame sheets for KSvg/Aurorae.

Only filled shapes (no strokes) so every element stays inside its bounding
rect; quarter circles are cubic Beziers (no arc commands). Colours either come
from Plasma's colour-scheme stylesheet classes (Plasma style follows the
active scheme) or are fixed hex (Aurorae)."""
import io, base64
import numpy as np
from PIL import Image

K = 0.5522847498

def _corner_pts(w, h, r, x0=0.0, y0=0.0):
    """Region [x0,w]x[y0,h] with its top-left corner rounded (radius r). Local coords."""
    if r <= 0:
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
    inner = _emit(_corner_pts(w, h, max(r - t, 0), t, t), w, h, corner, ox, oy)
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

def shadow_alpha(sdf, spread, a0):
    t = np.clip(sdf / spread, 0, 1)
    a = a0 * (1 - t) ** 2.2
    a = np.where(sdf <= 0, a0, a)
    return a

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
          shadow_img=None, extra=None, line_sides='ltrb'):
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
                        out.append(corner_line(x, y, w, h, r, c, line))
                else:
                    out.append(rect(x, y, w, h, fill))
                    if line is not None:
                        if n == 'top' and 't' in line_sides: out.append(rect(x, y, w, 1, line))
                        if n == 'bottom' and 'b' in line_sides: out.append(rect(x, y + h - 1, w, 1, line))
                        if n == 'left' and 'l' in line_sides: out.append(rect(x, y, 1, h, line))
                        if n == 'right' and 'r' in line_sides: out.append(rect(x + w - 1, y, 1, h, line))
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
    sdf = rounded_rect_sdf(H, W, S, S + dy, W - S, H - S + dy, r, r)
    a = shadow_alpha(sdf, S, a0)
    img = np.zeros((H, W, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = rgb
    img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    frame(sheet, prefix, L, T, R, B, C, fill=None, shadow_img=img)
    sheet.margins(prefix, S, S - dy, S, S + dy)
