"""Structural checks for a built theme package (argv: package root)."""
import re, sys, os, json, glob, re, shlex, subprocess
import xml.etree.ElementTree as ET
NS = '{http://www.w3.org/2000/svg}'
root = sys.argv[1]; share = f'{root}/share'
errs = []
def err(m): errs.append(m)

for f in glob.glob(share + '/**/*.json', recursive=True):
    try: json.load(open(f))
    except Exception as e: err(f'json {f}: {e}')

def ids(f):
    r = ET.parse(f).getroot(); out = {}
    for n in r:
        if n.tag in (NS + 'style', NS + 'defs'): continue
        rr = n if n.tag == NS + 'rect' else n.find(NS + 'rect')
        if n.get('id') is None or rr is None: continue
        out[n.get('id')] = (float(rr.get('width')), float(rr.get('height')))
    return out
PARTS = 'topleft top topright left center right bottomleft bottom bottomright'.split()
HINTS = ['hint-left-margin', 'hint-top-margin', 'hint-right-margin', 'hint-bottom-margin']
NEED = {'dialogs/background.svg': [''], 'widgets/panel-background.svg': ['', 'north', 'south', 'east', 'west'],
        'widgets/tooltip.svg': [''], 'widgets/background.svg': [''], 'widgets/plasmoidheading.svg': ['header', 'footer'],
        'widgets/viewitem.svg': ['normal', 'hover', 'focus', 'selected', 'selected+hover'],
        'widgets/tasks.svg': [f'{l}{n}' for n in ['normal', 'focus', 'hover', 'attention', 'minimized'] for l in ['', 'south-', 'north-', 'east-', 'west-']]}
for dt in glob.glob(f'{share}/plasma/desktoptheme/*'):
    for rel, pres in NEED.items():
        f = f'{dt}/{rel}'
        if not os.path.exists(f): err(f'missing {f}'); continue
        if subprocess.run(['xmllint', '--noout', f], capture_output=True).returncode: err(f'xml {f}')
        e = ids(f)
        for p in pres:
            pp = p + '-' if p else ''
            for part in PARTS + HINTS:
                if pp + part not in e: err(f'{rel}: missing {pp + part}')
            if all(pp + x in e for x in PARTS):
                g = lambda n: e[pp + n]
                if not (g('topleft')[1] == g('top')[1] == g('topright')[1] and g('bottomleft')[1] == g('bottom')[1] == g('bottomright')[1]
                        and g('topleft')[0] == g('left')[0] == g('bottomleft')[0] and g('topright')[0] == g('right')[0] == g('bottomright')[0]):
                    err(f'{rel}: {p} inconsistent border sizes')
        if 'shadow-topleft' in e:
            for part in PARTS + HINTS:
                if 'shadow-' + part not in e: err(f'{rel}: missing shadow-{part}')
for au in glob.glob(f'{share}/aurorae/themes/*'):
    aid = os.path.basename(au)
    for f in ['decoration.svg', f'{aid}rc', 'metadata.desktop', 'close.svg', 'minimize.svg', 'maximize.svg', 'restore.svg']:
        if not os.path.exists(f'{au}/{f}'): err(f'aurorae {aid}: missing {f}')
    e = ids(f'{au}/decoration.svg')
    for pre in ['decoration', 'decoration-inactive', 'decoration-maximized', 'decoration-maximized-inactive']:
        for part in PARTS:
            if f'{pre}-{part}' not in e: err(f'aurorae {aid}: missing {pre}-{part}')
    rc = open(f'{au}/{aid}rc').read()
    lay = dict(re.findall(r'^(\w+)=(.*)$', rc.split('[Layout]')[1], re.M))
    tt = int(lay['TitleEdgeTop']) + int(lay['TitleHeight']) + int(lay['TitleEdgeBottom']) + int(lay['PaddingTop'])
    if abs(e['decoration-top'][1] - tt) > 0.5: err(f'aurorae {aid}: top {e["decoration-top"][1]} != {tt}')
    for b in glob.glob(f'{au}/*.svg'):
        if b.endswith('decoration.svg'): continue
        bi = ids(b)
        # KWin reads each button state as a frame prefix: the drawable part is '<state>-center'
        if 'active-center' not in bi: err(f'{b}: no active-center')
        bare = set(bi) & {'active', 'hover', 'pressed', 'inactive', 'hover-inactive', 'pressed-inactive', 'deactivated'}
        if bare: err(f'{b}: state ids without -center: {sorted(bare)}')
    for b in glob.glob(f'{au}/*.svg'):
        if subprocess.run(['xmllint', '--noout', b], capture_output=True).returncode: err(f'xml {b}')

# theme.env consistency
env = {}
for line in open(f'{root}/theme.env'):
    m = re.match(r"^(\w+)='(.*)'$", line.strip())
    if m: env[m.group(1)] = m.group(2)
for v in env['VARIANTS'].split():
    chk = {'COLORS': f'color-schemes/{{}}.colors', 'PLASMA': 'plasma/desktoptheme/{}', 'DECO': 'aurorae/themes/{}',
           'LNF': 'plasma/look-and-feel/{}', 'KONSOLE': 'konsole/{}.colorscheme'}
    for k, pat in chk.items():
        val = env.get(f'V_{v}_{k}')
        if not val: err(f'env V_{v}_{k} missing'); continue
        if not os.path.exists(f'{share}/' + pat.format(val)): err(f'env V_{v}_{k}={val}: {pat.format(val)} missing')
for p in env['OWNED'].split():
    if p.startswith('wallpapers/'): continue   # listed only so old wallpaper folders get cleaned up
    if not os.path.exists(f'{share}/{p}'): err(f'OWNED {p} missing')
if os.path.isdir(f'{share}/wallpapers'): err('wallpaper images are no longer shipped')
for v in env['VARIANTS'].split():
    if not re.fullmatch(r'#[0-9a-f]{6}', env.get(f'V_{v}_SOLID', '')): err(f'V_{v}_SOLID missing')
for st in (1, 2):
    if not os.path.exists(os.path.join(os.path.dirname(share), f'layout{st}.js')): err(f'layout{st}.js missing')
if env.get('LAYOUT_STYLE_DEFAULT') not in ('1', '2'): err('LAYOUT_STYLE_DEFAULT missing')
for spec in env.get('WIDGETS', '').split():
    wid = spec.split('@')[0]
    if not os.path.exists(f'{share}/plasma/plasmoids/{wid}/metadata.json'): err(f'widget {wid} missing')
    for q in glob.glob(f'{share}/plasma/plasmoids/{wid}/contents/ui/*.qml'):
        for imp in re.findall(r'import "([^"]+)"', open(q).read()):
            if not os.path.exists(os.path.join(os.path.dirname(q), imp)): err(f'{q}: import {imp} missing')
if env.get('KICKOFF_ICON') and not os.path.exists(f"{root}/{env['KICKOFF_ICON']}"): err('kickoff icon missing')
print(os.path.basename(root), 'OK' if not errs else f'{len(errs)} problems')
for e in errs[:30]: print('  -', e)
sys.exit(1 if errs else 0)
