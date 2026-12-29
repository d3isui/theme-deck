import sys, os, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from palette import *

def bayer(n):
    m = np.array([[0]])
    while m.shape[0] < n:
        m = np.block([[4*m, 4*m+2],[4*m+3, 4*m+1]])
    return (m + 0.5) / m.size

def dither(density, B, ox=0, oy=0):
    h, w = density.shape
    n = B.shape[0]
    t = np.roll(np.roll(B, oy, 0), ox, 1)
    T = np.tile(t, (h//n+1, w//n+1))[:h, :w]
    return density > T

def make(W, H, scale=2, seed=7):
    rng = np.random.default_rng(seed)
    w, h = W//scale, H//scale
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    B8 = bayer(8); B4 = bayer(4)

    # --- background: 3-tone vertical dither gradient, glow toward horizon
    horizon = h*0.70
    g = np.clip(y/horizon, 0, 1)**1.6           # 0 top .. 1 horizon
    tones = [INK0, INK, INK2]
    v = g*2.0
    idx = np.floor(v).astype(int); frac = v-idx
    idx = np.clip(idx, 0, 1)
    step = dither(frac, B8)
    level = np.clip(idx + step, 0, 2)
    img = np.zeros((h, w, 3), np.uint8)
    for i, c in enumerate(tones):
        img[level == i] = c

    # --- sun: yellow top -> pink bottom, two misregistered ink layers
    cx, cy, r = w*0.68, h*0.47, h*0.36
    d = np.hypot(x-cx, y-cy)
    t = np.clip((y-(cy-r))/(2*r), 0, 1)         # 0 top of sun .. 1 bottom
    yellow_d = np.where(d < r, np.clip(1.15-1.25*t, 0, 1), 0)
    # pink layer offset (misregistration) by (+3,+2)
    d2 = np.hypot(x-(cx+3), y-(cy+2))
    t2 = np.clip((y-(cy+2-r))/(2*r), 0, 1)
    pink_d = np.where(d2 < r, np.clip(1.35*t2-0.05, 0, 1), 0)
    # halo rings around the sun (sparse pink dither)
    ring = np.exp(-((d-r*1.18)/(r*0.05))**2)*0.35 + np.exp(-((d-r*1.42)/(r*0.035))**2)*0.18
    pink_d = np.maximum(pink_d, np.where(d >= r, ring, 0))

    # --- ridges (back: pink+teal overprint, mid: teal), then water
    def ridge(base, amp, f1, f2, ph):
        return base + amp*(np.sin(x/w*np.pi*f1+ph)*0.6 + np.sin(x/w*np.pi*f2+ph*1.7)*0.3
                           + np.sin(x/w*np.pi*f2*2.3+ph*0.4)*0.1)
    teal_d = np.zeros((h, w), np.float32)
    knock = np.zeros((h, w), bool)
    back = ridge(h*0.60, h*0.09, 3.1, 7.3, 0.4)
    mid  = ridge(h*0.71, h*0.05, 2.3, 9.1, 2.1)
    water = h*0.80
    rim = np.zeros((h, w), bool)
    for top, kind in [(back, 'back'), (mid, 'mid')]:
        below = y >= top
        depth = y-top
        teal_d = np.where(below, 0, teal_d); pink_d = np.where(below, 0, pink_d)
        yellow_d = np.where(below, 0, yellow_d)
        knock |= below
        fade = np.clip(1.0 - depth/(h*0.13), 0, 1)**1.2
        if kind == 'back':
            pink_d = np.where(below, fade*0.85, pink_d)
            teal_d = np.where(below, np.clip(fade*1.1-0.15, 0, 1)*0.7, teal_d)
        else:
            teal_d = np.where(below, fade, teal_d)
            rim |= (y >= top-3) & (y < top-1)   # misregistered pink ghost above crest
    # water: knock out everything, draw reflection dashes
    wb = y >= water
    teal_d[wb] = 0; pink_d[wb] = 0; yellow_d[wb] = 0; knock |= wb
    wd = (y-water)/(h-water)                        # 0..1 down the water
    row = (y.astype(int) - int(water)) % 3 == 0
    half = r*(0.95 - 0.55*wd)                       # reflection narrows toward viewer
    jitter = np.sin(y*1.7)*6 + np.sin(y*0.37)*10
    inref = np.abs(x-cx-jitter) < half
    rowph = rng.random(h)[:, None]*50
    rowfq = (0.06 + rng.random(h)*0.08)[:, None]
    dash = np.sin(x*rowfq + rowph)*0.5+0.5 + (rng.random((h, 1))-0.5)*0.4
    refl = wb & row & inref & (dash > 0.25)
    yellow_d = np.where(refl, np.clip(1.0-wd*2.2, 0, 1), yellow_d)
    pink_d = np.where(refl, np.clip(0.35+wd*1.5, 0, 1), pink_d)
    seg = np.sin(x*rowfq*0.7 + rowph*1.3)
    ripple = wb & row & ~inref & (seg > 0.80) & (rng.random((h, 1)) < 0.55)
    teal_d = np.where(ripple, 0.5 - 0.25*(1-wd), teal_d)
    stars = (y < h*0.5) & (np.hypot(x-cx, y-cy) > r*1.5) & (rng.random((h, w)) < 0.0016)
    bigstars = (y < h*0.45) & (np.hypot(x-cx, y-cy) > r*1.5) & (rng.random((h, w)) < 0.00012)

    # --- riso grain: random ink dropout
    drop = rng.random((h, w))
    Y = dither(yellow_d*(0.92+0.08*drop), B8, 0, 0) & (drop > 0.015)
    P = dither(pink_d, B8, 3, 5) & (drop > 0.02)
    T = dither(teal_d, B8, 6, 2) & (drop < 0.985)

    # paint ink knockout first for ridge areas
    base = img.copy()
    base[knock] = INK0
    # faint background dither inside ridges for texture
    tex = knock & dither(np.full((h, w), 0.06, np.float32), B4, 1, 1)
    base[tex] = INK
    img = base

    combos = {
        (1,0,0): YELLOW, (0,1,0): PINK, (0,0,1): TEAL,
        (1,1,0): CORAL, (0,1,1): VIOLET, (1,0,1): MINT, (1,1,1): PLUM,
    }
    for (a, b, c), col in combos.items():
        m = (Y == bool(a)) & (P == bool(b)) & (T == bool(c))
        img[m] = col
    img[rim & dither(np.full((h,w),0.5,np.float32), B4) & ~dither(teal_d, B8, 6, 2)] = PINK
    img[stars] = PAPER
    for dy, dx in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]:
        img[np.roll(np.roll(bigstars, dy, 0), dx, 1)] = YELLOW

    # misprint: tiny registration marks bottom-right
    def mark(px, py, col):
        img[py-4:py+5, px] = col; img[py, px-4:px+5] = col
    mark(w-14, h-14, PINK); mark(w-12, h-13, TEAL)

    out = Image.fromarray(img).resize((W, H), Image.NEAREST)
    return out

if __name__ == '__main__':
    W, H = int(sys.argv[1]), int(sys.argv[2])
    make(W, H).save(sys.argv[3])
