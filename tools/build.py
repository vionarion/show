#!/usr/bin/env python3
"""Собирает index.html из src/*.html и vendor/three.min.js: python3 tools/build.py"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
def js(s): return json.dumps(s, ensure_ascii=False).replace('</', '<\\/')
rd = lambda p: (root / p).read_text()
out = (rd('tools/template.html')
    .replace('@@THREE@@', js(rd('vendor/three.min.js')))
    .replace('@@SAND@@', js(rd('src/sandbox.html').replace('/*MATTER*/', rd('vendor/matter.min.js').replace('</script','<\\/script'))))
    .replace('@@CHEM@@', js(rd('src/chem3d.html')))
    .replace('@@MOL@@', js(rd('src/mol3d.html'))))
(root / 'index.html').write_text(out)
print('index.html', len(out) // 1024, 'KB')
