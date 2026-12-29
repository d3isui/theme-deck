"""Ready — an 8-bit home computer at the READY prompt: light-blue screen borders, block-character buttons,
raster bars in the title, a 40-column BASIC widget. Dark 'Classic' (blue screen) and light 'Breadbin' (beige plastic,
brown keycaps, vent slots)."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
FONT = os.path.join(HERE, '..', '..', '..', 'kit', 'fonts', 'sixtyfour', 'Sixtyfour[BLED,SCAN].ttf')
RASTER = [(136, 57, 50), (184, 105, 98), (191, 206, 114), (85, 160, 73), (103, 182, 189), (139, 63, 150)]   # an 8-bit palette, darkest first per hue
SCREEN, BORDER = (64, 49, 141), (120, 105, 196)

CLASSIC = dict(key='classic', label='Classic (dark)', id='ReadyClassic', name='Ready Classic', frame=BORDER, frame_in=(88, 76, 160),
    win=(64, 49, 141), view=(53, 40, 121), surf=(76, 62, 156), header=(72, 58, 152), text=(206, 200, 252), muted=(146, 134, 218),
    accent=(150, 138, 230), selbg=(120, 105, 196), seltext=(255, 255, 255), link=(170, 230, 236), visited=(226, 160, 236), pos=(170, 230, 140),
    neu=(240, 244, 170), neg=(240, 150, 140), hover=(150, 140, 250), comp_bg=(216, 205, 181), comp_text=(60, 44, 30), icons='breeze-dark',
    bg=SCREEN, title=(244, 240, 255), title_in=(188, 178, 236))
BREADBIN = dict(key='breadbin', label='Breadbin (light)', id='ReadyBreadbin', name='Ready Breadbin', frame=(202, 189, 160), frame_in=(220, 210, 188),
    win=(226, 217, 196), view=(242, 236, 222), surf=(212, 200, 174), header=(218, 207, 182), text=(66, 48, 34), muted=(132, 114, 92),
    accent=(120, 84, 56), selbg=(110, 78, 52), seltext=(248, 240, 226), link=(60, 82, 170), visited=(139, 63, 150), pos=(70, 130, 60),
    neu=(170, 116, 28), neg=(170, 60, 48), hover=(140, 100, 66), comp_bg=(64, 49, 141), comp_text=(206, 200, 252), icons='breeze',
    bg=(216, 205, 181), title=(66, 48, 34), title_in=(140, 124, 100))
VARIANTS = (CLASSIC, BREADBIN)
KON = {}

for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CLASSIC:
        ansi = [((40, 30, 96), (120, 105, 196)), ((214, 110, 100), (240, 150, 140)), ((120, 200, 100), (170, 230, 140)), ((220, 224, 130), (240, 244, 170)),
                ((160, 150, 255), (196, 188, 255)), ((200, 120, 214), (226, 160, 236)), ((120, 206, 214), (170, 230, 236)), ((206, 200, 252), (255, 255, 255))]
    else:
        ansi = [((66, 48, 34), (132, 114, 92)), ((150, 52, 42), (184, 80, 66)), ((66, 120, 52), (90, 150, 70)), ((150, 104, 20), (184, 136, 44)),
                ((56, 74, 160), (84, 104, 196)), ((126, 56, 136), (156, 86, 166)), ((50, 120, 130), (76, 150, 160)), ((200, 190, 170), (248, 244, 236))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: square, a thick border edge facing the screen
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
EDGE = cls('Highlight')
def border_bar(face):
    """face: the side that looks at the screen ('b' for a top bar, 't' for a bottom bar, ...)"""
    def ex(n, x, y, w_, h_):
        out = []
        if face == 'b' and n.startswith('bottom'): out += [rect(x, y + h_ - 5, w_, 5, EDGE), rect(x, y + h_ - 6, w_, 1, cls('Text', 0.18))]
        if face == 't' and n.startswith('top'): out += [rect(x, y, w_, 5, EDGE), rect(x, y + 5, w_, 1, cls('Text', 0.18))]
        if face == 'r' and n.endswith('right'): out += [rect(x + w_ - 5, y, 5, h_, EDGE), rect(x + w_ - 6, y, 1, h_, cls('Text', 0.18))]
        if face == 'l' and n.endswith('left'): out += [rect(x, y, 5, h_, EDGE), rect(x + 5, y, 1, h_, cls('Text', 0.18))]
        return out
    B = {'b': (4, 4, 4, 8), 't': (4, 8, 4, 4), 'r': (4, 4, 8, 4), 'l': (8, 4, 4, 4)}[face]
    M = {'b': (6, 3, 6, 7), 't': (6, 7, 6, 3), 'r': (3, 6, 7, 6), 'l': (7, 6, 3, 6)}[face]
    return dict(borders=B, r=0, fill=cls('Background', 0.99), extra=ex, margins=M)
blk = lambda b, m, fill=0.99: dict(borders=(b + 1,) * 4, r=0, fill=cls('Background', fill), line=EDGE, lw=b, margins=m, shadow=(10, 0, 0.30, 0, (0, 0, 0)))
look = dict(
    dialog=blk(4, (14, 14, 14, 14)),
    header=dict(header=dict(borders=(6, 6, 6, 3), r=0, fill=cls('Background', 0.99), line=EDGE, lw=4, line_sides='ltr', margins=(14, 14, 14, 12)),
                footer=dict(borders=(6, 3, 6, 6), r=0, fill=cls('Background', 0.99), line=EDGE, lw=4, line_sides='lbr', margins=(14, 12, 14, 14))),
    panel=border_bar('b'), panel_by_loc={'north': border_bar('b'), 'south': border_bar('t'), 'west': border_bar('r'), 'east': border_bar('l'), '': border_bar('t')},
    tooltip=blk(2, (10, 6, 10, 6)),
    widget=blk(6, (18, 16, 18, 16), 0.96),
    viewitem=dict(borders=(4, 4, 4, 4), margins=(8, 4, 8, 4),
                  hover=dict(r=0, fill=cls('Highlight', 0.25)), focus=dict(r=0, line=cls('Highlight'), lw=2),
                  selected=dict(r=0, fill=cls('Highlight', 0.50)), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.60))}),
    task_pad=(3, 3),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 8, 6)),
        'focus': dict(borders=task_borders(side, 8, 6), r=0, fill=cls('Highlight', 0.55)),
        'hover': dict(borders=task_borders(side, 8, 6), r=0, fill=cls('Highlight', 0.25)),
        'attention': dict(borders=task_borders(side, 8, 6), r=0, fill=cls('NeutralText', 0.55)),
        'minimized': dict(borders=task_borders(side, 8, 6), r=0, line=cls('Highlight', 0.7), lw=2),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Ready'
STYLE_SVGS = style_pack(DT, 'Ready', 'Ready', 'Square panels with a thick screen-border edge. Follows your colour scheme.', stylemap(CLASSIC), look)

# ------------------------------------------------------------------ aurorae: a thick screen border; raster bars or vent slots; block / keycap buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    classic = P is CLASSIC
    B_ = 8
    g = dict(PL=14, PR=14, PT=10, PB=20, TT=34, BORD=B_, TLW=14 + 86, TRW=14 + 10, BH=20 + B_ + 6, rtop=0,
             shadow=(18, 0.55 if classic else 0.28, 0.3 if classic else 0.15, 5, (0, 0, 0) if classic else (70, 50, 30)))
    def extras(n, active, bx0, by0, bw, bh, P=P, classic=classic):
        nn = n[4:] if n.startswith('max-') else n
        out = []
        a = 1.0 if active else 0.45
        if nn == 'topleft':
            if classic:   # four raster bars, shaded dark-bright-dark
                for i, col in enumerate([RASTER[0], RASTER[2], RASTER[4], RASTER[5]]):
                    y = by0 + 5 + i * 6.5
                    dk, br = mix(col, (0, 0, 0), 0.35), mix(col, (255, 255, 255), 0.35)
                    for j, c in enumerate((dk, col, br, col, dk)):
                        out.append(rect(bx0 + 10, y + j, 72, 1, hexp(c, a)))
            else:         # vent slots moulded into the plastic
                for i in range(4):
                    y = by0 + 7 + i * 6
                    out.append(f'<rect x="{bx0+10}" y="{y}" width="70" height="3" rx="1.5" style="fill:{hx((112, 96, 72))};fill-opacity:{0.8*a}"/>')
                    out.append(rect(bx0 + 11, y + 3, 68, 1, hexp((246, 238, 220), 0.8 * a)))
        if nn in ('topleft', 'top', 'topright'):   # the inner screen edge under the title
            ix0 = bx0 + (B_ if nn == 'topleft' else 0); iw = bw - (B_ if nn == 'topleft' else 0) - (B_ if nn == 'topright' else 0)
            if not n.startswith('max-'): out.append(rect(ix0, by0 + 34 - 2, iw, 2, hexp(mix(P['frame'], (0, 0, 0), 0.25), a)))
        if not n.startswith('max-') and nn in ('left', 'right', 'bottomleft', 'bottomright', 'bottom'):
            sh = hexp(mix(P['frame'], (0, 0, 0), 0.25), a)
            if nn == 'left': out.append(rect(bx0 + B_ - 2, by0, 2, bh, sh))
            if nn == 'right': out.append(rect(bx0, by0, 2, bh, sh))
            if nn == 'bottom': out.append(rect(bx0, by0, bw, 2, sh))
            if nn == 'bottomleft': out.append(rect(bx0 + B_ - 2, by0, 2, 2, sh))
            if nn == 'bottomright': out.append(rect(bx0, by0, 2, 2, sh))
        return out
    painter = std_body(P, g, fill=lambda act, P=P: hexp(P['frame'] if act else P['frame_in']),
                       line=lambda act, P=P: hexp(mix(P['frame'], (0, 0, 0), 0.45), 1 if act else 0.5), rtop=0, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, classic=classic):
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.6 if dim else 1)
        cx, cy = bw / 2, bh / 2
        G = {'close': f'M{cx-4},{cy-4} L{cx+4},{cy+4} M{cx+4},{cy-4} L{cx-4},{cy+4}', 'minimize': f'M{cx-4},{cy+3} L{cx+4},{cy+3}',
             'maximize': f'M{cx-4},{cy-4} L{cx+4},{cy-4} L{cx+4},{cy+4} L{cx-4},{cy+4} Z M{cx-4},{cy-2} L{cx+4},{cy-2}',
             'restore': f'M{cx-4},{cy-1} L{cx+1},{cy-1} L{cx+1},{cy+4} L{cx-4},{cy+4} Z M{cx-1},{cy-4} L{cx+4},{cy-4} L{cx+4},{cy+1}',
             'keepabove': f'M{cx-4},{cy+2} L{cx},{cy-2} L{cx+4},{cy+2}', 'keepbelow': f'M{cx-4},{cy-2} L{cx},{cy+2} L{cx+4},{cy-2}',
             'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-4},{cy-3} L{cx+4},{cy-3}',
             'help': f'M{cx},{cy+4} L{cx},{cy+5} M{cx},{cy+2} L{cx},{cy} L{cx+3},{cy-2} L{cx},{cy-5} L{cx-3},{cy-3}'}[kind]
        out = []
        if classic:   # a solid character block; hover inverts it, close goes red
            fill = SCREEN if not (hov or prs) else ((214, 110, 100) if kind == 'close' else (244, 240, 255))
            ink = (206, 200, 252) if not (hov or prs) else (SCREEN if kind != 'close' else (255, 255, 255))
            o = 1 if prs else 0
            out.append(f'<rect x="{1+o}" y="{1+o}" width="{bw-2}" height="{bh-2}" style="fill:{hx(fill)};fill-opacity:{op}" shape-rendering="crispEdges"/>')
            out.append(f'<path d="{G}" transform="translate({o},{o})" style="fill:none;stroke:{hx(ink)};stroke-width:2;stroke-linecap:square;stroke-opacity:{op}" shape-rendering="crispEdges"/>')
        else:         # a brown keycap: skirt, dished top face, beige legend
            skirt, face = ((150, 66, 44), (184, 90, 62)) if kind == 'close' else ((80, 58, 42), (112, 84, 60))
            if hov: face = mix(face, (255, 255, 255), 0.15)
            d = 2 if prs else 0
            out.append(f'<rect x="1" y="1" width="{bw-2}" height="{bh-2}" rx="3" style="fill:{hx(skirt)};fill-opacity:{op}"/>')
            out.append(f'<rect x="3" y="{2+d}" width="{bw-6}" height="{bh-7}" rx="2" style="fill:{hx(face)};fill-opacity:{op}"/>')
            out.append(f'<path d="{G}" transform="translate(0,{d-1.5}) scale(1)" style="fill:none;stroke:#f2e8d6;stroke-width:1.6;stroke-linecap:square;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(26, 22))
    aurorae_rc(AU, P['id'], rc_general(P['title'], P['title_in'], 'Left'),
               rc_layout(g, (6, 6), (14, 14), 22, 26, 22, 4, (78, 12)))   # title clears the raster bars / vents
    aurorae_meta(AU, P['id'], P['name'], 'A thick screen border with raster bars, or beige plastic with vents and keycaps')

# ------------------------------------------------------------------ wallpaper: the READY screen / the case top
import cv2
BOOT = ['    **** 64K HOME BASIC V2 ****', '', ' 64K RAM SYSTEM  38911 BASIC BYTES FREE', '', 'READY.']
def wall(P):
    def make(W, H):
        s_ = H / 1440
        if P is CLASSIC:
            img = Image.new('RGB', (W, H), BORDER)
            bx, by = int(W * 0.14), int(H * 0.13)
            d = ImageDraw.Draw(img); d.rectangle([bx, by, W - bx, H - by], fill=SCREEN)
            cols = 40; cw = (W - 2 * bx) / cols
            f = ImageFont.truetype(FONT, int(cw * 0.98)); f.set_variation_by_name('Overlapping')
            for i, line in enumerate(BOOT):
                d.text((bx + cw * 0, by + cw * 1.2 * (i + 1)), line, font=f, fill=BORDER)
            yy = by + cw * 1.2 * (len(BOOT) + 1)
            d.rectangle([bx, yy, bx + cw, yy + cw], fill=BORDER)
            a = np.asarray(img).copy()
            # raster bars sweeping across the whole screen, border included
            for k, col in enumerate([RASTER[0], RASTER[1], RASTER[2], RASTER[3], RASTER[4], RASTER[5]]):
                y0 = int(H * 0.62 + k * 26 * s_); hh = int(22 * s_)
                for j in range(hh):
                    t = 1 - abs(j / (hh - 1) * 2 - 1)
                    c = np.array(mix(mix(col, (0, 0, 0), 0.45), mix(col, (255, 255, 255), 0.45), t), np.float32)
                    a[y0 + j] = c
            # a soft CRT: scanlines and a little bloom
            bloom = cv2.GaussianBlur(a, (0, 0), 6 * s_)
            return Image.fromarray(cv2.addWeighted(a, 0.92, bloom, 0.14, 0))
        # breadbin: beige plastic, vent slots, a brown keycap row, a red power lamp
        rng = np.random.default_rng(3)
        base = np.zeros((H, W, 3), np.float32) + np.array(P['bg'], np.float32)
        yy = np.linspace(0, 1, H)[:, None, None]
        base *= (1.04 - 0.08 * yy)
        base += rng.normal(0, 2.2, (H, W, 1))
        img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
        # vents: long slots across the back
        for i in range(9):
            y = int(H * 0.16 + i * 30 * s_); x0, x1 = int(W * 0.2), int(W * 0.8)
            d.rounded_rectangle([x0, y, x1, y + int(12 * s_)], radius=int(6 * s_), fill=(96, 82, 62))
            d.line([x0 + 6, y + int(13 * s_), x1 - 6, y + int(13 * s_)], fill=(240, 232, 214), width=max(1, int(2 * s_)))
        # a raised step and the keycap row along the bottom
        ky = int(H * 0.70)
        d.rectangle([0, ky - int(10 * s_), W, ky - int(8 * s_)], fill=(240, 232, 214))
        d.rectangle([0, ky - int(8 * s_), W, H], fill=(190, 176, 148))
        kw, gap = int(88 * s_), int(12 * s_)
        n = W // (kw + gap) + 2
        for row in range(3):
            off = (row * kw // 3)
            for i in range(-1, n):
                x = i * (kw + gap) + off; y = ky + int(30 * s_) + row * (kw + gap)
                fn = (row == 0 and i == n - 3)
                skirt, face = ((150, 128, 96), (200, 184, 150)) if fn else ((66, 48, 34), (98, 74, 54))
                d.rounded_rectangle([x, y, x + kw, y + kw], radius=int(10 * s_), fill=skirt)
                d.rounded_rectangle([x + int(10 * s_), y + int(6 * s_), x + kw - int(10 * s_), y + kw - int(24 * s_)], radius=int(8 * s_), fill=face)
        # power lamp
        lx, ly = int(W * 0.86), int(H * 0.62)
        d.rounded_rectangle([lx, ly, lx + int(44 * s_), ly + int(14 * s_)], radius=int(4 * s_), fill=(214, 60, 44))
        d.text((lx - int(150 * s_), ly - int(4 * s_)), 'POWER', font=ImageFont.truetype(FONT, int(16 * s_)), fill=(120, 100, 76))
        a = np.asarray(img)
        sh = cv2.GaussianBlur(a, (0, 0), 1.2)
        return Image.fromarray(sh)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.ready.{P['key']}.desktop", P['name'], 'An 8-bit home computer at the READY prompt.', P['id'], 'Ready', P['id'], P['icons'],
        splash_qml(hx(SCREEN), hx(BORDER), hx((206, 200, 252)), 'READY.', 'LOADING', 'Sixtyfour', 'blocks', letter=2, size=40))

install_widget(HERE, PKG, 'org.kde.ready.basic')
write_env(ROOT, 'Ready', 'ready', VARIANTS, 'classic', 'dark=classic light=breadbin day=breadbin night=classic blue=classic beige=breadbin',
          lambda P: 'Ready', widgets='org.kde.ready.basic@100,90,600,430',
          extra={'WM_FONT': 'Sixtyfour,9,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,Maximum'})
print('built', ROOT)
