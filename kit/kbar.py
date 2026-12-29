"""Stand-in Plasma 6 panel renderer: draws a theme's bars from its real SVGs with Plasma's sizing rules,
so icon sizes in previews match what the panel will do.

Sizing (from Plasma 6 panel.qml / taskmanager Task.qml):
  panel padding per side = min(fixed hint margin, (thickness - 22) / 2), on both sides of the thickness axis
  task icon = inner thickness - tasks.svg hint margins across the bar
"""
import os, re, math, configparser
from PIL import Image, ImageDraw, ImageFont
from kpreview import Svg, frame

W, H = 3440, 1440
GAP = 8                     # floating panel gap (Kirigami largeSpacing)
FONT = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
FONT_B = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
PRE = {'bottom': 'south', 'top': 'north', 'left': 'west', 'right': 'east'}
EDGE = {'bottom': 'b', 'top': 't', 'left': 'l', 'right': 'r'}

def scheme_style(colors_path):
    cp = configparser.ConfigParser(interpolation=None, strict=False); cp.optionxform = str
    cp.read(colors_path)
    def g(grp, key, fb='0,0,0'):
        v = cp.get(f'Colors:{grp}', key, fallback=fb).split(',')
        return '#%02x%02x%02x' % tuple(int(x) for x in v[:3])
    s = {'Text': g('Window', 'ForegroundNormal'), 'Background': g('Window', 'BackgroundNormal'),
         'Highlight': g('Selection', 'BackgroundNormal'), 'HighlightedText': g('Selection', 'ForegroundNormal'),
         'ViewText': g('View', 'ForegroundNormal'), 'ViewBackground': g('View', 'BackgroundNormal'),
         'ViewHover': g('View', 'DecorationHover'), 'ViewFocus': g('View', 'DecorationFocus'),
         'ButtonText': g('Button', 'ForegroundNormal'), 'ButtonBackground': g('Button', 'BackgroundNormal'),
         'ButtonHover': g('Button', 'DecorationHover'), 'ButtonFocus': g('Button', 'DecorationFocus'),
         'NegativeText': g('Window', 'ForegroundNegative'), 'NeutralText': g('Window', 'ForegroundNeutral'),
         'PositiveText': g('Window', 'ForegroundPositive'), 'LinkText': g('Window', 'ForegroundLink'),
         'ActiveText': g('Window', 'ForegroundActive')}
    return s

def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

# ---------------------------------------------------------------- icons (stand-ins, drawn 4x and reduced)
APP_COLS = [(66, 133, 244), (234, 88, 60), (52, 168, 83), (250, 180, 30), (150, 90, 220), (30, 170, 190), (240, 100, 160)]
def app_icon(i, s):
    S = s * 4; im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im); c = APP_COLS[i % len(APP_COLS)]
    d.rounded_rectangle((S * .06, S * .06, S * .94, S * .94), S * .22, fill=c + (255,))
    d.rounded_rectangle((S * .06, S * .06, S * .94, S * .5), S * .22, fill=tuple(min(255, v + 35) for v in c) + (255,))
    d.rectangle((S * .06, S * .3, S * .94, S * .5), fill=tuple(min(255, v + 35) for v in c) + (255,))
    k = i % 4; wcol = (255, 255, 255, 235)
    if k == 0: d.rounded_rectangle((S * .25, S * .32, S * .75, S * .7), S * .05, outline=wcol, width=int(S * .06))
    elif k == 1: d.ellipse((S * .27, S * .27, S * .73, S * .73), outline=wcol, width=int(S * .06))
    elif k == 2: d.polygon([(S * .3, S * .3), (S * .55, S * .5), (S * .3, S * .7)], fill=wcol); d.rectangle((S * .55, S * .64, S * .72, S * .7), fill=wcol)
    else: d.ellipse((S * .3, S * .3, S * .7, S * .7), fill=wcol)
    return im.resize((s, s), Image.LANCZOS)

