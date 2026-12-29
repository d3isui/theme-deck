"""Casket — a neon coffin full of night sky: hot-pink double outlines with a white halo, long six-sided shapes, a
starfield inside every panel. Dark 'Nebula' (black velvet, pink and teal stars) and light 'Shroud' (pale pink satin)."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
HOT, TEAL, WHITE = (255, 30, 150), (80, 230, 220), (255, 255, 255)
NEB = dict(key='nebula', label='Nebula (dark)', id='CasketNebula', name='Casket Nebula', plasma='CasketNebula',
    win=(12, 8, 18), view=(8, 5, 12), surf=(26, 16, 36), header=(18, 11, 26), text=(252, 228, 242), muted=(172, 140, 170),
    accent=HOT, selbg=HOT, seltext=(255, 255, 255), link=TEAL, visited=(255, 150, 210), pos=(80, 230, 170),
    neu=(255, 200, 90), neg=(255, 70, 90), hover=HOT, comp_bg=(248, 236, 244), comp_text=(40, 10, 30), icons='breeze-dark',
    solid='#07050b', line=HOT)
SHROUD = dict(key='shroud', label='Shroud (light)', id='CasketShroud', name='Casket Shroud', plasma='CasketShroud',
    win=(248, 236, 244), view=(255, 250, 253), surf=(238, 220, 232), header=(244, 226, 238), text=(40, 10, 30), muted=(130, 96, 120),
    accent=(214, 20, 120), selbg=(214, 20, 120), seltext=(255, 255, 255), link=(0, 136, 150), visited=(150, 40, 110), pos=(0, 130, 90),
    neu=(190, 120, 0), neg=(210, 30, 60), hover=(214, 20, 120), comp_bg=(12, 8, 18), comp_text=(252, 228, 242), icons='breeze',
    solid='#f2dceb', line=(214, 20, 120))
VARIANTS = (NEB, SHROUD)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NEB:
        ansi = [((36, 26, 48), (110, 90, 126)), ((255, 70, 110), (255, 130, 160)), ((80, 230, 170), (150, 245, 210)), ((255, 200, 90), (255, 226, 150)),
                ((120, 150, 255), (170, 190, 255)), ((255, 30, 150), (255, 120, 196)), ((80, 230, 220), (160, 245, 240)), ((226, 210, 226), (255, 255, 255))]
    else:
        ansi = [((40, 10, 30), (130, 96, 120)), ((196, 20, 60), (224, 60, 96)), ((0, 120, 80), (0, 150, 100)), ((170, 110, 0), (200, 140, 20)),
                ((40, 70, 170), (70, 100, 200)), ((200, 20, 120), (226, 70, 150)), ((0, 120, 130), (0, 150, 160)), ((210, 190, 204), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: cut corners, a double pink outline, stars inside
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def chamfer_line(cut, inset, paint, lw=1.2):
    c = max(cut - inset * (2 - 2 ** 0.5), 0.5)
    def ex(n, x, y, w_, h_):
        i = inset
        if n == 'topleft': return [corner_line(x + i, y + i, w_ - i, h_ - i, -c, 'tl', paint, lw)]
        if n == 'topright': return [corner_line(x, y + i, w_ - i, h_ - i, -c, 'tr', paint, lw)]
        if n == 'bottomleft': return [corner_line(x + i, y, w_ - i, h_ - i, -c, 'bl', paint, lw)]
        if n == 'bottomright': return [corner_line(x, y, w_ - i, h_ - i, -c, 'br', paint, lw)]
        if n == 'top': return [rect(x, y + i, w_, lw, paint)]
        if n == 'bottom': return [rect(x, y + h_ - i - lw, w_, lw, paint)]
        if n == 'left': return [rect(x + i, y, lw, h_, paint)]
        if n == 'right': return [rect(x + w_ - i - lw, y, lw, h_, paint)]
        return []
    return ex
SP = 32
def stars(dark, seed=11, count=10):
    """a starfield on a 32 px repeat: tiny white, pink and teal points (centre piece only, tiled)"""
    rnd = random.Random(seed)
    pts = [(rnd.uniform(1, SP - 1), rnd.uniform(1, SP - 1), rnd.choice((0.6, 0.8, 1.1)), rnd.choice((WHITE, WHITE, HOT, TEAL)), rnd.uniform(0.35, 0.9))
           for _ in range(count)]
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        out = []
        for px, py, r, col, a in pts:
            out.append(f'<circle cx="{x + px:.2f}" cy="{y + py:.2f}" r="{r}" style="fill:{hx(col if dark else (200, 60, 150))};fill-opacity:{a if dark else a * 0.35:.2f}"/>')
        return out
    return ex
def look_for(P):
    dark = P is NEB
    L = hexp(P['line'])
    def coffin(cut, b, m, fill=0.95, starry=True):
        d = dict(borders=(b,) * 4, C=SP, tile_center=True, r=-cut, fill=cls('Background', fill), line=L, lw=2.4, margins=m,
                 extra=chain(stars(dark), chamfer_line(cut, 5, hexp(P['line'], 0.8), 1.2)) if starry else chamfer_line(cut, 5, hexp(P['line'], 0.8), 1.2))
        if dark: d['glow'] = (16, (cut,) * 4, 0.28, WHITE)
        else: d['shadow'] = (14, 0, 0.18, 3, (120, 20, 80))
        return d
    return dict(
        dialog=coffin(12, 16, (18, 18, 18, 18)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(-12, -12, 0, 0), fill=cls('Background', 0.95), line=L, lw=2.4, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, L)] if n.startswith('bottom') else [], margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, -12, -12), fill=cls('Background', 0.95), line=L, lw=2.4, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, L)] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=coffin(12, 14, (16, 6, 16, 6), 0.93, starry=False),   # stars stay on cards and dialogs, not behind the task labels
        tooltip=dict(borders=(10, 10, 10, 10), r=-6, fill=cls('Background', 0.97), line=L, lw=1.6, margins=(12, 7, 12, 7)),
        widget=coffin(16, 20, (24, 22, 24, 20)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=-4, fill=cls('Highlight', 0.16)), focus=dict(r=-4, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=-4, fill=cls('Highlight', 0.38)), **{'selected+hover': dict(r=-4, fill=cls('Highlight', 0.48))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=-6, fill=cls('Highlight', 0.18), line=cls('Highlight', 0.9), lw=1.4,
                          extra=pill_extra(side, hexp(WHITE if dark else P['line']), 2, 4)),
            'hover': dict(borders=task_borders(side, 10, 9), r=-6, fill=cls('Highlight', 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=-6, fill=cls('NeutralText', 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, cls('Text', 0.35), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Cut-corner coffins with a double pink outline and stars inside.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a little star-filled coffin on the left; coffin buttons
def coffin_pts(cx, cy, w, h):
    """a six-sided coffin: shoulders a quarter of the way down"""
    return [(cx - w * 0.28, cy - h / 2), (cx + w * 0.28, cy - h / 2), (cx + w / 2, cy - h * 0.22), (cx + w * 0.2, cy + h / 2),
            (cx - w * 0.2, cy + h / 2), (cx - w / 2, cy - h * 0.22)]
def poly(pts): return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NEB
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 44, TRW=24 + 14, BH=32 + 2 + 12, rtop=-10,
             shadow=(26, 0.4 if dark else 0.22, 0.0 if dark else 0.08, 0 if dark else 6, WHITE if dark else (120, 20, 80)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (10 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (10 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 5, x1 - x0, 1.2, hexp(P['line'], 0.7 * a)), rect(x0, by0 + TT - 2.5, x1 - x0, 2, hexp(P['line'], a))]
        if nn == 'topleft':
            cx, cy = bx0 + 20, by0 + TT / 2 - 2
            pts = coffin_pts(cx, cy, 15, 24)
            out.append(f'<polygon points="{poly(pts)}" style="fill:{hx((30, 12, 44) if dark else (250, 220, 236))};fill-opacity:{a};stroke:{hx(P["line"])};stroke-opacity:{a};stroke-width:1.8;stroke-linejoin:miter"/>')
            for sx, sy, col in ((cx - 2, cy - 4, WHITE), (cx + 3, cy + 2, TEAL), (cx - 3, cy + 6, HOT), (cx + 1, cy - 8, WHITE)):
                out.append(f'<circle cx="{sx}" cy="{sy}" r="0.9" style="fill:{hx(col if dark else P["line"])};fill-opacity:{a}"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.35), rtop=-10, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = P['line'] if kind == 'close' else (TEAL if dark else P['link'])
        pts = poly(coffin_pts(cx, cy, 13, 18))
        G = {'close': f'M{cx-2.6},{cy-2.6} L{cx+2.6},{cy+2.6} M{cx+2.6},{cy-2.6} L{cx-2.6},{cy+2.6}', 'maximize': f'M{cx},{cy-3} L{cx},{cy+3} M{cx-3},{cy} L{cx+3},{cy}',
             'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}'}.get(kind)
        if hov or prs:
            out = [f'<polygon points="{pts}" style="fill:{hx(col)};fill-opacity:{0.8 if prs else 1};stroke:{hx(col)};stroke-width:1.6;stroke-linejoin:miter"/>']
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(P["win"])};stroke-width:1.8;stroke-linecap:round"/>')
        else:
            out = [f'<polygon points="{pts}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.6;stroke-linejoin:miter"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'), rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 6, (48, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A star-filled coffin and a double pink rule; coffin buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.casket.{P['key']}.desktop", P['name'], 'Hot-pink neon coffins full of stars.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['text']), hx(P['line']), 'casket', 'rising', 'Tilt Neon', 'dots', letter=10, size=56))

install_widget(HERE, PKG, 'org.kde.casket.constellation')
write_env(ROOT, 'Casket', 'casket', VARIANTS, 'nebula', 'dark=nebula light=shroud night=nebula day=shroud',
          lambda P: P['plasma'], widgets='org.kde.casket.constellation@120,100,360,560',
          extra={'WM_FONT': 'Tilt Neon,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
