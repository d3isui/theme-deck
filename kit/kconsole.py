"""Shared builder for the console-shelf themes (Kotatsu, Frontload, Quartet, Concave, Sixfold, Daydream, Monolith, Ribbon,
Reactor, Quadrant, Trident, Lunchbox, Plaza, Tandem).

Each theme's build.py describes only what makes it itself: its palettes, the title band and its trim, its window buttons,
the trim on popups and bars, its focused-task mark, its splash and its widget. Everything else — colour schemes, Konsole
colours, the Plasma style, the Aurorae decoration, the global theme, the widget install and theme.env — is done here, the
same way every other theme in the deck does it.

A theme spec S:
  name, slug, default, aliases, widget=(id, qml name, geometry), font=(family, weight, wm size, kit/fonts dir, file)
  style_desc, deco_desc, lnf_desc
  geo: TT, title_edge (top, bottom), edges (left, right), bw, spacing, title_borders, rtop (negative = chamfer), align
  band(P, active) -> rgb | (items, paint)       title band
  title_ex(P, n, active, bx0, by0, bw, bh)      trim on the decoration's pieces (not under the buttons: see aurorae_tidy)
  btn(P, kind, st, bw, bh) -> svg               window buttons (glyph() draws the usual minus / square / cross)
  pop_r, panel_r, pop_ex(P, n, x, y, w, h), panel_ex(P, n, x, y, w, h), lw
  task(P, name, side) -> dict | None            the focused / hovered / attention / minimised task look
  splash: dict(title, sub, style, letter, weight, size, accent)
"""
import os, math
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

WHITE = (255, 255, 255)

# ------------------------------------------------------------------ small helpers for the theme files
def svg_hex(c): return hx(c) if not isinstance(c, str) else c
def circ(cx, cy, r, fill, op=1.0, stroke=None, sw=1.2, sop=1.0):
    s = f';stroke:{svg_hex(stroke)};stroke-width:{sw};stroke-opacity:{sop:.2f}' if stroke is not None else ';stroke:none'
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" style="fill:{svg_hex(fill) if fill is not None else "none"};fill-opacity:{op:.2f}{s}"/>'
def rr(x, y, w_, h_, r, fill, op=1.0, stroke=None, sw=1.2, sop=1.0):
    s = f';stroke:{svg_hex(stroke)};stroke-width:{sw};stroke-opacity:{sop:.2f}' if stroke is not None else ';stroke:none'
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w_:.2f}" height="{h_:.2f}" rx="{r:.2f}" style="fill:{svg_hex(fill) if fill is not None else "none"};fill-opacity:{op:.2f}{s}"/>'
def pth(d, fill=None, op=1.0, stroke=None, sw=1.4, sop=1.0, cap='round'):
    s = (f';stroke:{svg_hex(stroke)};stroke-width:{sw};stroke-opacity:{sop:.2f};stroke-linecap:{cap};stroke-linejoin:round'
         if stroke is not None else ';stroke:none')
    return f'<path d="{d}" style="fill:{svg_hex(fill) if fill is not None else "none"};fill-opacity:{op:.2f}{s}"/>'
def lgrad(x1, y1, x2, y2, stops):
    """an inline linearGradient paint for svg strings (a <defs> rides along with the shape)"""
    gid = 'g%08x' % (abs(hash((x1, y1, x2, y2, tuple(stops)))) & 0xffffffff)
    st = ''.join(f'<stop offset="{o}" style="stop-color:{svg_hex(c)};stop-opacity:{a}"/>' for o, c, a in stops)
    return gid, f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient></defs>'

def span(n, bx0, bw, inset=12):
    """(piece name without max-, maximized?, x0, x1): a title-band piece's drawable run, clear of the rounded corners"""
    mx = n.startswith('max-'); nn = n[4:] if mx else n
    x0 = bx0 + (inset if nn == 'topleft' and not mx else 0)
    x1 = bx0 + bw - (inset if nn == 'topright' and not mx else 0)
    return nn, mx, x0, x1

