"""Turn an Astro build (dist/) into a portable static preview: root-relative URLs become relative,
and folder URLs point at index.html. Used to publish the click-through preview.

    python3 tools/make_preview.py dist preview
"""
import os, re, shutil, sys
from posixpath import relpath, dirname, normpath

src, out = sys.argv[1], sys.argv[2]
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(src, out)

def fix(target: str, here: str) -> str:
    if not target.startswith('/') or target.startswith('//'):
        return target
    path, sep, rest = re.match(r'([^?#]*)([?#]?)(.*)', target).groups()
    if path.endswith('/') or path == '':
        path = path + 'index.html'
    elif '.' not in path.rsplit('/', 1)[-1] and os.path.isdir(os.path.join(out, path.lstrip('/'))):
        path = path + '/index.html'
    rel = relpath(normpath(path), dirname(here) or '/')
    return rel + (sep + rest if sep else '')

ATTR = re.compile(r'''(\s(?:href|src|action|srcset|content)=)(["'])(/[^"']*)\2''')
CSSURL = re.compile(r'''url\((["']?)(/[^)"']+)\1\)''')

for root, _, files in os.walk(out):
    for f in files:
        p = os.path.join(root, f)
        here = '/' + os.path.relpath(p, out).replace(os.sep, '/')
        if f.endswith('.html'):
            s = open(p, encoding='utf-8').read()
            s = ATTR.sub(lambda m: m.group(1) + m.group(2) + fix(m.group(3), here) + m.group(2) if not m.group(1).strip().startswith('content') else m.group(0), s)
            open(p, 'w', encoding='utf-8').write(s)
        elif f.endswith('.css'):
            s = open(p, encoding='utf-8').read()
            s = CSSURL.sub(lambda m: f'url({m.group(1)}{fix(m.group(2), here)}{m.group(1)})', s)
            open(p, 'w', encoding='utf-8').write(s)
# Some static hosts reserve names starting with "_": rename Astro's asset folder.
os.rename(os.path.join(out, '_astro'), os.path.join(out, 'assets'))
for root, _, files in os.walk(out):
    for f in files:
        if f.endswith(('.html', '.css', '.js')):
            p = os.path.join(root, f)
            s = open(p, encoding='utf-8').read()
            if '_astro/' in s:
                open(p, 'w', encoding='utf-8').write(s.replace('_astro/', 'assets/'))
renames = {f: 'a' + f for f in os.listdir(os.path.join(out, 'assets')) if f.startswith('_')}
for old, new in renames.items():
    os.rename(os.path.join(out, 'assets', old), os.path.join(out, 'assets', new))
for root, _, files in os.walk(out):
    for f in files:
        if f.endswith(('.html', '.css', '.js')):
            p = os.path.join(root, f)
            s = open(p, encoding='utf-8').read()
            t = s
            for old, new in renames.items():
                t = t.replace('assets/' + old, 'assets/' + new)
            if t != s:
                open(p, 'w', encoding='utf-8').write(t)
print('preview ready:', out)
