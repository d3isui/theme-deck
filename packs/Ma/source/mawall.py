import sys, os, numpy as np, cairocffi as cairo
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapal import *

def f(c): return tuple(v/255 for v in c)

def capsule(ctx, x, y, w, h):
    r = h/2
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -np.pi/2, np.pi/2)
    ctx.arc(x+r, y+r, r, np.pi/2, 3*np.pi/2)
    ctx.close_path()

def make(P, W, H, seed=3):
    s = H/1440
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *f(P['wall_top'])); g.add_color_stop_rgb(1, *f(P['wall_bot']))
    ctx.set_source(g); ctx.paint()

    import cv2
    def layer(bands, sigma):
        ls = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        lc = cairo.Context(ls)
        for (x, y, w, h, col, a) in bands:
            x, y, w, h = x*W, y*H, w*W, h*s
            capsule(lc, x, y, w, h); lc.set_source_rgba(*f(col), a); lc.fill()
        arr = np.frombuffer(ls.get_data(), np.uint8).reshape(H, W, 4).copy()
        k = int(sigma*s*3)*2+1
        return cv2.GaussianBlur(arr, (k, k), sigma*s)   # premultiplied, so blur is correct
    def over(base, lay):
        a = lay[:, :, 3:4].astype(np.float32)/255
        return (lay[:, :, :3].astype(np.float32) + base*(1-a))
    base = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].astype(np.float32)
    far = layer([(-0.04, 0.150, 0.30, 62, P['mist'], 0.9),
                 (0.50, 0.300, 0.36, 50, P['mist'], 0.9),
                 (0.03, 0.700, 0.50, 84, P['mist'], 0.9)], 10)
    base = over(base, far)
    sl = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); sc = cairo.Context(sl)
    cx, cy, r = 0.705*W, 0.445*H, 62*s
    sc.arc(cx, cy, r, 0, 2*np.pi); sc.set_source_rgb(*f(P['sun'])); sc.fill()
    sc.set_line_width(1.0*s); sc.set_source_rgba(*f(P['mist2']), 0.9)
    sc.move_to(0.0, int(0.655*H)+0.5); sc.line_to(0.46*W, int(0.655*H)+0.5); sc.stroke()
    base = over(base, np.frombuffer(sl.get_data(), np.uint8).reshape(H, W, 4))
    near = layer([(0.60, 0.468, 0.32, 38, P['mist2'], 0.93),
                  (0.70, 0.752, 0.36, 58, P['mist2'], 0.85),
                  (0.17, 0.785, 0.22, 28, P['mist2'], 0.8)], 4)
    base = over(base, near)
    out = np.zeros((H, W, 4), np.uint8); out[:, :, :3] = np.clip(base, 0, 255)
    buf = out
    img = buf[:, :, [2, 1, 0]].astype(np.int16)
    rng = np.random.default_rng(seed)
    noise = rng.normal(0, 1.4, (H, W, 1)).astype(np.int16)  # paper grain, also kills banding
    img = np.clip(img + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(img)

if __name__ == '__main__':
    for P in (SUMI, WASHI):
        im = make(P, 3440, 1440)
        im.save(f'./wall_{P["name"]}.png')
        im.resize((1720, 720), Image.LANCZOS).save(f'./wall_{P["name"]}_half.png')