RTOP = [10]   # the decoration's top corner radius while it is being built (negative: a chamfer)
def band_rect(n, bx0, by0, bw, y, h, paint, r=None, bord=1.0):
    """a strip across a title-band piece at height y..y+h that follows the rounded (or cut) top corner exactly, so trim
    runs right out to the edges without poking past the corner"""
    r = RTOP[0] if r is None else r
    mx = n.startswith('max-'); nn = n[4:] if mx else n
    if mx or nn not in ('topleft', 'topright'): return rect(bx0, y, bw, h, paint)
    def ins(t):   # how far the outline sits in from the outer edge at height t
        dy = t - by0
        if r > 0: return bord + (r - math.sqrt(max(0.0, r * r - (r - dy) ** 2)) if dy < r else 0.0)
        c = -r
        return bord + max(0.0, c - dy)
    steps = max(2, int(math.ceil(h)) + 1)
    ts = [y + h * k / (steps - 1) for k in range(steps)]
    if nn == 'topleft':
        outer = [(bx0 + ins(tt), tt) for tt in ts]
        pts = outer + [(bx0 + bw, y + h), (bx0 + bw, y)]
    else:
        outer = [(bx0 + bw - ins(tt), tt) for tt in ts]
        pts = [(bx0, y), (bx0, y + h)] + outer[::-1]
    return path('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z', paint)

def bstate(st):
    """(hover, pressed, dim, opacity) for an Aurorae button state"""
    hov, prs = st.startswith('hover'), st.startswith('pressed')
    dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
    op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1.0)
    return hov, prs, dim, op

def glyph(kind, cx, cy, s, col, op=1.0, sw=1.7):
    """the usual window-button marks, s = half-size"""
    st = f'fill:none;stroke:{svg_hex(col)};stroke-opacity:{op:.2f};stroke-width:{sw};stroke-linecap:round;stroke-linejoin:round'
    if kind == 'close':
        return f'<path d="M{cx - s:.2f},{cy - s:.2f} L{cx + s:.2f},{cy + s:.2f} M{cx + s:.2f},{cy - s:.2f} L{cx - s:.2f},{cy + s:.2f}" style="{st}"/>'
    if kind == 'minimize':
        return f'<path d="M{cx - s:.2f},{cy + s * 0.15:.2f} L{cx + s:.2f},{cy + s * 0.15:.2f}" style="{st}"/>'
    if kind == 'maximize':
        return f'<rect x="{cx - s:.2f}" y="{cy - s:.2f}" width="{2 * s:.2f}" height="{2 * s:.2f}" rx="{s * 0.2:.2f}" style="{st}"/>'
    if kind == 'restore':
        k = s * 0.7
        return (f'<rect x="{cx - s:.2f}" y="{cy - s + s * 0.6:.2f}" width="{2 * k:.2f}" height="{2 * k:.2f}" rx="{s * 0.15:.2f}" style="{st}"/>'
                f'<path d="M{cx - s + s * 0.6:.2f},{cy - s + s * 0.6:.2f} L{cx - s + s * 0.6:.2f},{cy - s:.2f} L{cx + s:.2f},{cy - s:.2f} '
                f'L{cx + s:.2f},{cy + s - s * 0.6:.2f} L{cx + 2 * k - s:.2f},{cy + s - s * 0.6:.2f}" style="{st}"/>')
    return ''

def ansi_for(P):
    """a Konsole palette from the theme's own colours, readable on its terminal background"""
    if 'ansi' in P: return P['ansi']
    v, t = P['view'], P['text']
    br = lambda c, k=0.32: mix(c, WHITE, k) if P['dark'] else mix(c, (0, 0, 0), k * 0.6)
    cols = [P.get('red', P['neg']), P.get('green', P['pos']), P.get('yellow', P['neu']), P.get('blue', P['link']),
            P.get('magenta', P['visited']), P.get('cyan', mix(P['link'], P['pos'], 0.5))]
    black = (mix(v, t, 0.16), mix(v, t, 0.45))
    white = (mix(t, v, 0.14), t) if P['dark'] else (mix(v, t, 0.25), (255, 255, 255))
    return [black] + [(c, br(c)) for c in cols] + [white]

def variant(theme, key, label, dark, **kw):
    """one palette: ids follow the deck's convention (ThemeKey), the rest are the colour roles kcommon.scheme reads"""
    tid = theme.replace(' ', '') + key[0].upper() + key[1:]
    P = dict(key=key, label=label, id=tid, name=f"{theme} {key[0].upper() + key[1:]}", plasma=tid, dark=dark,
             icons='breeze-dark' if dark else 'breeze', seltext=(255, 255, 255))
    P.update(kw)
    P.setdefault('hover', P['selbg'])
    P.setdefault('comp_bg', P['text']); P.setdefault('comp_text', P['view'])
    P.setdefault('header', mix(P['win'], P['surf'], 0.5))
    return P

