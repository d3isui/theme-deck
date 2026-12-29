"""Writers shared by every theme: colour schemes, Konsole, Aurorae metadata,
global themes, wallpapers, the installer's theme.env."""
import os, json, shutil, io
from PIL import Image

def w(p, text):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        f.write(text)

def c(t): return '%d,%d,%d' % tuple(t[:3])
def hx(t): return '#%02x%02x%02x' % tuple(t[:3])
def mix(a, b, t): return tuple(int(round(a[i] * (1 - t) + b[i] * t)) for i in range(3))

def _group(name, bg, alt, fg, inactive, active, link, visited, neg, neu, pos, focus, hover):
    return f"""[{name}]
BackgroundAlternate={c(alt)}
BackgroundNormal={c(bg)}
DecorationFocus={c(focus)}
DecorationHover={c(hover)}
ForegroundActive={c(active)}
ForegroundInactive={c(inactive)}
ForegroundLink={c(link)}
ForegroundNegative={c(neg)}
ForegroundNeutral={c(neu)}
ForegroundNormal={c(fg)}
ForegroundPositive={c(pos)}
ForegroundVisited={c(visited)}
"""

def scheme(P, sid, name, contrast=4):
    """P: win view surf header text muted accent selbg seltext link visited pos neu neg
    optional: focus hover comp_bg comp_text tip_bg btn_bg header_text"""
    focus = P.get('focus', P['accent']); hover = P.get('hover', P['accent'])
    base = dict(link=P['link'], visited=P['visited'], neg=P['neg'], neu=P['neu'], pos=P['pos'], focus=focus, hover=hover)
    g = lambda n, bg, alt, fg=P['text'], ina=P['muted'], act=P['accent'], **kw: _group(n, bg, alt, fg, ina, act, **{**base, **kw})
    st = P['seltext']; sb = P['selbg']
    parts = [
        "[ColorEffects:Disabled]\nColor=56,56,56\nColorAmount=0\nColorEffect=0\nContrastAmount=0.65\nContrastEffect=1\nIntensityAmount=0.1\nIntensityEffect=2\n",
        "[ColorEffects:Inactive]\nChangeSelectionColor=true\nColor=112,111,110\nColorAmount=0.025\nColorEffect=2\nContrastAmount=0.1\nContrastEffect=2\nEnable=false\nIntensityAmount=0\nIntensityEffect=0\n",
        g('Colors:Button', P.get('btn_bg', P['surf']), mix(P.get('btn_bg', P['surf']), P['text'], 0.05)),
        g('Colors:Complementary', P.get('comp_bg', (20, 20, 22)), mix(P.get('comp_bg', (20, 20, 22)), (255, 255, 255), 0.05),
          fg=P.get('comp_text', (235, 235, 235)), ina=mix(P.get('comp_text', (235, 235, 235)), P.get('comp_bg', (20, 20, 22)), 0.4)),
        g('Colors:Header', P['header'], P['win'], fg=P.get('header_text', P['text'])),
        g('Colors:Header][Inactive', P['header'], P['win'], fg=P['muted']),
        g('Colors:Selection', sb, mix(sb, (0, 0, 0), 0.1), fg=st, ina=mix(sb, st, 0.7), act=st,
          link=st, visited=mix(sb, st, 0.7), neg=st, neu=st, pos=st),
        g('Colors:Tooltip', P.get('tip_bg', P['win']), P['surf']),
        g('Colors:View', P['view'], mix(P['view'], P['text'], 0.035)),
        g('Colors:Window', P['win'], P['surf']),
        f"[General]\nColorScheme={sid}\nName={name}\nshadeSortColumn=true\n",
        f"[KDE]\ncontrast={contrast}\n",
        f"[WM]\nactiveBackground={c(P['header'])}\nactiveBlend={c(P['accent'])}\nactiveForeground={c(P['text'])}\n"
        f"inactiveBackground={c(P['header'])}\ninactiveBlend={c(P['muted'])}\ninactiveForeground={c(P['muted'])}\n",
    ]
    return '\n'.join(parts)

