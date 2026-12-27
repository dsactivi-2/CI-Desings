"""Offline brand checks. Run with Python 3.12 from the repository root."""
import json
import re
import sys
import xml.etree.ElementTree as ET

from brand import ROOT, validate, require


def kits():
    root = ROOT / 'brands'
    for path in sorted(root.rglob('*')):
        require(not path.is_symlink(), str(path))
    packages = sorted(root.glob('*/*/approved')) + sorted(root.glob('*/*/concepts/*'))
    for suffix in ['approved', 'concepts/hermes-gpt-6.3-astra']:
        require(root / 'activi/activi-ai' / suffix in packages, suffix)
    return packages


def luminance(value):
    rgb = [v / 255 for v in bytes.fromhex(value.removeprefix('#'))]
    require(len(rgb) == 3, value)
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
    return sum(a * b for a, b in zip(linear, [.2126, .7152, .0722])) + .05


def contrast(a, b):
    x, y = sorted(map(luminance, [a, b]))
    return y / x


def design(root):
    validate(root)
    tokens = json.loads((root / 'tokens/design-tokens.json').read_text())
    css = (root / 'tokens/design-tokens.css').read_text()
    for mode in ['light', 'dark']:
        section = css.split('[data-theme="' + mode + '"]', 1)[1].split('}', 1)[0]
        colors = {k: v['$value']['hex'] for k, v in tokens[mode].items()}
        for key, value in colors.items():
            require(f'--{key}: {value};' in section, mode + ':' + key)
        pairs = [(k, bg) for bg in ('surface', 'bg') for k in
                 ('text', 'muted', 'highlight', 'alternative', 'success', 'error', 'warning', 'info')]
        ratios = {(k, bg): contrast(colors[k], colors[bg]) for k, bg in pairs + [('onAction', 'action')]}
        for pair, ratio in ratios.items():
            require(ratio >= 4.5, f'{mode}: {pair} {ratio:.2f}')
        print(mode, 'minimum contrast %.2f:1' % min(ratios.values()))
    for font in root.glob('fonts/*.woff2'):
        require(font.read_bytes()[:4] == b'wOF2', str(font))
        require(font.with_name(font.stem + '-LICENSE.txt').stat().st_size > 0, font.stem)
    for path in root.rglob('*.svg'):
        svg = ET.parse(path).getroot()
        box = list(map(float, svg.get('viewBox').split()))
        require(len(box) == 4 and min(box[2:]) > 0, path)
        ids = {el.get('id') for el in svg.iter()}
        for el in svg.iter():
            require(el.tag.split('}')[-1] not in ('foreignObject', 'image', 'script'), path)
            for attr, value in el.attrib.items():
                require(not attr.lower().startswith('on'), path)
                for ref in re.findall(r'url\(([^)]+)\)', value):
                    require(ref.startswith('#') and ref[1:] in ids, path)


def render():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', chromium_sandbox=True)
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('requestfailed', lambda r: errors.append(r.url))
        count = 0
        for root in kits():
            for file in sorted(root.rglob('*.html')):
                for width in (390, 1440):
                    page.set_viewport_size({'width': width, 'height': 940})
                    page.goto(file.as_uri())
                    for mode in ('light', 'dark'):
                        page.evaluate('document.fonts.ready')
                        ok = page.evaluate("""mode => document.documentElement.dataset.theme === mode &&
                          document.documentElement.scrollWidth <= innerWidth &&
                          [...document.images].every(i => i.complete && i.naturalWidth > 0) &&
                          [...document.fonts].some(f => f.family === 'Outfit' && f.status === 'loaded') &&
                          [...document.querySelectorAll('.lock,.art,.sample,.well')].every(e =>
                            e.scrollWidth <= e.clientWidth+1 && e.scrollHeight <= e.clientHeight+2)
                          """, mode)
                        require(ok and not errors, f'{file}: {width} {mode}: {errors}')
                        count += 1
                        if mode == 'light':
                            page.locator('header button').click(timeout=4000)
        browser.close()
        print(count, 'offline page states OK')


if __name__ == '__main__':
    if sys.argv[1:] == ['--browser']:
        render()
    else:
        for kit in kits():
            design(kit)