# ------------------------------------------------------------------ the build
def build(HERE, ROOT, S):
    PKG = f'{ROOT}/share'
    V = S['variants']
    KON = {}
    for P in V:
        w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi_for(P),
                               bg_intense=P['surf'], fg_faint=P['muted'])

    def stylemap(P):
        return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
                'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}

    def look_for(P):
        dark = P['dark']
        L = hexp(P['line'], 1)
        lw = S.get('lw', 1.4)
        pr, br = S.get('pop_r', 10), S.get('panel_r', 10)
        shc = P.get('shadow', (0, 0, 0))
        pe = (lambda n, x, y, w_, h_: S['pop_ex'](P, n, x, y, w_, h_)) if S.get('pop_ex') else None
        be = (lambda n, x, y, w_, h_: S['panel_ex'](P, n, x, y, w_, h_)) if S.get('panel_ex') else None
        def box(b, m, r=pr):
            return dict(borders=(b,) * 4, C=S.get('C', 24), r=r, fill=cls('Background', 0.97), line=L, lw=lw, margins=m, extra=pe,
                        shadow=(16, max(abs(r), 2), 0.55 if dark else 0.2, 5, shc))
        hb = S.get('pop_b', 24)
        def head_ex(top):
            def f(n, x, y, w_, h_):
                if pe and (n.startswith('top') if top else n.startswith('bottom')): return pe(n, x, y, w_, h_)
                return []
            return f
        rp = (pr, pr, 0, 0) if pr >= 0 else (pr, pr, 0, 0)
        def task(name, side):
            t = S['task'](P, name, side) if S.get('task') else None
            if t is not None: return t
            acc = P['accent']
            return {'normal': dict(borders=task_borders(side, 10, 10)),
                    'focus': dict(borders=task_borders(side, 10, 10), r=min(br, 8), fill=hexp(acc, 0.2), extra=pill_extra(side, hexp(acc), 3, 4)),
                    'hover': dict(borders=task_borders(side, 10, 10), r=min(br, 8), fill=hexp(acc, 0.12)),
                    'attention': dict(borders=task_borders(side, 10, 10), r=min(br, 8), fill=hexp(P['neg'], 0.4)),
                    'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(P['muted'], 0.8), 2, 3))}[name]
        return dict(
            dialog=box(hb, (hb - 2,) * 4),
            header=dict(header=dict(borders=(16, 16, 16, 3), C=S.get('C', 24), r=rp, fill=cls('Background', 0.97), line=L, lw=lw,
                                    line_sides='ltr', extra=head_ex(True), margins=(18, 20, 18, 14)),
                        footer=dict(borders=(16, 3, 16, 16), C=S.get('C', 24), r=(0, 0, pr, pr), fill=cls('Background', 0.97), line=L,
                                    lw=lw, line_sides='lbr', extra=head_ex(False), margins=(18, 14, 18, 18))),
            panel=dict(borders=(18, 8, 18, 8), C=S.get('C', 24), r=br, fill=cls('Background', S.get('panel_op', 0.94)), line=L, lw=lw,
                       margins=(18, 4, 18, 4), extra=be, shadow=(12, max(abs(br), 2), 0.5 if dark else 0.18, 3, shc)),
            tooltip=dict(borders=(10, 10, 10, 10), r=max(-6, min(pr, 8)), fill=cls('Background', 0.98), line=L, lw=1.2, margins=(12, 7, 12, 7)),
            widget=box(hb + 2, (hb + 2,) * 4),
            viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                          hover=dict(r=6, fill=cls('Highlight', 0.18)), focus=dict(r=6, line=hexp(P['accent']), lw=1.4),
                          selected=dict(r=6, fill=cls('Highlight', 0.55)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.65))}),
            task_pad=(6, 4),
            tasks=task,
        )
    STYLE_SVGS = {}
    for P in V:
        STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'], S['style_desc'],
                                          stylemap(P), look_for(P))

    # ---------------------------------------------------------- aurorae
    G = S['geo']
    TT = G['title_edge'][0] + G.get('title_h', 22) + G['title_edge'][1]
    RTOP[0] = G.get('rtop', 10)
    for P in V:
        AU = f"{PKG}/aurorae/themes/{P['id']}"
        dark = P['dark']
        rtop = G.get('rtop', 10)
        g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=G.get('bord', 2), TLW=24 + G.get('tlw', 40), TRW=24 + G.get('trw', 24),
                 BH=32 + 2 + 12, rtop=rtop, C=G.get('C', 24), shadow=(22, 0.55 if dark else 0.24, 0.08, 6, P.get('shadow', (0, 0, 0))))
        def tfill(active, by0, TT_, P=P):
            b = S['band'](P, active)
            return b if isinstance(b, tuple) and len(b) == 2 and isinstance(b[0], list) else ([], hexp(b))
        ex = (lambda n, active, bx0, by0, bw, bh, P=P: S['title_ex'](P, n, active, bx0, by0, bw, bh, TT)) if S.get('title_ex') else None
        painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.5), rtop=rtop,
                           extras=ex, title_fill=tfill)
        s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
        bw = G.get('bw', 22)
        button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, lambda kind, st, bw_, bh_, P=P: S['btn'](P, kind, st, bw_, bh_), size=(bw, G.get('bh', bw)))
        aurorae_rc(AU, P['id'], rc_general(P['title_on'], P['title_off'], G.get('align', 'Center')),
                   rc_layout(g, G['title_edge'], G['edges'], G.get('title_h', 22), bw, G.get('bh', bw), G.get('spacing', 4),
                             G.get('title_borders', (48, 16))))
        aurorae_meta(AU, P['id'], P['name'], S['deco_desc'])

    fam = S['font'][0]
    sp = S['splash']
    for P in V:
        lnf(PKG, f"org.kde.{S['slug']}.{P['key']}.desktop", P['name'], S['lnf_desc'], P['id'], P['plasma'], P['id'], P['icons'],
            splash_qml(P['solid'], hx(P.get('splash_fg', P['title_on'] if P['dark'] else P['text'])), hx(P.get('splash_accent', P['accent'])),
                       sp['title'], sp['sub'], fam, sp.get('style', 'dots'), letter=sp.get('letter', 2),
                       weight=sp.get('weight', 'Font.Bold'), size=sp.get('size', 72)))

    wid, wq, geom = S['widget']
    install_widget(HERE, PKG, wid)
    write_env(ROOT, S['name'], S['slug'], V, S['default'], S['aliases'], lambda P: P['plasma'],
              widgets=f'{wid}@{geom}', extra={'WM_FONT': S['wm_font']})
    return dict(ROOT=ROOT, PKG=PKG, VARIANTS=V, KON=KON, STYLE_SVGS=STYLE_SVGS, stylemap=stylemap, TT=TT)

