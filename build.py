#!/usr/bin/env python3
"""src.html と 部品/ から、1つで動く カルガミ.html を作る"""
import base64, json, pathlib
d = pathlib.Path(__file__).resolve().parent
p = next(x for x in d.iterdir() if x.is_dir() and (x / 'pdf.min.mjs').exists())
b = lambda f: base64.b64encode(f.read_bytes()).decode()
parts = {str(f.relative_to(p)): b(f) for f in sorted(p.rglob('*')) if f.is_file() and f.name not in ('icon.png', '.DS_Store')}
html = (d / 'src.html').read_text('utf-8').replace('@@ICON@@', b(p / 'icon.png')).replace('@@PARTS@@', json.dumps(parts))
out = d / 'カルガミ.html'
out.write_text(html, 'utf-8')
print(out, f'{out.stat().st_size / 1e6:.1f}MB')
