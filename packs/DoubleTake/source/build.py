"""Double Take — a comic printed slightly off-register: flat cyan, black ink lines, a hot-pink second pass that landed
3 px off, halftone dots in the corners. Light 'Cyan' (cyan paper, black ink) and dark 'Ink' (black page, cyan lines)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PINK = (244, 92, 168)
CYANP = dict(key='cyan', label='Cyan (light)', id='DoubleTakeCyan', name='Double Take Cyan', plasma='DoubleTakeCyan',
    win=(150, 236, 234), view=(236, 252, 251), surf=(118, 226, 224), header=(70, 226, 224), text=(14, 14, 16), muted=(52, 86, 92),
    accent=(226, 60, 150), selbg=(226, 60, 150), seltext=(255, 255, 255), link=(0, 96, 140), visited=(140, 30, 110), pos=(0, 120, 70),
    neu=(190, 120, 0), neg=(204, 24, 56), hover=(226, 60, 150), comp_bg=(18, 18, 20), comp_text=(236, 250, 250), icons='breeze',
    solid='#40e0dc', ink=(14, 14, 16))
INKP = dict(key='ink', label='Ink (dark)', id='DoubleTakeInk', name='Double Take Ink', plasma='DoubleTakeInk',
    win=(18, 18, 20), view=(12, 12, 14), surf=(30, 30, 34), header=(22, 22, 26), text=(236, 250, 250), muted=(140, 160, 162),
    accent=(255, 100, 180), selbg=(255, 100, 180), seltext=(20, 0, 12), link=(70, 230, 230), visited=(255, 150, 210), pos=(90, 220, 160),
    neu=(250, 200, 70), neg=(255, 80, 100), hover=(255, 100, 180), comp_bg=(150, 236, 234), comp_text=(14, 14, 16), icons='breeze-dark',
    solid='#121214', ink=(70, 230, 230))
VARIANTS = (CYANP, INKP)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is INKP:
        ansi = [((40, 40, 46), (110, 116, 124)), ((255, 80, 110), (255, 130, 150)), ((90, 220, 160), (150, 240, 200)), ((250, 200, 70), (255, 224, 140)),
                ((90, 160, 255), (150, 196, 255)), ((255, 100, 180), (255, 160, 210)), ((70, 230, 230), (160, 245, 245)), ((214, 228, 228), (255, 255, 255))]
    else:
        ansi = [((14, 14, 16), (60, 80, 86)), ((190, 20, 50), (220, 50, 80)), ((0, 110, 60), (0, 140, 80)), ((160, 100, 0), (190, 130, 0)),
                ((20, 60, 150), (50, 90, 180)), ((190, 30, 130), (220, 60, 160)), ((0, 100, 110), (0, 130, 140)), ((190, 210, 210), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: square comic panels, ink line + a pink pass 3 px off
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def misreg(ink, pink, fill, off=3, lw=2.5):
    """the ink box sits top-left in the element, the pink box `off` px down-right of it; both square-cornered"""
    def ex(n, x, y, w_, h_):
        l = n in ('topleft', 'left', 'bottomleft'); r = n in ('topright', 'right', 'bottomright')
        t = n in ('topleft', 'top', 'topright'); b = n in ('bottomleft', 'bottom', 'bottomright')
        fw, fh = w_ - (off if r else 0), h_ - (off if b else 0)
        out = []
        if fill is not None: out.append(rect(x, y, fw, fh, fill))
        if pink is not None:
            px, py = x + (off if l else 0), y + (off if t else 0)
            if t: out.append(rect(px, y + off, x + w_ - px, lw, pink))
            if b: out.append(rect(px, y + h_ - lw, x + w_ - px, lw, pink))
            if l: out.append(rect(x + off, py, lw, y + h_ - py, pink))
            if r: out.append(rect(x + w_ - lw, py, lw, y + h_ - py, pink))
        if t: out.append(rect(x, y, fw, lw, ink))
        if b: out.append(rect(x, y + fh - lw, fw, lw, ink))
        if l: out.append(rect(x, y, lw, fh, ink))
        if r: out.append(rect(x + fw - lw, y, lw, fh, ink))
        return out
    return ex
def halftone(paint, corner='bottomright', n=4, step=3.6):
    """a little wedge of halftone dots shrinking away from a corner"""
    def ex(nm, x, y, w_, h_):
        if nm != corner: return []
        out = []
        for i in range(n):
            for j in range(n):
                k = i + j
                if k >= n: continue
                rr = 1.3 * (1 - k / n) + 0.3
                cx = x + w_ - 6 - i * step if 'right' in corner else x + 6 + i * step
                cy = y + h_ - 6 - j * step if 'bottom' in corner else y + 6 + j * step
                out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rr:.2f}" {paint.attrs()}/>')
        return out
    return ex
def look_for(P):
    dark = P is INKP
    INK, PNK = hexp(P['ink']), hexp(PINK, 0.95)
    box = lambda b, m, fill=0.97, extra=None, off=3, lw=2.5: dict(borders=b, fill=None, line=None, margins=m,
                                                                  extra=chain(misreg(INK, PNK, cls('Background', fill), off, lw), extra))
    return dict(
        dialog=dict(box((16, 16, 16, 16), (18, 18, 20, 20), extra=halftone(hexp(PINK, 0.9))), shadow=(12, 0, 0.3 if dark else 0.14, 3)),
        header=dict(header=box((14, 14, 14, 4), (16, 16, 16, 12)), footer=box((14, 4, 14, 14), (16, 12, 16, 16))),
        panel=dict(box((14, 12, 14, 12), (12, 5, 14, 7), 0.97), shadow=(10, 0, 0.25 if dark else 0.12, 2)),
        tooltip=box((10, 10, 10, 10), (12, 7, 14, 9), off=2, lw=1.5),
        widget=dict(box((18, 18, 18, 18), (22, 22, 24, 24), extra=halftone(hexp(PINK, 0.9))), shadow=(12, 0, 0.3 if dark else 0.14, 3)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(fill=cls('Highlight', 0.16)), focus=dict(line=cls('Highlight'), lw=1.5),
                      selected=dict(fill=cls('Highlight', 0.38)), **{'selected+hover': dict(fill=cls('Highlight', 0.48))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), extra=misreg(INK, PNK, cls('Highlight', 0.22), 2, 1.5)),
            'hover': dict(borders=task_borders(side, 10, 9), extra=misreg(hexp(P['ink'], 0.35), None, cls('Highlight', 0.12), 2, 1.5)),
            'attention': dict(borders=task_borders(side, 10, 9), extra=misreg(INK, PNK, cls('NeutralText', 0.45), 2, 1.5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, cls('Text', 0.35), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Square comic panels printed off-register: ink and a pink pass 3 px off.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a flat title band, a doubled rule, halftone dots; offset square buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is INKP
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 12, BH=32 + 2 + 12, rtop=0,
             shadow=(20, 0.5 if dark else 0.25, 0.0, 6, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 3, bw, 3, hexp(PINK, a)), rect(bx0, by0 + TT - 6, bw, 2.5, hexp(P['ink'], a))]
        if nn == 'topleft':   # halftone dots fading in from the left
            for i in range(6):
                for j in range(4):
                    rr = max(0.3, 2.0 - i * 0.32)
                    out.append(f'<circle cx="{bx0 + 8 + i * 5 + (2.5 if j % 2 else 0):.1f}" cy="{by0 + 8 + j * 5:.1f}" r="{rr:.2f}" style="fill:{hx(PINK)};fill-opacity:{0.9*a}"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['ink'], 1 if act else 0.4), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2 - 1, bh / 2 - 1
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        ink = P['ink']
        G = {'close': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy+3.5} M{cx+3.5},{cy-3.5} L{cx-3.5},{cy+3.5}', 'maximize': f'M{cx-3.5},{cy+3.5} L{cx-3.5},{cy-3.5} L{cx+3.5},{cy-3.5}',
             'restore': f'M{cx-3.5},{cy} L{cx+3.5},{cy}', 'minimize': f'M{cx-3.5},{cy+3.5} L{cx+3.5},{cy+3.5}'}.get(kind)
        out = [f'<rect x="{cx-7.5+2.5}" y="{cy-7.5+2.5}" width="15" height="15" style="fill:{hx(PINK)};fill-opacity:{op if (hov or prs) else 0};stroke:{hx(PINK)};stroke-opacity:{op};stroke-width:2"/>',
               f'<rect x="{cx-7.5}" y="{cy-7.5}" width="15" height="15" style="fill:{hx(P["header"] if not (hov or prs) else ink)};fill-opacity:{op};stroke:{hx(ink)};stroke-opacity:{op};stroke-width:2"/>']
        if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(ink if not (hov or prs) else P["header"])};stroke-opacity:{op};stroke-width:2;stroke-linecap:square"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (5, 7), (16, 16), 24, 24, 24, 6, (48, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A flat title band over a doubled ink-and-pink rule, halftone dots; offset square buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.doubletake.{P['key']}.desktop", P['name'], 'Flat cyan, black ink and a hot-pink pass printed off-register.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['text'] if P is CYANP else P['ink']), hx(PINK), 'DOUBLE TAKE', 'registering', 'Bungee', 'blocks', letter=3, size=60))

install_widget(HERE, PKG, 'org.kde.doubletake.now')
write_env(ROOT, 'Double Take', 'doubletake', VARIANTS, 'cyan', 'light=cyan dark=ink day=cyan night=ink',
          lambda P: P['plasma'], widgets='org.kde.doubletake.now@120,100,460,300',
          extra={'WM_FONT': 'Bungee,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