# ------------------------------------------------------------------ the preview (kpv) config
INTER = '/usr/share/fonts/opentype/inter/'
def title_font(S, kit):
    """the title bar's font as a static file the previewer can load (variable fonts get cut at the title weight)"""
    fam, wt, _, d, f = S['font']
    src = os.path.join(kit, 'fonts', d, f)
    if '[' not in f: return src
    out = f"/tmp/{S['slug']}_title.ttf"
    if not os.path.exists(out):
        from fontTools.ttLib import TTFont
        from fontTools.varLib.instancer import instantiateVariableFont
        tt = TTFont(src)
        axes = {a.axisTag: a.defaultValue for a in tt['fvar'].axes}
        axes['wght'] = wt
        instantiateVariableFont(tt, axes).save(out)
    return out

def preview(HERE, B, S, out, inactive_title, active_host, wprops=None, wwidth=440, wpos=(110, 90)):
    import kpv
    G = S['geo']
    kit = os.path.join(HERE, '..', 'kit')
    TF = title_font(S, kit)
    wid, wq, geom = S['widget']
    def cfg(P):
        props = dict(text=hx(P['text']), muted=hx(P['muted']), accent=hx(P['accent']), link=hx(P['link']), neutral=hx(P['neu']),
                     positive=hx(P['pos']), negative=hx(P['neg']))
        props.update((wprops or (lambda P: {}))(P))
        return dict(T=dict(fonts={'title': TF, 'ui': INTER + 'Inter-Regular.otf', 'ui_bold': INTER + 'Inter-SemiBold.otf',
                                  'mono': '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'},
                           style_svgs=B.STYLE_SVGS[P['key']], style=B.stylemap(P), aurorae=f"{B.PKG}/aurorae/themes/{P['id']}",
                           deco=dict(PL=24, PR=24, PT=16, PB=32, TT=B.TT, BL=G.get('bord', 2), BR=G.get('bord', 2), BB=G.get('bord', 2),
                                     title_size=G.get('title_size', 16), title_active=P['title_on'], title_inactive=P['title_off'],
                                     edge_right=G['edges'][1], edge_left=G['edges'][0], spacing=G.get('spacing', 4), bw=G.get('bw', 22),
                                     widths={}, btn_y=G['title_edge'][0], menu_w=G.get('title_borders', (48, 16))[0],
                                     right_buttons=['close', 'maximize', 'minimize'], align=G.get('align', 'Center').lower(),
                                     demo_states={'close': 'hover'}),
                           icon_cols=S.get('icon_cols', [P['accent'], P['link'], P['neg'], P['pos']]), user='you', field_r=6),
                    widgets=[(f'{HERE}/widgets/{wid}/contents/ui/{wq}.qml', props, wwidth, wpos[0], wpos[1], True, 22)],
                    inactive=(700, 640, 780, 380, inactive_title), active=(1460, 200, 1000, 540, 'Konsole', 'you', active_host))
    kpv.run(B, out, cfg)
