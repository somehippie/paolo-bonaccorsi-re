"""Promote the v3 preview to the site root. Run from the repository root:

    python v3/promote.py

Writes the v3 pages to the root (index.html, buy/, sell/, options/, fremont/) with their paths
moved up one level and the preview's noindex lines removed, then replaces site.css, site.js
and 404.html with the v3 versions. It overwrites the root index.html (git history keeps the
old one) and leaves v3/ in place, so you can check the result locally before deleting v3/
and committing.

v3 was built from the root index.html with the SHA-256 below. If the root page changed since
(new copy, a market refresh), carry that change into the matching v3 page first, then rerun
with --force.
"""
import hashlib, pathlib, shutil, sys

BUILT_FROM = '0797547df00b372f61b4131d13a3bbcde28284a6551f38bce196c437bfcbffb8'
ROOT = pathlib.Path(__file__).resolve().parent.parent
V3 = ROOT / 'v3'
PREVIEW = ('<!-- Preview build. Remove this line when promoting v3 to the site root. -->\n'
           '<meta name="robots" content="noindex">\n')
PAGES = ['index.html', 'buy/index.html', 'sell/index.html', 'options/index.html', 'fremont/index.html']

# Line endings are normalised so a Windows checkout (CRLF) hashes the same as the repo (LF).
current = hashlib.sha256((ROOT / 'index.html').read_bytes().replace(b'\r\n', b'\n')).hexdigest()
if current != BUILT_FROM and '--force' not in sys.argv:
    sys.exit('promote.py: the root index.html changed after v3 was built. Carry the change '
             'into the matching v3 page, then rerun with --force.')

out = {}
for rel in PAGES:
    html = (V3 / rel).read_text(encoding='utf-8').replace('\r\n', '\n')
    if PREVIEW not in html:
        sys.exit(f'promote.py: the noindex block in v3/{rel} is missing or edited; check it by hand.')
    html = html.replace(PREVIEW, '')
    if rel == 'index.html':
        html = html.replace('../', '')          # v3/ -> root: shared assets lose their ../
    else:
        html = html.replace('../../', '../')    # v3/x/ -> x/: shared assets go up one level less
    if 'noindex' in html or '../../' in html or (rel == 'index.html' and '../' in html):
        sys.exit(f'promote.py: a preview line or a leftover path is still in {rel}; fix it before promoting.')
    out[rel] = html

for rel, html in out.items():
    target = ROOT / rel
    target.parent.mkdir(exist_ok=True)
    target.write_text(html, encoding='utf-8', newline='\n')
for name in ('site.css', 'site.js', '404.html'):
    shutil.copy2(V3 / name, ROOT / name)
print('Promoted. Check every page at 390px and 1280px in light and dark, then delete v3/ and commit.')
