"""Stitched — a cartoon zombie-girl comic: sickly mint skin, violet hair, a pink clip, chunky ink outlines, sutures
running along every seam and neck bolts for buttons. Light 'Ward' (the clinic) and dark 'Graveyard' (blue midnight)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PINK, VIOLET, MINT, INKC = (240, 70, 140), (140, 80, 200), (170, 214, 150), (24, 20, 40)
WARD = dict(key='ward', label='Ward (light)', id='StitchedWard', name='Stitched Ward', plasma='StitchedWard',
    win=(222, 236, 226), view=(240, 248, 242), surf=(204, 224, 210), header=(190, 216, 198), text=(28, 22, 48), muted=(94, 96, 120),
    accent=(132, 70, 194), selbg=(132, 70, 194), seltext=(255, 255, 255), link=(36, 106, 170), visited=(190, 56, 130), pos=(62, 140, 56),
    neu=(196, 136, 0), neg=(216, 40, 96), hover=(132, 70, 194), comp_bg=(26, 32, 58), comp_text=(214, 236, 190), icons='breeze',
    solid='#bcd8b6', ink=INKC, seam=(70, 60, 96))
GRAVE = dict(key='graveyard', label='Graveyard (dark)', id='StitchedGraveyard', name='Stitched Graveyard', plasma='StitchedGraveyard',
    win=(26, 32, 58), view=(18, 22, 42), surf=(38, 46, 78), header=(32, 40, 70), text=(214, 236, 190), muted=(132, 150, 146),
    accent=(162, 214, 92), selbg=(152, 92, 222), seltext=(255, 255, 255), link=(120, 190, 250), visited=(240, 130, 190), pos=(150, 220, 90),
    neu=(250, 200, 70), neg=(255, 90, 150), hover=(152, 92, 222), comp_bg=(222, 236, 226), comp_text=(28, 22, 48), icons='breeze-dark',
    solid='#223a6a', ink=(8, 10, 22), seam=(170, 200, 150))
VARIANTS = (WARD, GRAVE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is GRAVE:
        ansi = [((44, 52, 86), (110, 120, 150)), ((255, 90, 150), (255, 140, 186)), ((150, 220, 90), (190, 240, 140)), ((250, 200, 70), (255, 224, 140)),
                ((110, 170, 250), (160, 200, 255)), ((176, 120, 240), (206, 166, 250)), ((100, 210, 200), (150, 236, 226)), ((206, 222, 196), (255, 255, 250))]
    else:
        ansi = [((28, 22, 48), (94, 96, 120)), ((200, 30, 86), (226, 70, 120)), ((50, 120, 40), (76, 150, 60)), ((170, 110, 0), (200, 140, 20)),
                ((30, 90, 160), (60, 120, 190)), ((120, 60, 180), (150, 90, 210)), ((20, 120, 120), (40, 150, 146)), ((190, 206, 196), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: ink-outlined panels with sutures along the seams
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def stitch(x, yy, paint, tall=7, w=1.6):
    """one slanted suture crossing a seam at yy, starting near x"""
    h = tall / 2
    return path(f'M{x:.2f},{yy + h:.2f} L{x + w:.2f},{yy + h:.2f} L{x + 3 + w:.2f},{yy - h:.2f} L{x + 3:.2f},{yy - h:.2f} Z', paint)
def sutures(paint, yoff, pieces=('top',), th=1.4, tall=7):
    """a seam line with a stitch crossing it every 8 px (one per tile), in straight pieces only"""
    def ex(n, x, y, w_, h_):
        if n not in pieces: return []
        yy = y + yoff if n == 'top' else y + h_ - yoff
        out = [rect(x, yy - th / 2, w_, th, paint)]
        for k in range(int(w_ // 8)):
            out.append(stitch(x + 2 + 8 * k, yy, paint, tall))
        return out
    return ex
def stitch_bar(side, paint):
    """the focused task: a short sutured seam along the screen edge"""
    def ex(n, x, y, w_, h_):
        if side in 'tb' and n == ('bottom' if side == 'b' else 'top'):
            yy = y + h_ - 6 if side == 'b' else y + 6
            return [rect(x, yy - 1, w_, 2, paint)] + [stitch(x + 2 + 8 * k, yy, paint, 8, 2) for k in range(int(w_ // 8))]
        if side in 'lr' and n == ('right' if side == 'r' else 'left'):
            xx = x + w_ - 6 if side == 'r' else x + 6
            return [rect(xx - 1, y, 2, h_, paint)] + [rect(xx - 4, y + 3 + 8 * k, 8, 2, paint) for k in range(int(h_ // 8))]
        return []
    return ex
def look_for(P):
    dark = P is GRAVE
    INK = hexp(P['ink']); SEAM = hexp(P['seam'], 0.75)
    card = lambda r, m: dict(borders=(18, 18, 18, 18), r=r, fill=cls('Background', 0.98), line=INK, lw=2.5, margins=m,
                             extra=sutures(SEAM, 7), shadow=(18, r, 0.45 if dark else 0.2, 4, (20, 16, 40)))
    return dict(
        dialog=card(14, (20, 20, 20, 18)),
        header=dict(header=dict(borders=(16, 16, 16, 4), r=(14, 14, 0, 0), fill=cls('Background', 0.97), line=INK, lw=2.5, line_sides='ltr',
                                extra=sutures(SEAM, 4, ('bottom',)), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 4, 16, 16), r=(0, 0, 14, 14), fill=cls('Background', 0.97), line=INK, lw=2.5, line_sides='lbr',
                                extra=sutures(SEAM, 4), margins=(18, 14, 18, 18))),
        panel=dict(borders=(16, 12, 16, 12), r=12, fill=cls('Background', 0.96), line=INK, lw=2.5, margins=(14, 5, 14, 5),
                   extra=sutures(SEAM, 6), shadow=(14, 12, 0.45 if dark else 0.2, 3, (20, 16, 40))),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.98), line=INK, lw=2, margins=(12, 7, 12, 7)),
        widget=card(16, (22, 24, 22, 20)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.16)), focus=dict(r=6, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=6, fill=cls('Highlight', 0.4)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.5))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=8, fill=cls('Highlight', 0.2), extra=stitch_bar(side, hexp(PINK))),
            'hover': dict(borders=task_borders(side, 12, 10), r=8, fill=cls('Highlight', 0.13)),
            'attention': dict(borders=task_borders(side, 12, 10), r=8, fill=cls('NeutralText', 0.42)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, cls('Text', 0.35), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Ink-outlined panels with sutures along every seam.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a sutured rule, a neck bolt on the left; hex-bolt buttons
def hexagon(cx, cy, r, rot=0):
    return ' '.join(f'{cx + r * math.cos(math.radians(60 * i + rot)):.2f},{cy + r * math.sin(math.radians(60 * i + rot)):.2f}' for i in range(6))
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is GRAVE
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 14, BH=32 + 2 + 12, rtop=12,
             shadow=(24, 0.55 if dark else 0.24, 0.1, 6, (20, 16, 40)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (12 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (12 if nn == 'topright' and not mx_ else 0)
            yy = by0 + TT - 5
            out.append(rect(x0, yy - 0.8, x1 - x0, 1.6, hexp(P['seam'], a)))
            if nn == 'top':
                out.append(stitch(bx0 + 2, yy, hexp(P['seam'], a), 8, 1.8))
        if nn == 'topleft':   # a neck bolt
            cx, cy = bx0 + 22, by0 + TT / 2 - 2
            out.append(rect(cx - 9, cy - 2.5, 6, 5, hexp((150, 156, 170), a)))
            out.append(f'<polygon points="{hexagon(cx, cy, 7.5)}" style="fill:{hx((176, 182, 196))};fill-opacity:{a};stroke:{hx(P["ink"])};stroke-width:1.5"/>')
            out.append(f'<circle cx="{cx}" cy="{cy}" r="2.6" style="fill:{hx(P["ink"])};fill-opacity:{0.7 * a}"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['ink'], 1 if act else 0.5), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        body = PINK if kind == 'close' and (hov or prs) else ((196, 202, 214) if (hov or prs) else (160, 168, 184))
        if dim: body = (150, 150, 160)
        G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'maximize': f'M{cx},{cy-3.5} L{cx},{cy+3.5} M{cx-3.5},{cy} L{cx+3.5},{cy}',
             'restore': f'M{cx-3.5},{cy} L{cx+3.5},{cy}', 'minimize': f'M{cx-3.5},{cy} L{cx+3.5},{cy}'}.get(kind)
        out = [f'<polygon points="{hexagon(cx, cy, 9.5, 30)}" style="fill:{hx(body)};fill-opacity:{op};stroke:{hx(P["ink"])};stroke-opacity:{op};stroke-width:1.8;stroke-linejoin:round"/>',
               f'<circle cx="{cx}" cy="{cy}" r="5" style="fill:none;stroke:{hx(P["ink"])};stroke-opacity:{0.35 * op};stroke-width:1"/>']
        if (hov or prs) and G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(P["ink"])};stroke-width:2;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 8), (16, 16), 24, 24, 24, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A sutured rule under the title and a neck bolt; hex-bolt buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.stitched.{P['key']}.desktop", P['name'], 'Cartoon zombie comic: mint skin, violet hair and sutures.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['text']), hx(PINK), 'stitched', "it's alive", 'Creepster', 'dots', letter=3, size=64))

install_widget(HERE, PKG, 'org.kde.stitched.vitals')
write_env(ROOT, 'Stitched', 'stitched', VARIANTS, 'graveyard', 'light=ward dark=graveyard day=ward night=graveyard',
          lambda P: P['plasma'], widgets='org.kde.stitched.vitals@120,100,440,420',
          extra={'WM_FONT': 'Creepster,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