def konsole(path, desc, bg, fg, ansi, bg_intense=None, fg_faint=None, fg_intense=None):
    K = {'Background': bg, 'BackgroundIntense': bg_intense or bg, 'BackgroundFaint': bg,
         'Foreground': fg, 'ForegroundIntense': fg_intense or fg, 'ForegroundFaint': fg_faint or mix(fg, bg, 0.4)}
    for i, (n, b) in enumerate(ansi):
        K[f'Color{i}'] = n; K[f'Color{i}Intense'] = b; K[f'Color{i}Faint'] = mix(n, bg, 0.45)
    t = ''.join(f'[{k}]\nColor={c(v)}\n\n' for k, v in K.items())
    t += (f"[General]\nAnchor=0.5,0.5\nBlur=false\nColorRandomization=false\nDescription={desc}\nFillStyle=Tile\n"
          "Opacity=1\nWallpaper=\nWallpaperFlipType=NoFlip\nWallpaperOpacity=1\n")
    w(path, t)
    return K

def desktoptheme_meta(d, tid, name, desc, blur=False):
    w(f'{d}/metadata.json', json.dumps({"KPlugin": {"Authors": [{"Name": name}], "Description": desc, "Id": tid,
        "License": "CC-BY-SA-4.0", "Name": name, "Version": "1.0"}, "X-Plasma-API-Minimum-Version": "6.0"}, indent=2) + '\n')
    on = 'true' if blur else 'false'
    w(f'{d}/plasmarc', f"[ContrastEffect]\nenabled={on}\ncontrast=0.9\nintensity=1.2\nsaturation=1.6\n\n"
                       f"[BlurBehindEffect]\nenabled={on}\n\n[AdaptiveTransparency]\nenabled=false\n")

def aurorae_meta(d, aid, name, comment):
    w(f'{d}/metadata.desktop', f"""[Desktop Entry]
Name={name}
Comment={comment}
X-KDE-PluginInfo-Author={name}
X-KDE-PluginInfo-Name={aid}
X-KDE-PluginInfo-Version=1.0
X-KDE-PluginInfo-License=CC-BY-SA-4.0
X-KDE-PluginInfo-EnabledByDefault=true
""")
    w(f'{d}/metadata.json', json.dumps({"KPlugin": {"Authors": [{"Name": name}], "Id": aid, "Name": name,
        "Description": comment, "License": "CC-BY-SA-4.0", "Version": "1.0"}}, indent=2) + '\n')

def aurorae_rc(d, aid, general, layout):
    g = '\n'.join(f'{k}={v}' for k, v in general.items())
    l = '\n'.join(f'{k}={v}' for k, v in layout.items())
    w(f'{d}/{aid}rc', f'[General]\n{g}\n\n[Layout]\n{l}\n')

def button_svgs(d, kinds, states, draw, size=(22, 22), widths=None):
    """draw(kind, state, w, h) -> inner svg for a w x h box at origin."""
    widths = widths or {}
    for kind in kinds:
        bw = widths.get(kind, size[0]); bh = size[1]
        parts = []
        for i, st in enumerate(states):
            ox = i * (bw + 6)
            inner = draw(kind, st, bw, bh)
            parts.append(f'<g id="{st}"><rect x="{ox}" y="0" width="{bw}" height="{bh}" style="fill:#000000;fill-opacity:0;stroke:none"/>'
                         f'<g transform="translate({ox},0)">{inner}</g></g>')
        W = len(states) * (bw + 6)
        w(f'{d}/{kind}.svg', '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" '
          f'xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{bh}" viewBox="0 0 {W} {bh}">\n'
          + '\n'.join(parts) + '\n</svg>\n')

BUTTON_STATES = ['active', 'hover', 'pressed', 'inactive', 'hover-inactive', 'pressed-inactive', 'deactivated']
BUTTON_KINDS = ['close', 'minimize', 'maximize', 'restore', 'alldesktops', 'keepabove', 'keepbelow', 'shade', 'help']

