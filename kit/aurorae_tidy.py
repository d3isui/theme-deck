"""Keep the top-left of every title bar clear for the window's own app icon.

Plasma's default left-hand buttons are the window menu (KWin draws the app's icon there) and "on all desktops".
Two things made that corner messy:
  * corner ornaments painted into decoration-*topleft sat exactly where the app icon goes;
  * the secondary buttons (on all desktops, keep above/below, shade, help) reused the theme's main control
    shape, so they read as stray decorations next to the icon.
tidy_theme(dir) removes ornaments that overlap the left button zone (bands, borders and the body fill stay) and
redraws the secondary buttons as quiet glyphs in the title text colour. Safe to run more than once.
    python3 aurorae_tidy.py <share>...      (or --report to only list what would change)"""
import glob, io, os, re, sys
from lxml import etree
import svgelements as SE

SVGNS = 'http://www.w3.org/2000/svg'
SECONDARY = ['alldesktops', 'keepabove', 'keepbelow', 'shade', 'help']
STATES = ['active', 'hover', 'pressed', 'inactive', 'hover-inactive', 'pressed-inactive', 'deactivated', 'deactivated-inactive']
MARK = 'theme-deck-quiet-glyph'

def read_rc(theme_dir):
    rc = [p for p in glob.glob(os.path.join(theme_dir, '*rc'))]
    d = {}
    for line in open(rc[0]):
        if '=' in line:
            k, v = line.strip().split('=', 1); d[k] = v
    return d

def _bbox(el):
    """Bounding box of one SVG element in its parent's coordinates, or None when it has no geometry."""
    tag = etree.QName(el).localname
    if tag in ('image', 'text', 'use', 'style', 'defs', 'title', 'desc', 'clipPath', 'mask', 'linearGradient', 'radialGradient', 'filter'):
        return None
    src = etree.tostring(el).decode()
    doc = SE.SVG.parse(io.StringIO(f'<svg xmlns="{SVGNS}" xmlns:xlink="http://www.w3.org/1999/xlink" width="4000" height="4000">{src}</svg>'),
                       reify=True)
    box = None
    for e in doc.elements():
        if isinstance(e, SE.Shape):
            try: b = e.bbox(with_stroke=True)
            except Exception: b = e.bbox()
            if b is None: continue
            box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    return None if box is None else tuple(float(v) for v in box)

def _frame_rect(g):
    r = g[0] if len(g) else None
    if r is None or etree.QName(r).localname != 'rect': return None
    return tuple(float(r.get(k)) for k in ('x', 'y', 'width', 'height'))

def _zone(rc, maximized, side, fw):
    sfx = 'Maximized' if maximized else ''
    pl = 0 if maximized else int(rc['PaddingLeft']); pt = 0 if maximized else int(rc['PaddingTop'])
    pr = 0 if maximized else int(rc['PaddingRight'])
    tel = int(rc.get('TitleEdgeLeft' + sfx, rc['TitleEdgeLeft'])); tet = int(rc.get('TitleEdgeTop' + sfx, rc['TitleEdgeTop']))
    ter = int(rc.get('TitleEdgeRight' + sfx, rc['TitleEdgeRight']))
    bw, bh, sp = int(rc['ButtonWidth']), int(rc['ButtonHeight']), int(rc['ButtonSpacing'])
    mt = int(rc.get('ButtonMarginTop' + sfx, rc.get('ButtonMarginTop', 0)))
    y0 = pt + tet + mt
    if side == 'left':      # window menu (the app icon) + on all desktops
        x0 = pl + tel; x1 = x0 + 2 * bw + sp
    else:                   # minimize, maximize, close
        x1 = fw - pr - ter; x0 = x1 - 3 * bw - 2 * sp
    return (x0, y0, x1, y0 + bh), pl, pr, pt

def _sigs(tag, x0, y0, x1, y1):
    """Ways a shape can match one the top tile repeats: same top and height, or same baseline and width
    (a treeline or barcode whose pieces differ in height)."""
    return {('t', round(y0 * 2), round((y1 - y0) * 2)), ('b', round(y1 * 2))}   # clipping turns shapes into paths: no tag

def _children(g):
    fr = _frame_rect(g)
    if fr is None: return None, []
    fx, fy, fw, fh = fr
    out = []
    for ch in list(g)[1:]:
        b = _bbox(ch)
        if b is None: continue
        out.append((ch, (b[0] - fx, b[1] - fy, b[2] - fx, b[3] - fy)))
    return fr, out

