"""Pixel-raster frame builder -> SVG (rect runs) for KSvg / Aurorae FrameSvg.

QtSvg (SVG Tiny 1.2) has no <pattern>, so every dither pixel is a <rect>,
merged into horizontal runs. Borders tile (KSvg default), so a dither pattern
in a border repeats cleanly as long as the tile length is a multiple of the
pattern period (we keep C = 8)."""
import numpy as np

def bayer(n):
    m = np.array([[0]])
    while m.shape[0] < n:
        m = np.block([[4*m, 4*m+2], [4*m+3, 4*m+1]])
    return (m + 0.5) / m.size

B4 = bayer(4)

def bayer_at(x, y, block=1):
    return B4[(y//block) % 4, (x//block) % 4]

def rgba(c, a=255):
    return (c[0], c[1], c[2], a)

def _erode(mask):
    m = mask.copy()
    m[1:, :] &= mask[:-1, :]; m[:-1, :] &= mask[1:, :]
    m[:, 1:] &= mask[:, :-1]; m[:, :-1] &= mask[:, 1:]
    return m

def body_mask(h, w, x0, y0, x1, y1, chamfer=2, corners='tl tr bl br'):
    y, x = np.mgrid[0:h, 0:w]
    m = (x >= x0) & (x < x1) & (y >= y0) & (y < y1)
    if chamfer:
        cs = corners.split()
        if 'tl' in cs: m &= ~(((x - x0) + (y - y0)) < chamfer)
        if 'tr' in cs: m &= ~(((x1 - 1 - x) + (y - y0)) < chamfer)
        if 'bl' in cs: m &= ~(((x - x0) + (y1 - 1 - y)) < chamfer)
        if 'br' in cs: m &= ~(((x1 - 1 - x) + (y1 - 1 - y)) < chamfer)
    return m

def depth_map(mask, maxd=16, open_sides=''):
    """Ring depth (1 = outermost). Outside the canvas counts as empty, except
    on open sides ('l','t','r','b') where the body is treated as continuing."""
    p = maxd + 1
    big = np.pad(mask, p, constant_values=False)
    H, W = mask.shape
    if 't' in open_sides: big[:p, p:p+W] = mask[0:1, :]
    if 'b' in open_sides: big[p+H:, p:p+W] = mask[H-1:H, :]
    if 'l' in open_sides: big[p:p+H, :p] = mask[:, 0:1]
    if 'r' in open_sides: big[p:p+H, p+W:] = mask[:, W-1:W]
    d = np.zeros(big.shape, int)
    cur = big.copy()
    for i in range(maxd):
        d[cur] += 1
        cur = _erode(cur)
        if not cur.any():
            break
    return d[p:p+H, p:p+W]

def paint_frame(L, T, R, B, C=8, *, fill, rings=(), glow=None, shadow=None,
                band=None, chamfer=2, inset=(0, 0, 0, 0), corners='tl tr bl br', open_sides=''):
    """Return full mini-frame RGBA raster (T+C+B, L+C+R, 4).
    inset = (left, top, right, bottom) transparent padding around body.
    rings = outline colors from outside in.
    glow = (color, width, block): dithered inner fade after the rings.
    shadow = (color, dx, dy, block): checker shadow offset behind body.
    band = (color, start_row, rows, block): dithered top band fading down."""
    W, H = L + C + R, T + C + B
    img = np.zeros((H, W, 4), np.uint8)
    y, x = np.mgrid[0:H, 0:W]
    il, it, ir, ib = inset
    bx0, by0, bx1, by1 = il, it, W - ir, H - ib
    body = body_mask(H, W, bx0, by0, bx1, by1, chamfer, corners)
    if shadow:
        col, dx, dy, blk = shadow
        sh = body_mask(H, W, bx0 + dx, by0 + dy, bx1 + dx, by1 + dy, chamfer, corners)
        chk = ((x // blk + y // blk) % 2 == 0)
        img[sh & chk & ~body] = rgba(col)
    img[body] = rgba(fill)
    d = depth_map(body, open_sides=open_sides)
    for i, col in enumerate(rings):
        img[body & (d == i + 1)] = rgba(col)
    nr = len(rings)
    if glow:
        col, gw, blk = glow
        k = d - nr  # 1.. inside rings
        dens = np.clip(1.0 - (k - 1) / gw, 0, 1)
        on = body & (k >= 1) & (k <= gw) & (dens > bayer_at(x, y, blk))
        img[on] = rgba(col)
    if band:
        col, r0, n, blk = band
        rr = y - r0
        dens = np.clip(1.0 - rr / n, 0, 1)
        on = body & (d > nr) & (rr >= 0) & (rr < n) & (dens > bayer_at(x, y, blk))
        img[on] = rgba(col)
    return img

def slice9(img, L, T, R, B, C=8):
    s = {}
    xs = [(0, L), (L, L + C), (L + C, L + C + R)]
    ys = [(0, T), (T, T + C), (T + C, T + C + B)]
    names = [['topleft', 'top', 'topright'], ['left', 'center', 'right'],
             ['bottomleft', 'bottom', 'bottomright']]
    for j, (y0, y1) in enumerate(ys):
        for i, (x0, x1) in enumerate(xs):
            s[names[j][i]] = img[y0:y1, x0:x1]
    return s

def rot_pieces(p, k):
    """Rotate a 9-slice set by k*90deg CCW (for north/east/west variants of a south design)."""
    full = np.concatenate([np.concatenate([p['topleft'], p['top'], p['topright']], 1),
                           np.concatenate([p['left'], p['center'], p['right']], 1),
                           np.concatenate([p['bottomleft'], p['bottom'], p['bottomright']], 1)], 0)
    return full

class SvgSheet:
    def __init__(self):
        self.items = []   # (id, x, y, raster or ('hint', w, h))
        self.x = 0; self.y = 0; self.rowh = 0; self.maxw = 0

    def _place(self, w, h):
        if self.x + w > 400:
            self.x = 0; self.y += self.rowh + 4; self.rowh = 0
        pos = (self.x, self.y)
        self.x += w + 4; self.rowh = max(self.rowh, h); self.maxw = max(self.maxw, self.x)
        return pos

    def add(self, eid, raster):
        h, w = raster.shape[:2]
        x, y = self._place(w, h)
        self.items.append((eid, x, y, raster))

    def add_frame(self, prefix, pieces):
        for name, r in pieces.items():
            self.add(f'{prefix}-{name}' if prefix else name, r)
        self.newrow()

    def hint(self, eid, w, h):
        x, y = self._place(w, h)
        self.items.append((eid, x, y, ('hint', w, h)))

    def margins(self, prefix, l, t, r, b):
        pre = f'{prefix}-' if prefix else ''
        self.hint(f'{pre}hint-left-margin', l, 1)
        self.hint(f'{pre}hint-top-margin', 1, t)
        self.hint(f'{pre}hint-right-margin', r, 1)
        self.hint(f'{pre}hint-bottom-margin', 1, b)
        self.newrow()

    def newrow(self):
        if self.x:
            self.x = 0; self.y += self.rowh + 4; self.rowh = 0

    def to_svg(self):
        out = []
        for eid, ox, oy, r in self.items:
            if isinstance(r, tuple):
                _, w, h = r
                out.append(f'<rect id="{eid}" x="{ox}" y="{oy}" width="{w}" height="{h}" fill="#ff00ff" fill-opacity="0"/>')
                continue
            h, w = r.shape[:2]
            g = [f'<g id="{eid}">',
                 f'<rect x="{ox}" y="{oy}" width="{w}" height="{h}" fill="#000000" fill-opacity="0"/>']
            for yy in range(h):
                xx = 0
                while xx < w:
                    a = r[yy, xx, 3]
                    if a == 0:
                        xx += 1; continue
                    c = tuple(r[yy, xx])
                    x2 = xx + 1
                    while x2 < w and tuple(r[yy, x2]) == c:
                        x2 += 1
                    fill = '#%02x%02x%02x' % c[:3]
                    op = '' if c[3] == 255 else f' fill-opacity="{c[3]/255:.3f}"'
                    g.append(f'<rect x="{ox+xx}" y="{oy+yy}" width="{x2-xx}" height="1" fill="{fill}"{op}/>')
                    xx = x2
            g.append('</g>')
            out.append('\n'.join(g))
        W = max(self.maxw, 8); H = self.y + self.rowh + 4
        return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
                f'shape-rendering="crispEdges">\n' + '\n'.join(out) + '\n</svg>\n')
