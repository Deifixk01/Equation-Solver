#!/usr/bin/env python3
"""Bundle src/ into a single self-contained index.html (no external dependencies) and stamp sw.js."""
import os, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'src')
JS_ORDER = ['props.js', 'units.js', 'engine.js', 'charts.js', 'examples.js', 'ui.js']

def read(name):
    with open(os.path.join(SRC, name), encoding='utf-8') as f:
        return f.read()

def main():
    html = read('template.html')
    js = '\n'.join(read(n) for n in JS_ORDER)
    if '</script' in js.lower():
        raise SystemExit('JS must not contain a closing script tag')
    html = html.replace('/*CSS*/', read('style.css')).replace('/*JS*/', js)
    out = os.path.join(ROOT, 'index.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'wrote {out} ({len(html):,} bytes)')
    # service worker: stamp a build id so phones pick up the new version
    build = hashlib.sha256(html.encode('utf-8')).hexdigest()[:12]
    sw = read('sw.js').replace('__BUILD__', build)
    with open(os.path.join(ROOT, 'sw.js'), 'w', encoding='utf-8') as f:
        f.write(sw)
    print(f'wrote sw.js (build {build})')

if __name__ == '__main__':
    main()
