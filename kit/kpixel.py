"""Pixel-art raster helpers: dithered gradients, bevels, 9-slice raster frames."""
import numpy as np
from kraster import SvgSheet, slice9, B4, bayer_at, rgba, body_mask

def dgrad(img, x0, y0, x1, y1, c_top, c_bot, mask=None, block=2):
    """Bayer-dithered vertical gradient (the 32-bit console's dithering)."""
    H, W = img.shape[:2]
    y, x = np.mgrid[0:H, 0:W]
    t = np.clip((y - y0) / max(1, (y1 - y0 - 1)), 0, 1)
    levels = 6
    v = t * (levels - 1); lo = np.floor(v); fr = v - lo
    step = fr > bayer_at(x, y, block)
    k = np.clip(lo + step, 0, levels - 1) / (levels - 1)
    region = (x >= x0) & (x < x1) & (y >= y0) & (y < y1)
    if mask is not None: region &= mask
    for i in range(levels):
        kk = i / (levels - 1)
        col = tuple(int(c_top[j] * (1 - kk) + c_bot[j] * kk) for j in range(3))
        img[region & (np.abs(k - kk) < 1e-6)] = rgba(col)

def bevel(img, mask, P, sunken=False, outline=True, width=1):
    """Outline + 1..n px bevel (light top-left, dark bottom-right), following the mask's edges."""
    H, W = mask.shape
    pad = np.pad(mask, 1)
    y, x = np.mgrid[0:H, 0:W]
    def shift(dy, dx): return pad[1 + dy:1 + dy + H, 1 + dx:1 + dx + W]
    edge = mask & ~(shift(-1, 0) & shift(1, 0) & shift(0, -1) & shift(0, 1))
    inner = mask.copy()
    if outline:
        img[edge] = rgba(P['outline']); inner = mask & ~edge
    hi, lo = (P['lo'], P['hi']) if sunken else (P['hi'], P['lo'])
    for _ in range(width):
        p2 = np.pad(inner, 1)
        up = ~p2[0:H, 1:W + 1]; lf = ~p2[1:H + 1, 0:W]; dn = ~p2[2:H + 2, 1:W + 1]; rt = ~p2[1:H + 1, 2:W + 2]
        img[inner & (up | lf)] = rgba(hi)
        img[inner & (dn | rt) & ~(up | lf)] = rgba(lo)
        inner = inner & ~(up | lf | dn | rt)
    return inner

def frame_raster(L, T, R, B, C=8, paint=None):
    W, H = L + C + R, T + C + B
    img = np.zeros((H, W, 4), np.uint8)
    paint(img, W, H)
    return slice9(img, L, T, R, B, C)

def add_frame(sheet, prefix, pieces, margins):
    sheet.add_frame(prefix, pieces)
    sheet.margins(prefix, *margins)



def banded(img, x0, y0, x1, y1, c_top, c_bot, bands=8, mask=None):
    """16-bit style banded vertical gradient (no dithering)."""
    H, W = img.shape[:2]
    y, x = np.mgrid[0:H, 0:W]
    t = np.clip((y - y0) / max(1, (y1 - y0)), 0, 0.9999)
    k = np.floor(t * bands) / max(1, bands - 1)
    region = (x >= x0) & (x < x1) & (y >= y0) & (y < y1)
    if mask is not None: region &= mask
    for i in range(bands):
        kk = i / max(1, bands - 1)
        col = tuple(int(c_top[j] * (1 - kk) + c_bot[j] * kk) for j in range(3))
        img[region & (np.abs(k - kk) < 1e-6)] = rgba(col)

def stair_mask(H, W, x0, y0, x1, y1, r=3):
    """Rounded-pixel rectangle (staircase corners)."""
    y, x = np.mgrid[0:H, 0:W]
    m = (x >= x0) & (x < x1) & (y >= y0) & (y < y1)
    for dx, dy in [(0, 0)]:
        pass
    cut = {3: [(0, 2), (1, 1), (2, 0)], 2: [(0, 1), (1, 0)], 4: [(0, 3), (1, 1), (3, 0)]}.get(r, [])
    for (i, n) in cut:   # row i from the edge: drop n+1 pixels
        for (cx, cy, sx, sy) in [(x0, y0, 1, 1), (x1 - 1, y0, -1, 1), (x0, y1 - 1, 1, -1), (x1 - 1, y1 - 1, -1, -1)]:
            yy = cy + sy * i
            for j in range(n + 1):
                xx = cx + sx * j
                if 0 <= yy < H and 0 <= xx < W: m[yy, xx] = False
    return m
