"""Aurorae button SVGs: KWin reads each button state as a frame prefix, so the drawable element must be
named '<state>-center' (active-center, hover-center, ...). Every button also gets 'deactivated-inactive'.
Safe to run more than once."""
import copy, glob, os, sys
import xml.etree.ElementTree as ET

SVG = 'http://www.w3.org/2000/svg'
ET.register_namespace('', SVG)
ET.register_namespace('xlink', 'http://www.w3.org/1999/xlink')
STATES = ['active', 'hover', 'pressed', 'inactive', 'hover-inactive', 'pressed-inactive', 'deactivated', 'deactivated-inactive']
KINDS = ['close', 'minimize', 'maximize', 'restore', 'alldesktops', 'keepabove', 'keepbelow', 'shade', 'help', 'menu',
         'appmenu', 'alldesktops', 'keepabove']

def fix_button(path):
    tree = ET.parse(path); root = tree.getroot()
    parent = {c: p for p in root.iter() for c in p}
    byid = {e.get('id'): e for e in root.iter() if e.get('id')}
    for st in STATES:
        if st in byid and f'{st}-center' not in byid:
            byid[st].set('id', f'{st}-center'); byid[f'{st}-center'] = byid.pop(st)
    if 'deactivated-inactive-center' not in byid:
        src = byid.get('deactivated-center') or byid.get('inactive-center')
        if src is not None:
            dup = copy.deepcopy(src); dup.set('id', 'deactivated-inactive-center')
            for e in dup.iter():               # nested ids must stay unique
                if e is not dup and e.get('id'): e.set('id', e.get('id') + '-di')
            parent.get(src, root).append(dup)
    tree.write(path, xml_declaration=True, encoding='UTF-8')

def fix_theme(theme_dir):
    n = 0
    for k in set(KINDS):
        p = os.path.join(theme_dir, f'{k}.svg')
        if os.path.exists(p): fix_button(p); n += 1
    import aurorae_tidy                    # keep the title bar's top-left clear for the app icon
    aurorae_tidy.tidy_theme(theme_dir)
    return n

def fix_all(share):
    return {os.path.basename(d): fix_theme(d) for d in sorted(glob.glob(os.path.join(share, 'aurorae', 'themes', '*')))}

if __name__ == '__main__':
    for s in sys.argv[1:]: print(fix_all(s))
