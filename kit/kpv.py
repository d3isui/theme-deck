"""Shared preview runner: renders each variant's mockup, widget PNGs via QML, crops."""
import os, json, subprocess
from kpreview import Mock
from kcommon import hx

KIT = os.path.dirname(os.path.abspath(__file__))
DEMO = '/tmp/demo.json'

def render_qml(qml, props, out, width, bg='#00000000'):
    pj = out + '.json'
    json.dump(props, open(pj, 'w'))
    r = subprocess.run(['python3', f'{KIT}/qtest/render.py', qml, pj, out, str(width), bg], capture_output=True, text=True)
    if r.returncode or 'QML ERROR' in r.stdout:
        raise SystemExit(f'QML render failed for {qml}:\n{r.stdout}\n{r.stderr}')

def _env(root):
    import re, shlex
    d = {}
    for line in open(os.path.join(root, 'theme.env')):
        mm = re.match(r"^(\w+)=(.*)$", line.strip())
        if mm: d[mm.group(1)] = (shlex.split(mm.group(2)) or [''])[0]
    return d

def bars(B, P, m, c):
    """the theme's real bar layout (layouts.py), drawn with Plasma's sizing rules"""
    import kbar, layouts
    e = _env(B.ROOT)
    pb = m.T['style_svgs']['widgets/panel-background.svg']
    style = kbar.scheme_style(f"{B.PKG}/color-schemes/{P['id']}.colors")
    kick = os.path.join(B.ROOT, e['KICKOFF_ICON']) if e.get('KICKOFF_ICON') else None
    b = kbar.Bar(m.base, os.path.dirname(os.path.dirname(pb)), style, kick)
    for p in layouts.panels(e['SLUG']): b.draw(p)

def fontcards(B, outdir, cfg, width=448):
    """For the picker's font preview: each variant's active window (real decoration and buttons, no title text) over the
    theme's desktop colour, exactly `width` px wide, plus where the title sits. The picker draws the title live, in the
    theme's own font file."""
    from PIL import ImageFont
    for P in B.VARIANTS:
        fontcard_one(B, P, dict(cfg(P)['T']), outdir, width)

def fontcard_one(B, P, T, outdir, width=448):
    os.makedirs(outdir, exist_ok=True)
    if True:
        T = dict(T); T['P'] = P
        T['deco'] = A = dict(T['deco']); A['demo_states'] = {}; halo = A.get('halo'); A['halo'] = None
        from kcommon import SOLIDS
        T['wall'] = P.get('solid') or SOLIDS.get(P['id'], '#808080')
        m = Mock(T)
        cw = width - A['PL'] - A['PR'] - A['BL'] - A['BR']; ch = 128
        cx, cy = 200 + A['PL'] + A['BL'], 200 + A['PT'] + A['TT']
        K = B.KON[P['id']]
        def body(mm, x, y, w_, h_):
            d = mm.d; f = mm.font('mono', 15); fg, C = K['Foreground'], lambda i: K[f'Color{i}']
            d.rectangle((x, y, x + w_ - 1, y + h_ - 1), fill=K['Background'])
            rows = [[('you', C(2)), ('@', fg), ('deck', C(6)), (' ~ ', C(4)), ('❯ ', C(5)), ('ls', fg)],
                    [('fonts/  ', C(4)), ('notes.md  ', fg), ('title.png', C(3))],
                    [('[ok] ', C(2)), ('theme fonts loaded', K['ForegroundFaint'])],
                    [('you', C(2)), ('@', fg), ('deck', C(6)), (' ~ ', C(4)), ('❯ ', C(5)), ('█', fg)]]
            for i, r in enumerate(rows):
                xx = x + 14
                for t, col in r:
                    d.text((xx, y + 10 + i * 27), t, font=f, fill=col); xx += d.textlength(t, font=f)
        m.window(cx, cy, cw, ch, True, '', body)
        L = m.last_title; x0, y0, fw, fh = L['frame']
        box = (x0, y0, x0 + fw, y0 + fh)
        m.base.crop(box).save(f"{outdir}/fontcard_{P['key']}.png")
        col = L['colour']; col = '#%02x%02x%02x' % tuple(col[:3]) if not isinstance(col, str) else col
        meta = dict(w=fw, h=fh, bandY=L['band_y'] - y0, bandH=L['band_h'], left=L['left'] - x0, right=L['right'] - x0,
                    centre=L['centre'] - x0, align=L['align'], colour=col, previewSize=L['size'],
                    halo=('#%02x%02x%02x%02x' % (halo[3], halo[0], halo[1], halo[2])) if halo else '')
        json.dump(meta, open(f"{outdir}/fontcard_{P['key']}.json", 'w'), separators=(',', ':'))

def run(B, outdir, cfg):
    if os.environ.get('FONTCARDS'):
        return fontcards(B, outdir, cfg)
    """cfg(P) -> dict with T (Mock dict sans P/wall), widgets [(qml, props, width, x, y, framed, pad)],
    inactive (x,y,w,h,title), active (x,y,w,h,title,user,host), popup_x, tooltip (idx or None)."""
    os.makedirs(outdir, exist_ok=True)
    demo = json.load(open(DEMO)) if os.path.exists(DEMO) else {}
    smalls = {}
    for P in B.VARIANTS:
        c = cfg(P)
        T = dict(c['T']); T['P'] = P
        wp = f"{B.PKG}/wallpapers/{P['wall_id'] if 'wall_id' in P else P['id']}/contents/images/3440x1440.png"
        if not os.path.exists(wp):   # themes have a solid background now
            from kcommon import SOLIDS
            wp = P.get('solid') or SOLIDS.get(P['id'], '#808080')
        T.setdefault('wall', wp)
        m = Mock(T)
        for i, (qml, props, width, x, y, framed, pad) in enumerate(c.get('widgets', [])):
            png = f"{outdir}/w{i}_{P['key']}.png"
            pr = dict(demo); pr.update(props)
            render_qml(qml, pr, png, width, c.get('widget_bg', '#00000000'))
            m.widget_png(png, x, y, framed=framed, pad=pad)
        if c.get('before_windows'): c['before_windows'](m)
        x, y, w_, h_, t = c['inactive']
        m.window(x, y, w_, h_, False, t, lambda mm, a, b, cc, dd: mm.files(a, b, cc, dd))
        x, y, w_, h_, t, u, hst = c['active']
        m.window(x, y, w_, h_, True, t, lambda mm, a, b, cc, dd: mm.terminal(a, b, cc, dd, B.KON[P['id']], u, hst))
        bars(B, P, m, c)
        if c.get('after'): c['after'](m)
        small = m.save(f"{outdir}/preview_{P['key']}.png")
        small.save(f"{outdir}/preview_{P['key']}_half.png")
        ax, ay = c['active'][0], c['active'][1]
        m.base.crop((ax - 60, ay - 90, ax + 1040, ay + 320)).save(f"{outdir}/crop_win_{P['key']}.png")
        m.base.crop(c.get('bar_crop', (0, 820, 1100, 1440))).save(f"{outdir}/crop_bar_{P['key']}.png")
        smalls[P['key']] = small
    return smalls