def sym_icon(kind, s, col):
    S = s * 4; im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im); c = col + (235,); w_ = max(2, int(S * .09))
    if kind == 0: d.arc((S * .1, S * .25, S * .9, S * 1.05), 220, 320, fill=c, width=w_); d.arc((S * .28, S * .45, S * .72, S * .9), 220, 320, fill=c, width=w_); d.ellipse((S * .44, S * .7, S * .56, S * .82), fill=c)
    elif kind == 1: d.polygon([(S * .15, S * .38), (S * .32, S * .38), (S * .55, S * .18), (S * .55, S * .82), (S * .32, S * .62), (S * .15, S * .62)], fill=c); d.arc((S * .45, S * .3, S * .85, S * .7), 300, 60, fill=c, width=w_)
    elif kind == 2: d.rounded_rectangle((S * .1, S * .3, S * .82, S * .7), S * .06, outline=c, width=w_); d.rectangle((S * .18, S * .38, S * .6, S * .62), fill=c); d.rectangle((S * .84, S * .42, S * .9, S * .58), fill=c)
    elif kind == 3: d.rounded_rectangle((S * .25, S * .2, S * .75, S * .72), S * .25, fill=c); d.rectangle((S * .2, S * .62, S * .8, S * .72), fill=c); d.ellipse((S * .42, S * .74, S * .58, S * .88), fill=c)
    else: d.polygon([(S * .5, S * .15), (S * .85, S * .75), (S * .15, S * .75)], outline=c, width=w_)
    return im.resize((s, s), Image.LANCZOS)

def kickoff_icon(path, s, style):
    if path and os.path.exists(path):
        sv = Svg.__new__(Svg)
        import subprocess, io
        txt = open(path).read()
        css = '\n'.join(f'.ColorScheme-{k} {{ color:{v}; }}' for k, v in style.items())
        if 'current-color-scheme' in txt:
            txt = re.sub(r'(<style[^>]*id="current-color-scheme"[^>]*>).*?(</style>)', lambda m: m.group(1) + css + m.group(2), txt, flags=re.S)
        png = subprocess.run(['rsvg-convert', '-w', str(s), '-h', str(s), '--keep-aspect-ratio'], input=txt.encode(), capture_output=True, check=True).stdout
        return Image.open(io.BytesIO(png)).convert('RGBA')
    # Plasma's default launcher glyph, approximated
    S = s * 4; im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im); c = rgb(style['Text']) + (240,)
    d.ellipse((S * .12, S * .12, S * .88, S * .88), outline=c, width=int(S * .08)); d.ellipse((S * .4, S * .4, S * .6, S * .6), fill=c)
    return im.resize((s, s), Image.LANCZOS)

# ---------------------------------------------------------------- widget measurement and drawing
def font(px, bold=False, path=None):
    if isinstance(path, tuple):   # (file, named instance) for variable clock fonts
        f = ImageFont.truetype(path[0], max(6, int(px)))
        try: f.set_variation_by_name(path[1])
        except Exception: pass
        return f
    return ImageFont.truetype(path or (FONT_B if bold else FONT), max(6, int(px)))

KIT = os.path.dirname(os.path.abspath(__file__))
def clock_font_path(cfg):
    """the bundled file for the clock's configured family (stand-in for fontconfig)"""
    fam = cfg.get('Appearance', {}).get('fontFamily')
    if not fam: return None
    import glob, subprocess
    for f in sorted(glob.glob(f'{KIT}/fonts/*/*.[ot]tf')):
        r = subprocess.run(['fc-scan', '--format', '%{family[0]}|%{style[0]}\\n', f], capture_output=True, text=True).stdout
        if r.startswith(fam + '|') and 'Italic' not in r:
            st = cfg.get('Appearance', {}).get('fontStyleName')
            return (f, st) if st else f
    return None

