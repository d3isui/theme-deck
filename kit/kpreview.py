"""Generic desktop mockup from a theme's real SVGs (rsvg-convert), emulating
FrameSvg tiling, KWindowShadow placement and Aurorae paddings."""
import os, re, io, subprocess
from PIL import Image, ImageDraw, ImageFont
import xml.etree.ElementTree as ET

NS = '{http://www.w3.org/2000/svg}'
_cache = {}

def load(path, style=None):
    key = (path, tuple(sorted(style.items())) if style else None)
    if key in _cache: return _cache[key]
    txt = open(path).read()
    if style:
        css = '\n'.join(f'.ColorScheme-{k} {{ color:{v}; }}' for k, v in style.items())
        txt = re.sub(r'(<style[^>]*id="current-color-scheme"[^>]*>).*?(</style>)',
                     lambda m: m.group(1) + '\n' + css + '\n' + m.group(2), txt, flags=re.S)
    png = subprocess.run(['rsvg-convert'], input=txt.encode(), capture_output=True, check=True).stdout
    img = Image.open(io.BytesIO(png)).convert('RGBA'); els = {}
    for node in ET.fromstring(txt):
        eid = node.get('id')
        if not eid or node.tag == NS + 'style': continue
        r = node if node.tag == NS + 'rect' else node.find(NS + 'rect')
        els[eid] = tuple(int(float(r.get(k))) for k in ('x', 'y', 'width', 'height'))
    _cache[key] = (img, els); return _cache[key]

class Svg:
    def __init__(self, path, style=None): self.img, self.els = load(path, style)
    def el(self, e): x, y, w, h = self.els[e]; return self.img.crop((x, y, x + w, y + h))
    def has(self, e): return e in self.els
    def margins(self, pre):
        p = pre + '-' if pre else ''; e = self.els
        return (e[p+'hint-left-margin'][2], e[p+'hint-top-margin'][3], e[p+'hint-right-margin'][2], e[p+'hint-bottom-margin'][3])

def tile(src, w, h):
    out = Image.new('RGBA', (max(w, 1), max(h, 1)))
    for yy in range(0, h, src.height):
        for xx in range(0, w, src.width): out.paste(src, (xx, yy))
    return out

def frame(sv, pre, w, h, borders='ltrb'):
    p = pre + '-' if pre else ''; g = lambda n: sv.el(p + n)
    L = g('left').width if 'l' in borders else 0; R = g('right').width if 'r' in borders else 0
    T = g('top').height if 't' in borders else 0; B = g('bottom').height if 'b' in borders else 0
    out = Image.new('RGBA', (w, h)); cw, ch = w - L - R, h - T - B
    parts = [(tile(g('center'), cw, ch) if (sv.has(p + 'hint-tile-center') or sv.has('hint-tile-center')) else g('center').resize((cw, ch)), (L, T))]
    if T: parts.append((tile(g('top'), cw, T), (L, 0)))
    if B: parts.append((tile(g('bottom'), cw, B), (L, h - B)))
    if L: parts.append((tile(g('left'), L, ch), (0, T)))
    if R: parts.append((tile(g('right'), R, ch), (w - R, T)))
    if T and L: parts.append((g('topleft'), (0, 0)))
    if T and R: parts.append((g('topright'), (w - R, 0)))
    if B and L: parts.append((g('bottomleft'), (0, h - B)))
    if B and R: parts.append((g('bottomright'), (w - R, h - B)))
    for im, xy in parts: out.alpha_composite(im, xy)
    return out

_appicon = {}
def app_icon(s):
    """A neutral stand-in for an application's icon (a generic window glyph), s x s px."""
    if s in _appicon: return _appicon[s]
    k = 4; S = s * k
    im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, S - 1, S - 1), radius=int(S * .22), fill=(74, 128, 214, 255))
    d.rounded_rectangle((int(S * .18), int(S * .22), int(S * .82), int(S * .78)), radius=int(S * .06), fill=(240, 246, 255, 255))
    d.rectangle((int(S * .18), int(S * .22), int(S * .82), int(S * .34)), fill=(40, 70, 130, 255))
    _appicon[s] = im.resize((s, s), Image.LANCZOS); return _appicon[s]