def lnf(pkg, lid, name, desc, colors, plasma, deco, icons, splash_qml, assets=None):
    L = f'{pkg}/plasma/look-and-feel/{lid}'
    w(f'{L}/metadata.json', json.dumps({"KPackageStructure": "Plasma/LookAndFeel",
        "KPlugin": {"Authors": [{"Name": name}], "Description": desc, "Id": lid, "License": "CC-BY-SA-4.0",
                    "Name": name, "Version": "1.0"}, "X-Plasma-APIVersion": "2"}, indent=2) + '\n')
    w(f'{L}/contents/defaults', f"""[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme={colors}

[kdeglobals][Icons]
Theme={icons}

[plasmarc][Theme]
name={plasma}

[kcminputrc][Mouse]
cursorTheme=breeze_cursors

[kwinrc][WindowSwitcher]
LayoutName=org.kde.breeze.desktop

[kwinrc][DesktopSwitcher]
LayoutName=org.kde.breeze.desktop

[kwinrc][org.kde.kdecoration2]
library=org.kde.kwin.aurorae
theme=__aurorae__svg__{deco}
""")
    w(f'{L}/contents/splash/Splash.qml', splash_qml)
    for rel, img in (assets or {}).items():
        p = f'{L}/contents/splash/{rel}'
        os.makedirs(os.path.dirname(p), exist_ok=True)
        img.save(p)
    return L

SOLIDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'solids.json')))
def wallpaper(pkg, wid, name, make):
    """Themes ship no wallpaper images: the desktop gets one solid colour (kit/solids.json, the main colour of the
    wallpaper this theme used to have). `make` is kept so the old image can still be drawn by hand if wanted."""
    shutil.rmtree(f'{pkg}/wallpapers/{wid}', ignore_errors=True)
    if os.path.isdir(f'{pkg}/wallpapers') and not os.listdir(f'{pkg}/wallpapers'): os.rmdir(f'{pkg}/wallpapers')
    return SOLIDS[wid]

def theme_env(root, env):
    """theme.env plus the shared installer scripts and the theme's panel layout (layout.js)."""
    import layouts
    env = dict(env)
    slug = env.get('SLUG')
    if slug in layouts.FLAVOR:
        for f in ('layout.js', 'layout1.js', 'layout2.js'):
            if os.path.exists(os.path.join(root, f)): os.remove(os.path.join(root, f))
        for st in (1, 2): w(f'{root}/layout{st}.js', layouts.js(slug, st))
        env['LAYOUT_STYLE_DEFAULT'] = str(layouts.FLAVOR[slug]['default'])
        if layouts.FLAVOR[slug].get('buttons'): env['LAYOUT_BUTTONS'] = '|'.join(layouts.FLAVOR[slug]['buttons'])
    if not env.get('KICKOFF_ICON'):   # the theme's own Application Launcher icon (kit/kicons.py)
        import kicons
        if slug in kicons.ICONS:
            os.makedirs(f'{root}/assets', exist_ok=True)
            with open(f'{root}/assets/{slug}-launcher.svg', 'w') as f: f.write(kicons.svg(slug))
            env['KICKOFF_ICON'] = f'assets/{slug}-launcher.svg'
    kit = os.path.dirname(os.path.abspath(__file__))
    static = os.path.join(kit, 'static')
    fnt = layouts.CLOCK_FONTS.get(env.get('SLUG'))
    if fnt:
        env['CLOCK_FONT'] = fnt[0]; env['CLOCK_WEIGHT'] = str(fnt[1])
        src = os.path.join(kit, 'fonts', fnt[3])
        if os.path.isdir(src):          # a source rebuild inside a package keeps the fonts already there
            shutil.rmtree(os.path.join(root, 'fonts'), ignore_errors=True); shutil.copytree(src, os.path.join(root, 'fonts'))
    import aurorae_fix
    aurorae_fix.fix_all(os.path.join(root, 'share'))
    for f in ('install.sh', 'uninstall.sh', 'layout.sh', 'fonts.sh'):
        shutil.copy(os.path.join(static, f), os.path.join(root, f))
        os.chmod(os.path.join(root, f), 0o755)
    lines = []
    for k, v in env.items():
        v = str(v).replace("'", "'\\''")
        lines.append(f"{k}='{v}'")
    w(f'{root}/theme.env', '# read by install.sh / uninstall.sh\n' + '\n'.join(lines) + '\n')

def copy_static(src, dst):
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(src, dst)
