#!/usr/bin/env python3
"""Add the Milk and Honey article to the live repository index without overwriting it."""
from pathlib import Path
import sys
repo = Path(__file__).resolve().parent
index = repo / 'index.html'
if not index.exists():
    sys.exit('ERROR: Run this from the repository root, where index.html exists.')
source = index.read_text(encoding='utf-8')
slug = 'land-of-milk-and-honey/land-of-milk-and-honey.html'
if slug in source:
    print('Index already contains The Land of Milk and Honey; left unchanged.')
    sys.exit(0)
anchor = '<h2>Farm Life &amp; Mechanical Adventures</h2>'
if anchor not in source:
    sys.exit('ERROR: Farm Life heading not found; index left unchanged.')
entry = '\n  <div class="thumbnail-row index-entry">\n    <a class="thumbnail-link" href="land-of-milk-and-honey/land-of-milk-and-honey.html"><img src="assets/thumbnails/The%20Land%20of%20Milk%20and%20Honey.webp" alt="Buttercup beside fresh milk and honey at sunset" width="120" height="90" loading="lazy"></a>\n    <div class="thumbnail-text">\n      <h3><a href="land-of-milk-and-honey/land-of-milk-and-honey.html">The Land of Milk and Honey</a></h3>\n      <p>Two Jersey calves, a missed chance to bring Blossom home, and what Buttercup taught me about the sweetness of fresh milk.</p>\n      <p><small>Paul Duke — October 2026</small></p>\n    </div>\n  </div>\n'
patched = source.replace(anchor, anchor + '\n' + entry, 1)
index.write_text(patched, encoding='utf-8')
css = repo / 'assets' / 'index.css'
if css.exists():
    contents = css.read_text(encoding='utf-8')
    marker = '/* Milk and Honey thumbnail — tweak brightness here. */'
    if marker not in contents:
        contents += '\n' + marker + '''\n.thumbnail-link[href="land-of-milk-and-honey/land-of-milk-and-honey.html"] img {\n    object-fit: contain;\n    filter: brightness(1.00);\n}\n'''
        css.write_text(contents, encoding='utf-8')
print('Added The Land of Milk and Honey under Farm Life & Mechanical Adventures.')