def _ornaments(g, rc, maximized, side, top_sigs):
    """Children of a corner element that are small ornaments overlapping the title-bar buttons. Kept: the body
    fill and border, bands and rules that run on into the top tiles, pieces of a pattern the top tiles repeat,
    and dithered fills made of many tiny cells."""
    fr, kids = _children(g)
    if fr is None: return []
    fx, fy, fw, fh = fr
    (zx0, zy0, zx1, zy1), pl, pr, pt = _zone(rc, maximized, side, fw)
    bodyw = fw - (pl if side == 'left' else pr); tt = fh - pt
    free = []
    for ch, (x0, y0, x1, y1) in kids:
        w, h = x1 - x0, y1 - y0
        tag = etree.QName(ch).localname
        if w >= 0.9 * bodyw and h >= 0.85 * tt: continue          # body fill / border frame
        runs_on = x1 >= fw - 1.5 if side == 'left' else x0 <= 1.5
        edge = x0 <= pl + 3 if side == 'left' else x1 >= fw - pr - 3     # starts at the frame's outer edge
        if h <= 3.6 and w >= 10 and runs_on: continue              # rules and bands continue into the top tiles
        if w <= 3.6 and h >= 0.6 * tt and edge: continue           # the frame's outer edge line
        if runs_on and edge and (y1 >= fh - 0.5 or y0 <= fh - tt + 1.5): continue   # a frame layer / chamfer
        if _sigs(tag, x0, y0, x1, y1) & top_sigs: continue      # part of the bar's repeating pattern
        if runs_on and any(s[0] == 'span' and s[1] - .6 <= y0 and y1 <= s[2] + .6 for s in top_sigs): continue  # cut by the tile edge
        free.append((ch, (round(x0, 1), round(y0, 1), round(w, 1), round(h, 1))))
    hit = lambda b: min(b[0] + b[2], zx1) - max(b[0], zx0) > min(2, .6 * b[2]) and min(b[1] + b[3], zy1) - max(b[1], zy0) > min(1.5, .6 * b[3])
    out = [(c, b) for c, b in free if hit(b)]
    if len(out) >= 30 and all(max(b[2], b[3]) <= 3.2 for _, b in out):
        return []                                                  # a dithered colour field, not an ornament
    if out:
        # the rest of a removed ornament's set (a row of candies) and loose rules that framed it
        key = lambda b: (round(b[1]), round(b[2]), round(b[3]))
        sib = {key(b) for _, b in out}
        out += [(c, b) for c, b in free if not hit(b) and (key(b) in sib or
                (b[3] <= 3.6 and b[2] >= 10 and min(b[0] + b[2], zx1) - max(b[0], zx0) > 4 and b[1] >= fh - tt - 1))]
    return out

def tidy_decoration(theme_dir, rc, report=False):
    path = os.path.join(theme_dir, 'decoration.svg')
    tree = etree.parse(path, etree.XMLParser(remove_blank_text=False, huge_tree=True))
    groups = {g.get('id'): g for g in tree.getroot().iter('{%s}g' % SVGNS) if g.get('id')}
    found = {}
    for gid, g in groups.items():
        m = re.fullmatch(r'(decoration(?:-maximized)?(?:-inactive)?)-top(left|right)', gid or '')
        if not m: continue
        top = groups.get(m.group(1) + '-top')
        sigs = set()
        if top is not None:
            tfr, tk = _children(top)
            tt = tfr[3] - (0 if '-maximized' in gid else int(rc['PaddingTop'])) if tfr else 0
            for c, b in tk:
                tag, h = etree.QName(c).localname, b[3] - b[1]
                sigs.add(('t', round(b[1] * 2), round(h * 2)))
                if 3.6 < h < 0.6 * tt: sigs.add(('b', round(b[3] * 2)))   # a silhouette the bar repeats
                if h < 0.6 * tt: sigs.add(('span', b[1], b[3]))
        orn = _ornaments(g, rc, '-maximized' in gid, m.group(2), sigs)
        if orn: found[gid] = [b for _, b in orn]
        if not report:
            for ch, _ in orn:
                tail = ch.tail; prev = ch.getprevious()
                if prev is not None: prev.tail = (prev.tail or '') if tail is None else tail
                g.remove(ch)
    if found and not report:
        tree.write(path, xml_declaration=True, encoding='UTF-8')
    return found

def _rgb(s):
    p = [int(v) for v in s.split(',')]
    return '#%02x%02x%02x' % tuple(p[:3])