class Mock:
    """T: dict describing the variant (see themes)."""
    def __init__(self, T):
        self.T = T
        if str(T['wall']).startswith('#'):
            h = T['wall'].lstrip('#'); self.base = Image.new('RGBA', (3440, 1440), tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,))
        else: self.base = Image.open(T['wall']).convert('RGBA').resize((3440, 1440))
        self.d = ImageDraw.Draw(self.base)

    def font(self, kind, size):
        return ImageFont.truetype(self.T['fonts'][kind], size)

    def S(self, rel): return Svg(self.T['style_svgs'][rel], self.T['style'])

    def box(self, rel, x, y, w, h, pre='', borders='ltrb'):
        sv = self.S(rel)
        if sv.has('shadow-topleft'):
            ml, mt, mr, mb = sv.margins('shadow')
            self.base.alpha_composite(frame(sv, 'shadow', w + ml + mr, h + mt + mb), (x - ml, y - mt))
        self.base.alpha_composite(frame(sv, pre, w, h, borders), (x, y))
        return sv

    def window(self, cx, cy, cw, ch, active, title, body):
        T = self.T; A = T['deco']
        deco = Svg(f"{T['aurorae']}/decoration.svg")
        PL, PR, PT, PB, TT, BL, BR, BB = A['PL'], A['PR'], A['PT'], A['PB'], A['TT'], A['BL'], A['BR'], A['BB']
        fw, fh = cw + BL + BR + PL + PR, ch + TT + BB + PT + PB
        x0, y0 = cx - PL - BL, cy - PT - TT
        self.base.alpha_composite(frame(deco, 'decoration' if active else 'decoration-inactive', fw, fh), (x0, y0))
        ft = self.font('title', A.get('title_size', 14))
        col = A['title_active'] if active else A['title_inactive']
        tw = self.d.textlength(title, font=ft)
        ty = cy - TT + A.get('title_dy', 0) + (TT - A.get('title_size', 14)) // 2 - 2
        # buttons, right to left
        lx = x0 + PL + A['edge_left']
        # Plasma's default left side: the window menu (KWin paints the app's own icon there), then "on all desktops"
        for kind in A.get('left_buttons', ['appicon', 'alldesktops']):
            if kind == 'appicon':
                s = min(A['bw'], 22) - 4
                self.base.alpha_composite(app_icon(s), (int(lx) + (A['bw'] - s) // 2, cy - TT + A['btn_y'] + (A['bw'] - s) // 2))
            elif os.path.exists(f"{T['aurorae']}/{kind}.svg"):
                st = A.get('demo_states', {}).get(kind, 'active') if active else 'inactive'
                self.base.alpha_composite(Svg(f"{T['aurorae']}/{kind}.svg").el(st + "-center"), (int(lx), cy - TT + A['btn_y']))
            lx += A['bw'] + A['spacing']
        bx = x0 + fw - PR - A['edge_right']
        for kind in A['right_buttons']:
            bw = A['widths'].get(kind, A['bw'])
            st = A.get('demo_states', {}).get(kind, 'active') if active else 'inactive'
            bx -= bw
            self.base.alpha_composite(Svg(f"{T['aurorae']}/{kind}.svg").el(st + "-center"), (int(bx), cy - TT + A['btn_y']))
            bx -= A['spacing']
        if A.get('align') == 'left':
            tx = x0 + PL + A['edge_left'] + A.get('menu_w', 0)
        else:
            tx = x0 + fw / 2 - tw / 2
        # where the title goes, for the picker's live font preview
        self.last_title = dict(frame=(x0, y0, fw, fh), band_y=cy - TT, band_h=TT, left=x0 + PL + A['edge_left'] + A.get('menu_w', 0),
                               right=bx, centre=x0 + fw / 2, align=A.get('align', 'center'), size=A.get('title_size', 14), colour=col)
        if A.get('halo') and active:
            halo = Image.new('RGBA', self.base.size, (0, 0, 0, 0)); hd = ImageDraw.Draw(halo)
            hd.rounded_rectangle((tx - 14, ty - 4, tx + tw + 14, ty + A.get('title_size', 14) + 8), 12, fill=A['halo'])
            from PIL import ImageFilter
            self.base.alpha_composite(halo.filter(ImageFilter.GaussianBlur(7)))
        self.d.text((tx, ty), title, font=ft, fill=col)
        if A.get('menu_icon'):
            A['menu_icon'](self, x0 + PL + A['edge_left'], cy - TT + A['btn_y'], active)
        body(self, cx, cy, cw, ch)

    def terminal(self, x, y, w, h, K, prompt_name='user', host='cachyos'):
        d = self.d; f = self.font('mono', 16); lh = 23
        d.rectangle((x, y, x + w - 1, y + h - 1), fill=K['Background'])
        def line(i, parts):
            xx = x + 16
            for s, col in parts:
                d.text((xx, y + 12 + i * lh), s, font=f, fill=col); xx += d.textlength(s, font=f)
        fg, C = K['Foreground'], lambda i: K[f'Color{i}']
        line(0, [(prompt_name, C(2)), ('@', fg), (host, C(6)), (' ~/music ', C(4)), ('❯ ', C(5)), ('ls', fg)])
        line(1, [('drafts/  ', C(4)), ('stems/  ', C(4)), ('render.sh  ', C(2)), ('mix.flac  ', C(5)), ('notes.md  ', fg), ('cover.png', C(3))])
        line(2, [(prompt_name, C(2)), ('@', fg), (host, C(6)), (' ~/music ', C(4)), ('git:(', C(1)), ('main', C(3)), (') ❯ ', C(1)), ('git status -s', fg)])
        line(3, [(' M ', C(1)), ('notes.md', fg)])
        line(4, [('?? ', C(2)), ('stems/pad.wav', fg)])
        line(5, [(prompt_name, C(2)), ('@', fg), (host, C(6)), (' ~/music ', C(4)), ('❯ ', C(5)), ('./render.sh --mix', fg)])
        line(6, [('[ok] ', C(2)), ('bounced 4 stems in 2.3s', K['ForegroundFaint'])])
        line(7, [('[warn] ', C(3)), ('clip at 01:42 on bus B', K['ForegroundFaint'])])
        line(8, [('[err] ', C(1)), ('none', K['ForegroundFaint'])])
        line(9, [(prompt_name, C(2)), ('@', fg), (host, C(6)), (' ~/music ', C(4)), ('❯ ', C(5)), ('█', fg)])
        for i in range(8):
            for j, suf in enumerate(['', 'Intense']):
                xx = x + 16 + i * 44; yy = y + h - 70 + j * 28
                d.rectangle((xx, yy, xx + 38, yy + 20), fill=K[f'Color{i}{suf}'])

    def files(self, x, y, w, h):
        T = self.T; P = T['P']; d = self.d
        d.rectangle((x, y, x + w - 1, y + h - 1), fill=P['view'])
        d.rectangle((x, y, x + 200, y + h - 1), fill=P['win'])
        f = self.font('ui', 14)
        for i, s_ in enumerate(['Home', 'Desktop', 'Documents', 'Downloads', 'Music', 'Pictures']):
            yy = y + 20 + i * 34
            if i == 0:
                d.rectangle((x + 8, yy - 7, x + 192, yy + 22), fill=P['selbg'])
                d.text((x + 22, yy), s_, font=f, fill=P['seltext'])
            else:
                d.text((x + 22, yy), s_, font=f, fill=P['text'])
        for i in range(8):
            gx = x + 240 + (i % 4) * 140; gy = y + 30 + (i // 4) * 130
            d.rounded_rectangle((gx + 30, gy, gx + 92, gy + 52), 6, fill=T['icon_cols'][i % len(T['icon_cols'])])
            d.text((gx + 30, gy + 62), ['drafts', 'stems', 'mixes', 'samples', 'scores', 'covers', 'presets', 'notes'][i], font=self.font('ui', 13), fill=P['muted'])

    def panel(self, tasks=('focus', 'normal', 'hover', 'normal', 'minimized', 'attention')):
        T = self.T; P = T['P']; W, H = 3440, 1440; ph = T['panel_h']
        if T['panel'] == 'full':
            px0, py0, pw = 0, H - ph, W
            self.box('widgets/panel-background.svg', px0, py0, pw, ph, 'south', borders='t')
            margin_t = self.S('widgets/panel-background.svg').margins('south')[1]
        else:
            pw = T.get('panel_w', 720); px0 = (W - pw) // 2; py0 = H - ph - 10
            self.box('widgets/panel-background.svg', px0, py0, pw, ph, 'south')
            margin_t = self.S('widgets/panel-background.svg').margins('south')[1]
        tk = self.S('widgets/tasks.svg')
        lx = px0 + (12 if T['panel'] == 'full' else 16)
        T['launcher'](self, lx, py0, ph)
        tw = T.get('task_w', 52); start = lx + T.get('launcher_w', 48) + 10
        for i, st in enumerate(tasks):
            tx = start + i * (tw + 4)
            self.base.alpha_composite(frame(tk, f'south-{st}', tw, ph - 2 * T.get('task_inset', 4)), (tx, py0 + T.get('task_inset', 4)))
            T['task_icon'](self, tx + tw // 2, py0 + ph // 2, i)
        T['clock'](self, px0 + pw - (24 if T['panel'] == 'full' else 20), py0, ph)
        self.panel_geo = (px0, py0, pw, ph, start, tw)

    def tooltip(self, idx, title, sub):
        px0, py0, pw, ph, start, tw = self.panel_geo
        x = start + idx * (self.T.get('task_w', 52) + 4) - 50; y = py0 - 78
        sv = self.box('widgets/tooltip.svg', x, y, 170, 58)
        l, t, r, b = sv.margins('')
        self.d.text((x + l + 2, y + t), title, font=self.font('ui_bold', 14), fill=self.T['P']['text'])
        self.d.text((x + l + 2, y + t + 20), sub, font=self.font('ui', 13), fill=self.T['P']['muted'])

    def launcher_popup(self, x, w=440, h=560):
        T = self.T; P = T['P']; d = self.d
        px0, py0, pw, ph, start, tw = self.panel_geo
        y = py0 - 10 - h
        self.box('dialogs/background.svg', x, y, w, h)
        hs = self.S('widgets/plasmoidheading.svg')
        self.base.alpha_composite(frame(hs, 'header', w, 66), (x, y))
        d.ellipse((x + 18, y + 17, x + 50, y + 49), fill=P['surf'], outline=P['muted'])
        d.text((x + 62, y + 22), T.get('user', 'you'), font=self.font('ui_bold', 15), fill=P['text'])
        d.rounded_rectangle((x + 150, y + 16, x + w - 18, y + 50), T.get('field_r', 4), fill=P['view'], outline=P['muted'])
        d.text((x + 162, y + 24), 'Search…', font=self.font('ui', 14), fill=P['muted'])
        vi = self.S('widgets/viewitem.svg')
        apps = ['Konsole', 'Dolphin', 'Firefox', 'Kate', 'System Settings', 'Spectacle', 'Gwenview', 'Discover']
        for i, a in enumerate(apps):
            iy = y + 80 + i * 50
            if i == 0: self.base.alpha_composite(frame(vi, 'selected', w - 24, 44), (x + 12, iy))
            if i == 2: self.base.alpha_composite(frame(vi, 'hover', w - 24, 44), (x + 12, iy))
            d.rounded_rectangle((x + 28, iy + 9, x + 54, iy + 35), 6, fill=T['icon_cols'][i % len(T['icon_cols'])])
            d.text((x + 70, iy + 12), a, font=self.font('ui', 15), fill=P['text'])
        self.base.alpha_composite(frame(hs, 'footer', w, 54), (x, y + h - 54))
        d.text((x + 22, y + h - 36), 'Applications', font=self.font('ui_bold', 14), fill=P['text'])
        d.text((x + 140, y + h - 36), 'Places', font=self.font('ui', 14), fill=P['muted'])
        d.text((x + w - 70, y + h - 36), 'Leave', font=self.font('ui', 14), fill=P['muted'])

    def widget_png(self, png, x, y, framed=True, pad=16):
        im = Image.open(png).convert('RGBA')
        if framed:
            self.box('widgets/background.svg', x, y, im.width + 2 * pad, im.height + 2 * pad)
            self.base.alpha_composite(im, (x + pad, y + pad))
        else:
            self.base.alpha_composite(im, (x, y))
        return im.size

    def save(self, out):
        self.base.convert('RGB').save(out)
        small = self.base.convert('RGB').resize((1720, 720), Image.LANCZOS)
        return small