def clock_lines(cfg):
    a = cfg.get('Appearance', {})
    t = '21:07' if a.get('use24hFormat') == 2 else '9:07 PM'
    if a.get('showSeconds') == 2: t = t.replace('07', '07:42') if a.get('use24hFormat') == 2 else '9:07:42 PM'
    if not a.get('showDate'): return [t], 0
    fmt = a.get('dateFormat', 'shortDate')
    dt = {'shortDate': '12/14/26', 'longDate': 'Monday, December 14, 2026', 'isoDate': '2026-12-14'}.get(fmt)
    if fmt == 'custom':
        import re as _re
        rep = {'dddd': 'Monday', 'ddd': 'Mon', 'dd': '14', 'd': '14', 'MMMM': 'December', 'MMM': 'Dec', 'MM': '12', 'M': '12', 'yyyy': '2026', 'yy': '26'}
        dt = _re.sub(r'dddd|ddd|dd|d|MMMM|MMM|MM|M|yyyy|yy', lambda m: rep[m.group(0)], a.get('customDateFormat', ''))
    return ([t, dt], 2) if a.get('dateDisplayFormat', 0) == 2 else ([dt + '   ' + t], 1)

class Bar:
    def __init__(self, base, theme_dir, style, kickoff_path=None):
        self.base = base; self.d = ImageDraw.Draw(base); self.style = style
        self.pb = Svg(f'{theme_dir}/widgets/panel-background.svg', style)
        self.tk = Svg(f'{theme_dir}/widgets/tasks.svg', style)
        self.text = rgb(style['Text']); self.hl = rgb(style['Highlight']); self.kick = kickoff_path

    def margins(self, pre):
        try: return self.pb.margins(pre)
        except KeyError: return self.pb.margins('')

    def task_margins(self, pre, st):
        try: return self.tk.margins(f'{pre}-{st}')
        except KeyError: return self.tk.margins(st)

    def task_frame(self, pre, st, w_, h_):
        try: return frame(self.tk, f'{pre}-{st}', w_, h_)
        except KeyError: return frame(self.tk, st, w_, h_)

    def measure(self, wid, cfg, inner, vert, pre):
        """length along the bar for one widget (None = spacer)."""
        short = wid.split('.')[-1] if not wid.endswith('systemmonitor.cpu') else 'mon'
        if 'systemmonitor' in wid: return int(inner * 1.7) if not vert else inner
        if short == 'panelspacer': return None
        if short == 'marginsseparator': return 10
        if short == 'kickoff':
            lab = cfg.get('General', {}).get('menuLabel')
            return inner + (int(font(inner * .42, True).getlength(lab)) + 10 if lab and not vert else 0)
        if short in ('icontasks', 'taskmanager'):
            n = 6; ml, mt, mr, mb = self.task_margins(pre, 'normal')
            ic = inner - (ml + mr if vert else mt + mb)
            if short == 'taskmanager' and not vert: return n * 240
            return n * (ic + (mt + mb if vert else ml + mr) + 2)
        if short == 'systemtray': return 5 * 30 + 26 if not vert else 5 * 30 + 26
        if short == 'digitalclock':
            lines, kind = clock_lines(cfg); fp = clock_font_path(cfg)
            if vert: return int(inner * (0.9 if kind == 2 else 0.5)) + 16
            px = inner * (0.34 if kind == 2 else 0.5); fp = clock_font_path(cfg)
            return int(max(font(px, path=fp).getlength(l) for l in lines)) + 20
        if short == 'pager': return int(inner * 2.39 * 2 * 0.8) + 8 if not vert else int(inner / 2.39 * 2) + 8
        if short == 'showdesktop': return int(inner * 0.7)
        if short == 'mediacontroller': return inner if vert else inner + int(font(inner * .36).getlength('toe — Last Night')) + 12
        if short == 'appmenu':   # measured exactly as draw() lays it out (bold first word, 22 px gaps), so the next applet never lands on 'Help'
            return int(12 + sum(font(inner * .46, j == 0).getlength(t) + 22 for j, t in enumerate(['File', 'Edit', 'View', 'Go', 'Window', 'Help'])))
        return inner

    def draw(self, spec):
        loc = spec['loc']; th = spec['h']; vert = loc in ('left', 'right'); pre = PRE[loc]
        floating = spec.get('floating', False); length = spec.get('length', 'fill'); align = spec.get('align', 'left')
        ml, mt, mr, mb = self.margins(pre)
        cap = max(0, (th - 22) // 2)
        pad_a, pad_b = (min(ml, cap), min(mr, cap)) if vert else (min(mt, cap), min(mb, cap))
        inner = th - pad_a - pad_b
        lens = [self.measure(w_, c, inner, vert, pre) for w_, c in spec['widgets']]
        along_pad = (mt + mb) if vert else (ml + mr)
        content = sum(l for l in lens if l) + 6 * (len(lens) - 1)
        span = H if vert else W
        g = GAP if floating else 0
        if length == 'fit': L = content + along_pad + 8
        else: L = span - 2 * g
        start = {'left': g, 'center': (span - L) // 2, 'right': span - L - g}[align] if length == 'fit' else g
        # rect
        if vert:
            x = g if loc == 'left' else W - th - g; y = start; rw, rh = th, L
        else:
            y = g if loc == 'top' else H - th - g; x = start; rw, rh = L, th
        borders = 'ltrb'
        if not floating:
            e = EDGE[loc]; borders = borders.replace(e, '')
            if length != 'fit': borders = ''.join(b for b in borders if b not in ('tb' if vert else 'lr'))
        if self.pb.has('shadow-topleft'):
            sl, st_, sr, sb = self.pb.margins('shadow')
            self._shadow(x, y, rw, rh, borders)
        pre_used = pre if self.pb.has(f'{pre}-center') else ''
        self._paste_clip(frame(self.pb, pre_used, rw, rh, borders), x, y)
        # lay out widgets along the bar
        free = (L - along_pad) - content
        nsp = sum(1 for l in lens if l is None)
        pos = (y + (mt if 't' in borders or floating else mt)) if vert else (x + (ml if 'l' in borders else 6))
        cross0 = (x + pad_a) if vert else (y + pad_a)
        for (wid, cfg), l in zip(spec['widgets'], lens):
            if l is None: pos += max(0, free // max(nsp, 1)) + 6; continue
            self.widget(wid, cfg, pos, cross0, l, inner, vert, pre)
            pos += l + 6

    def _shadow(self, x, y, rw, rh, en):
        """KWindowShadow as PanelShadows sets it: only the enabled sides, corners where both neighbours are on."""
        from kpreview import tile
        g = lambda n: self.pb.el('shadow-' + n)
        sl, st_, sr, sb = self.pb.margins('shadow')
        tl, tr, bl, br = g('topleft'), g('topright'), g('bottomleft'), g('bottomright')
        X0, Y0 = x - sl, y - st_
        im = Image.new('RGBA', (rw + sl + sr, rh + st_ + sb))
        on = lambda *k: all(c in en for c in k)
        if on('t', 'l'): im.alpha_composite(tl, (0, 0))
        if on('t', 'r'): im.alpha_composite(tr, (im.width - tr.width, 0))
        if on('b', 'l'): im.alpha_composite(bl, (0, im.height - bl.height))
        if on('b', 'r'): im.alpha_composite(br, (im.width - br.width, im.height - br.height))
        for side in 'tblr':
            if side not in en: continue
            t = g({'t': 'top', 'b': 'bottom', 'l': 'left', 'r': 'right'}[side])
            if side in 'tb':
                c1, c2 = (tl, tr) if side == 't' else (bl, br)
                a0 = c1.width if on(side, 'l') else sl; a1 = im.width - (c2.width if on(side, 'r') else sr)
                if a1 > a0: im.alpha_composite(tile(t, a1 - a0, t.height), (a0, 0 if side == 't' else im.height - t.height))
            else:
                c1, c2 = (tl, bl) if side == 'l' else (tr, br)
                a0 = c1.height if on(side, 't') else st_; a1 = im.height - (c2.height if on(side, 'b') else sb)
                if a1 > a0: im.alpha_composite(tile(t, t.width, a1 - a0), (0 if side == 'l' else im.width - t.width, a0))
        self._paste_clip(im, X0, Y0)

    def _paste_clip(self, im, x, y):
        cx0, cy0 = max(0, -x), max(0, -y)
        im = im.crop((cx0, cy0, min(im.width, W - x), min(im.height, H - y)))
        self.base.alpha_composite(im, (max(0, x), max(0, y)))

    def at(self, vert, pos, cross0, a, c):
        """along/cross offsets -> screen xy"""
        return (cross0 + c, pos + a) if vert else (pos + a, cross0 + c)

    def widget(self, wid, cfg, pos, cross0, l, inner, vert, pre):
        short = wid.split('.')[-1]; d = self.d
        if 'systemmonitor' in wid:
            import random; random.seed(hash(wid) & 0xffff)
            n = 24; pts = []
            gw, gh = (inner - 12, l - 10) if vert else (l - 8, inner - 14)
            ox, oy = self.at(vert, pos, cross0, 4 if not vert else 5, 7 if not vert else 6)
            for i in range(n):
                v = 0.25 + 0.5 * random.random()
                pts.append((ox + gw * i / (n - 1), oy + gh * (1 - v)))
            col = self.hl if 'cpu' in wid else (rgb(self.style['PositiveText']) if 'memory' in wid else rgb(self.style['LinkText']))
            d.line(pts, fill=col, width=2)
            return
        if short == 'kickoff':
            s = inner; ic = kickoff_icon(self.kick, s, self.style)
            xy = self.at(vert, pos, cross0, 0, 0); self.base.alpha_composite(ic, xy)
            lab = cfg.get('General', {}).get('menuLabel')
            if lab and not vert:
                f = font(inner * .42, True); d.text((xy[0] + s + 6, cross0 + inner / 2), lab, font=f, fill=self.text, anchor='lm')
            return
        if short in ('icontasks', 'taskmanager'):
            states = ['focus', 'normal', 'hover', 'normal', 'minimized', 'attention']
            labels = ['Konsole', 'Dolphin — Home', 'Firefox', 'Kate — notes.md', 'Spotify', 'Discord']
            p = pos
            for i, st in enumerate(states):
                ml, mt, mr, mb = self.task_margins(pre, st)
                if short == 'taskmanager' and not vert:
                    tl = 236
                else:
                    ic = inner - (ml + mr if vert else mt + mb)
                    tl = ic + (mt + mb if vert else ml + mr)
                fw, fh = (inner, tl) if vert else (tl, inner)
                xy = self.at(vert, p, cross0, 0, 0)
                self.base.alpha_composite(self.task_frame(pre, st, fw, fh), xy)
                ic = (inner - ml - mr) if vert else (inner - mt - mb)
                icon = app_icon(i, max(4, ic))
                if short == 'taskmanager' and not vert:
                    self.base.alpha_composite(icon, (xy[0] + ml, xy[1] + mt))
                    f = font(min(15, inner * .36)); col = self.text if st != 'minimized' else tuple(int(v * .6) for v in self.text)
                    d.text((xy[0] + ml + ic + 8, xy[1] + inner / 2), labels[i], font=f, fill=col, anchor='lm')
                else:
                    self.base.alpha_composite(icon, (xy[0] + ml, xy[1] + mt))
                p += tl + 2
            return
        if short == 'systemtray':
            s = 22; cell = 30
            for i in range(5):
                a = i * cell + (cell - s) // 2; c = (inner - s) // 2
                self.base.alpha_composite(sym_icon(i, s, self.text), self.at(vert, pos, cross0, a, c))
            ax, ay = self.at(vert, pos, cross0, 5 * cell + 8, inner // 2 - 4)
            d.polygon([(ax, ay), (ax + 8, ay), (ax + 4, ay + 6)] if True else [], fill=self.text)
            return
        if short == 'digitalclock':
            lines, kind = clock_lines(cfg); fp = clock_font_path(cfg)
            if vert:
                f = font(inner * .24, True); cx, cy = cross0 + inner / 2, pos + l / 2
                parts = lines[0].split(' ')
                if kind == 2: parts = [lines[0], lines[1]]
                for j, t in enumerate(parts):
                    d.text((cx, cy + (j - (len(parts) - 1) / 2) * inner * .3), t, font=font(inner * (.2 if len(t) > 6 else .28), True, fp), fill=self.text, anchor='mm')
                return
            cx = pos + l / 2; cy = cross0 + inner / 2
            if kind == 2:
                f = font(inner * .34, path=fp)
                d.text((cx, cy - inner * .2), lines[0], font=font(inner * .34, True, fp), fill=self.text, anchor='mm')
                d.text((cx, cy + inner * .21), lines[1], font=f, fill=self.text, anchor='mm')
            else:
                d.text((cx, cy), lines[0], font=font(inner * .44, path=fp), fill=self.text, anchor='mm')
            return
        if short == 'pager':
            n = 2
            for i in range(n):
                if vert:
                    bw, bh = inner - 10, int((inner - 10) / 2.39); x0, y0 = self.at(vert, pos, cross0, 4 + i * (bh + 4), 5)
                else:
                    bh = inner - 14; bw = int(bh * 2.39 * .8); x0, y0 = self.at(vert, pos, cross0, 4 + i * (bw + 4), 7)
                d.rectangle((x0, y0, x0 + bw, y0 + bh), outline=self.text if i == 0 else tuple(int(v * .5) for v in self.text),
                            fill=self.hl + (0,) if i else None, width=1)
                if i == 0: d.rectangle((x0 + 1, y0 + 1, x0 + bw - 1, y0 + bh - 1), fill=self.hl)
            return
        if short == 'mediacontroller':
            x0, y0 = self.at(vert, pos, cross0, 0, 0); c = inner / 2
            self.d.polygon([(x0 + c * .55, y0 + c * .55), (x0 + c * 1.5, y0 + c), (x0 + c * .55, y0 + c * 1.45)], fill=self.text)
            if not vert: self.d.text((x0 + inner + 6, y0 + c), 'toe — Last Night', font=font(inner * .36), fill=self.text, anchor='lm')
            return
        if short == 'showdesktop':
            x0, y0 = self.at(vert, pos, cross0, 0, 0)
            d.line((x0, y0 + 4, x0, y0 + inner - 4), fill=tuple(int(v * .5) for v in self.text), width=1)
            return
        if short == 'appmenu':
            x0 = pos + 12
            for j, t in enumerate(['File', 'Edit', 'View', 'Go', 'Window', 'Help']):
                f = font(inner * .46, j == 0); d.text((x0, cross0 + inner / 2), t, font=f, fill=self.text, anchor='lm'); x0 += f.getlength(t) + 22
            return

def render(wall, theme_dir, colors, layout, kickoff=None, out=None):
    if isinstance(wall, str) and wall.startswith('#'): base = Image.new('RGBA', (W, H), rgb(wall) + (255,))   # a solid background
    else: base = Image.open(wall).convert('RGBA').resize((W, H))
    dt_colors = os.path.join(theme_dir, 'colors')
    style = scheme_style(dt_colors if os.path.exists(dt_colors) else colors)
    b = Bar(base, theme_dir, style, kickoff)
    for p in layout['panels']: b.draw(p)
    if out: base.convert('RGB').save(out)
    return base