def _glyph(kind, w, h, col, op, filled):
    """A small, quiet glyph centred in a w x h button; 1.6 px round strokes."""
    cx, cy = w / 2, h / 2; s = min(w, h) / 24.0
    st = f'fill:none;stroke:{col};stroke-opacity:{op:.2f};stroke-width:{1.6 * s:.2f};stroke-linecap:round;stroke-linejoin:round'
    fl = f'fill:{col};fill-opacity:{op:.2f};stroke:none'
    def P(d): return f'<path d="{d}" style="{st}"/>'
    def X(v): return f'{cx + v * s:.2f}'
    def Y(v): return f'{cy + v * s:.2f}'
    if kind == 'alldesktops':      # a pin: on every desktop
        r = 3.2 * s
        g = f'<circle cx="{X(0)}" cy="{Y(-1.2)}" r="{r:.2f}" style="{fl if filled else st}"/>'
        return g + P(f'M{X(0)},{Y(2)} L{X(0)},{Y(5)}')
    if kind == 'keepabove':
        return P(f'M{X(-4)},{Y(-4.5)} L{X(4)},{Y(-4.5)}') + P(f'M{X(-4)},{Y(3)} L{X(0)},{Y(-1)} L{X(4)},{Y(3)}') + \
               (f'<rect x="{X(-4)}" y="{Y(-5.3)}" width="{8 * s:.2f}" height="{1.6 * s:.2f}" style="{fl}"/>' if filled else '')
    if kind == 'keepbelow':
        return P(f'M{X(-4)},{Y(4.5)} L{X(4)},{Y(4.5)}') + P(f'M{X(-4)},{Y(-3)} L{X(0)},{Y(1)} L{X(4)},{Y(-3)}') + \
               (f'<rect x="{X(-4)}" y="{Y(3.7)}" width="{8 * s:.2f}" height="{1.6 * s:.2f}" style="{fl}"/>' if filled else '')
    if kind == 'shade':
        return P(f'M{X(-4.5)},{Y(-3.5)} L{X(4.5)},{Y(-3.5)}') + P(f'M{X(-3.5)},{Y(3)} L{X(0)},{Y(-0.5)} L{X(3.5)},{Y(3)}')
    if kind == 'help':
        return P(f'M{X(-2.8)},{Y(-2.6)} C{X(-2.8)},{Y(-6.2)} {X(2.8)},{Y(-6.2)} {X(2.8)},{Y(-2.6)} '
                 f'C{X(2.8)},{Y(-0.6)} {X(0)},{Y(-0.4)} {X(0)},{Y(1.8)}') + \
               f'<circle cx="{X(0)}" cy="{Y(4.6)}" r="{1.05 * s:.2f}" style="{fl}"/>'
    return ''

def quiet_buttons(theme_dir, rc):
    act, ina = _rgb(rc.get('ActiveTextColor', '200,200,200')), _rgb(rc.get('InactiveTextColor', '140,140,140'))
    bw, bh = int(rc['ButtonWidth']), int(rc['ButtonHeight'])
    n = 0
    for kind in SECONDARY:
        p = os.path.join(theme_dir, f'{kind}.svg')
        if not os.path.exists(p): continue
        if MARK in open(p).read(): n += 1; continue
        parts = []
        for i, st in enumerate(STATES):
            ox = i * (bw + 6)
            inactive = 'inactive' in st
            col = ina if inactive else act
            op = {'active': .62, 'hover': .95, 'pressed': 1.0, 'inactive': .45, 'hover-inactive': .8,
                  'pressed-inactive': .9, 'deactivated': .25, 'deactivated-inactive': .2}[st]
            back = {'hover': .14, 'pressed': .24, 'hover-inactive': .10, 'pressed-inactive': .18}.get(st)
            r = min(bw, bh) * 0.28
            bg = (f'<rect x="1" y="1" width="{bw - 2}" height="{bh - 2}" rx="{r:.1f}" style="fill:{col};fill-opacity:{back};stroke:none"/>'
                  if back else '')
            inner = bg + _glyph(kind, bw, bh, col, op, filled=st.startswith('pressed'))
            parts.append(f'<g id="{st}-center"><rect x="{ox}" y="0" width="{bw}" height="{bh}" style="fill:#000000;fill-opacity:0;stroke:none"/>'
                         f'<g transform="translate({ox},0)">{inner}</g></g>')
        W = len(STATES) * (bw + 6)
        with open(p, 'w') as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                    f'<svg xmlns="{SVGNS}" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{bh}" viewBox="0 0 {W} {bh}">\n'
                    f'<desc>{MARK}</desc>\n' + '\n'.join(parts) + '\n</svg>\n')
        n += 1
    return n

def tidy_theme(theme_dir, report=False):
    rc = read_rc(theme_dir)
    found = tidy_decoration(theme_dir, rc, report)
    if not report: quiet_buttons(theme_dir, rc)
    return found

def tidy_all(share, report=False):
    return {os.path.basename(d): tidy_theme(d, report) for d in sorted(glob.glob(os.path.join(share, 'aurorae', 'themes', '*')))}

if __name__ == '__main__':
    rep = '--report' in sys.argv
    for s in [a for a in sys.argv[1:] if a != '--report']:
        for k, v in tidy_all(s, rep).items():
            print(k, {g.replace('decoration', 'd'): len(b) for g, b in v.items()} if v else '-',
                  'L', (v.get('decoration-topleft') if v else ''), 'R', (v.get('decoration-topright') if v else ''))
