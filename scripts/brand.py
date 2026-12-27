"""Local brand checks and release export. Standard library, Python 3.9+."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Links(HTMLParser):
    def __init__(self, page, root):
        super().__init__()
        self.page, self.root = page, root

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href', 'src') and value and not value.startswith('#'):
                target = (self.page.parent / value.split('#')[0]).resolve()
                require(self.root in target.parents and target.is_file(), f'{self.page}: {value}')


def validate(root):
    require(root.is_dir(), str(root))
    paths = sorted(root.rglob('*'))
    for p in paths:
        require(not p.is_symlink() and not p.name.startswith('.'), str(p))
    files = [p for p in paths if p.is_file()]
    for name in ['BRAND-GUIDE.md', 'logo/usage-guidelines.md', 'examples/brand-sheet.html',
                 'products/naming-system.md']:
        require((root / name).is_file(), name)
    for p in files:
        if p.suffix == '.svg':
            svg = ET.parse(p).getroot()
            require(svg.tag.endswith('}svg') and svg.get('viewBox'), str(p))
            ids = {el.get('id') for el in svg.iter()}
            for el in svg.iter():
                require(not el.tag.endswith('}script'), str(p))
                for attr, val in el.attrib.items():
                    if attr.endswith('href'):
                        require(val.startswith('#') and val[1:] in ids, str(p))
        if p.suffix == '.html':
            Links(p, root).feed(p.read_text(encoding='utf-8'))
    css = (root / 'tokens/design-tokens.css').read_text()
    data = json.loads((root / 'tokens/design-tokens.json').read_text())
    for group, tokens in data.items():
        if group == 'type':
            continue
        for k, token in tokens.items():
            if token.get('$type') == 'color':
                require('--%s-%s: %s;' % (group, k, token['$value']['hex']) in css, k)
    for href in re.findall(r'url\(([^)]+)\)', css):
        target = (root / 'tokens' / href.strip("'\"")).resolve()
        require(root in target.parents and target.is_file(), href)
    if root.parent.name == 'activi-ai' or root.parent.parent.name == 'activi-ai':
        for key in ['display'] + [f'h{i}' for i in range(1, 7)]:
            style = data['type'][key]
            require(style['family']['$value'] == 'Outfit' and style['weight']['$value'] == 570, key)
            require(f'--{key}-weight: 570;' in css and f'--{key}-family: "Outfit"' in css, key)
        for slug, name in [('macass', 'MacAss'), ('i-ass', 'I-Ass'),
                           ('agent-builder', 'Agent Builder'), ('activi-voice', 'Voice')]:
            require(name in (root / 'products' / (slug + '.html')).read_text(), name)
        for name in ['a-verlauf', 'a-ai-verlauf', 'wortmarke-activi-ai']:
            require((root / 'logo' / (name + '.svg')).is_file(), name)
    print(root.relative_to(ROOT), len(files), 'files OK')
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['list', 'check', 'export'])
    parser.add_argument('brand', nargs='?', default='activi/activi-ai')
    parser.add_argument('--concept')
    args = parser.parse_args()
    if args.command == 'list':
        for guide in sorted(ROOT.glob('brands/*/*/approved/BRAND-GUIDE.md')):
            print(guide.parent.parent.relative_to(ROOT / 'brands'))
        return
    slug = r'[a-z0-9][a-z0-9.-]*'
    require(re.fullmatch(slug + '/' + slug, args.brand), 'company/brand required')
    root = ROOT / 'brands' / args.brand / 'approved'
    if args.concept:
        require(args.command == 'check' and re.fullmatch(slug, args.concept), 'check only')
        root = root.parent / 'concepts' / args.concept
    require(root.resolve() == root, 'No symlinked roots')
    files = validate(root)
    if args.command == 'export':
        dest = ROOT / 'dist' / (args.brand.replace('/', '--') + '.zip')
        require(not dest.parent.is_symlink(), 'Invalid dist')
        dest.parent.mkdir(exist_ok=True)
        with zipfile.ZipFile(dest, 'x', zipfile.ZIP_DEFLATED) as z:
            for p in files:
                z.write(p, p.relative_to(root))
        with zipfile.ZipFile(dest) as z:
            require(z.testzip() is None and len(z.namelist()) == len(files), 'ZIP')
        print(dest)


if __name__ == '__main__':
    main()
