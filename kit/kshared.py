"""Bits several themes share: env writer, widget copying, inner lines, pill indicators."""
import os, shutil
from kvec import *
from kcommon import theme_env, copy_static, SOLIDS

KIT = os.path.dirname(os.path.abspath(__file__))

def write_env(ROOT, theme, slug, variants, default, aliases, plasma_of, widgets='', extra=None):
    """variants: list of P dicts (key,id,icons,label); plasma_of(P) -> plasma style id."""
    owned = []
    for P in variants:
        owned += [f"aurorae/themes/{P['id']}", f"color-schemes/{P['id']}.colors", f"konsole/{P['id']}.colorscheme",
                  f"wallpapers/{P['id']}", f"plasma/look-and-feel/org.kde.{slug}.{P['key']}.desktop"]
    for ps in sorted({plasma_of(P) for P in variants}): owned.append(f'plasma/desktoptheme/{ps}')
    env = dict(THEME=theme, SLUG=slug, VARIANTS=' '.join(P['key'] for P in variants), DEFAULT=default, ALIASES=aliases,
               OWNED=' '.join(owned), WIDGETS=widgets)
    env.update(extra or {})
    if 'KICKOFF_ICON' not in env:   # the theme's own Application Launcher icon (kit/kicons.py)
        import kicons
        if slug in kicons.ICONS:
            os.makedirs(f'{ROOT}/assets', exist_ok=True)
            with open(f'{ROOT}/assets/{slug}-launcher.svg', 'w') as f: f.write(kicons.svg(slug))
            env['KICKOFF_ICON'] = f'assets/{slug}-launcher.svg'
    for P in variants:
        k = P['key']
        env.update({f'V_{k}_COLORS': P['id'], f'V_{k}_PLASMA': plasma_of(P), f'V_{k}_DECO': P['id'],
                    f'V_{k}_LNF': f'org.kde.{slug}.{k}.desktop', f'V_{k}_WALL': P['id'], f'V_{k}_SOLID': P.get('solid') or SOLIDS[P['id']], f'V_{k}_KONSOLE': P['id'],
                    f'V_{k}_ICONS': P['icons'], f'V_{k}_LABEL': P['label']})
    theme_env(ROOT, env)

def install_widget(HERE, PKG, wid, probe=True):
    copy_static(os.path.join(HERE, 'widgets', wid), f'{PKG}/plasma/plasmoids/{wid}')
    if probe:
        for f in ['hud.sh', 'parse.js']:
            shutil.copy(os.path.join(KIT, 'static', 'probe', f), f'{PKG}/plasma/plasmoids/{wid}/contents/code/{f}')

def inner_line(n, x, y, w_, h_, r, inset, paint, sides='ltrb'):
    """A second outline `inset` px inside the outer one (rounded corners follow r-inset)."""
    i = inset; ri = max(r - i, 0)
    if n == 'topleft': return [corner_line(x + i, y + i, w_ - i, h_ - i, ri, 'tl', paint)]
    if n == 'topright': return [corner_line(x, y + i, w_ - i, h_ - i, ri, 'tr', paint)]
    if n == 'bottomleft': return [corner_line(x + i, y, w_ - i, h_ - i, ri, 'bl', paint)]
    if n == 'bottomright': return [corner_line(x, y, w_ - i, h_ - i, ri, 'br', paint)]
    if n == 'top' and 't' in sides: return [rect(x, y + i, w_, 1, paint)]
    if n == 'bottom' and 'b' in sides: return [rect(x, y + h_ - 1 - i, w_, 1, paint)]
    if n == 'left' and 'l' in sides: return [rect(x + i, y, 1, h_, paint)]
    if n == 'right' and 'r' in sides: return [rect(x + w_ - 1 - i, y, 1, h_, paint)]
    return []

def semi(cx, cy, r, side, p_):
    k = K * r
    if side == 'l': d = f'M{cx},{cy - r} C{cx - k},{cy - r} {cx - r},{cy - k} {cx - r},{cy} C{cx - r},{cy + k} {cx - k},{cy + r} {cx},{cy + r} Z'
    elif side == 'r': d = f'M{cx},{cy - r} C{cx + k},{cy - r} {cx + r},{cy - k} {cx + r},{cy} C{cx + r},{cy + k} {cx + k},{cy + r} {cx},{cy + r} Z'
    elif side == 't': d = f'M{cx - r},{cy} C{cx - r},{cy - k} {cx - k},{cy - r} {cx},{cy - r} C{cx + k},{cy - r} {cx + r},{cy - k} {cx + r},{cy} Z'
    else: d = f'M{cx - r},{cy} C{cx - r},{cy + k} {cx - k},{cy + r} {cx},{cy + r} C{cx + k},{cy + r} {cx + r},{cy + k} {cx + r},{cy} Z'
    return path(d, p_)

def pill_extra(side, paint, th=3, inset=4, glow=None):
    """A rounded indicator pill along the screen-edge side; caps live in the corner elements.
    glow: list of (alpha, offset, height) soft bands on the inner side (class paints only)."""
    r = th / 2
    def ex(n, x, y, w_, h_):
        out = []
        if side in 'tb':
            yy = y + h_ - inset - th if side == 'b' else y + inset
            if n == ('bottom' if side == 'b' else 'top'):
                out.append(rect(x, yy, w_, th, paint))
                for a, off, hh in (glow or []):   # soft bands rising from the pill toward the icon, kept inside the element
                    gy = yy + th - hh - off if side == 'b' else yy + off
                    g0, g1 = max(gy, y), min(gy + hh, y + h_)
                    if g1 > g0: out.append(rect(x, g0, w_, g1 - g0, Paint(paint.kind, paint.val, a)))
            if n == ('bottomleft' if side == 'b' else 'topleft'): out.append(semi(x + w_, yy + r, r, 'l', paint))
            if n == ('bottomright' if side == 'b' else 'topright'): out.append(semi(x, yy + r, r, 'r', paint))
        else:
            xx = x + w_ - inset - th if side == 'r' else x + inset
            if n == ('right' if side == 'r' else 'left'): out.append(rect(xx, y, th, h_, paint))
            if n == ('topright' if side == 'r' else 'topleft'): out.append(semi(xx + r, y + h_, r, 't', paint))
            if n == ('bottomright' if side == 'r' else 'bottomleft'): out.append(semi(xx + r, y, r, 'b', paint))
        return out
    return ex

def chain(*fns):
    def ex(n, x, y, w_, h_):
        out = []
        for f in fns:
            if f: out += f(n, x, y, w_, h_)
        return out
    return ex
