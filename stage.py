#!/usr/bin/env python3
"""Copy ONLY the website's own files into an empty folder for Cloudflare Pages (no mockups, research, notes or client originals).
Usage: python3 stage.py <empty-folder> preview|live      preview adds a noindex header. Stops if a page points to a file that is missing."""
import re, shutil, sys
from pathlib import Path
src, out, mode = Path(__file__).resolve().parent, Path(sys.argv[1]).resolve(), sys.argv[2]
if mode not in ('preview', 'live'): sys.exit(__doc__)
if out.exists() and any(out.iterdir()): sys.exit(f'{out} is not empty')
out.mkdir(parents=True, exist_ok=True)
pages = [src / 'index.html', *sorted((src / 'products').glob('*.html'))]
need, queue = set(pages), list(pages)
while queue:
    f = queue.pop(); t = f.read_text(encoding='utf-8')
    for u in re.findall(r'(?:src|href)="([^"]+)"|url\([\'"]?([^\'")]+)', t) + [(x.split()[0], '') for s in re.findall(r'(?:image)?srcset="([^"]+)"', t) for x in s.split(',') if x.strip()]:
        u = (u[0] or u[1]).split('#')[0].split('?')[0].strip()
        if not u or re.match(r'(?:[a-z]+:|//|data:|%23)', u): continue  # %23 = a reference inside an inline drawing
        p = (src / u.lstrip('/') if u.startswith('/') else f.parent / u).resolve()
        if p.is_dir(): continue
        if not p.is_file() or src not in p.parents: sys.exit(f'{f.name} points to a missing file: {u}')
        if p not in need:
            need.add(p)
            if p.suffix in ('.html', '.css'): queue.append(p)
for p in need:
    q = out / p.relative_to(src); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, q)
(out / '_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n' + ('  X-Robots-Tag: noindex, nofollow\n' if mode == 'preview' else ''))
print(mode, len(need), 'files', round(sum(p.stat().st_size for p in need) / 1e6, 1), 'MB;', 'pages:', ', '.join(str(p.relative_to(src)) for p in pages))
