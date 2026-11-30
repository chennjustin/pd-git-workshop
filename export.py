#!/usr/bin/env python3
"""Build index.html from the single editable notebook source."""
from pathlib import Path
import nbformat
from bs4 import BeautifulSoup
from nbconvert import SlidesExporter

ROOT = Path(__file__).resolve().parent
notebook = nbformat.read(ROOT / 'git-workshop.ipynb', as_version=4)
exporter = SlidesExporter()
exporter.reveal_theme = 'simple'
exporter.reveal_scroll = False
exporter.reveal_number = 'c/t'
exporter.reveal_width = '1100'
exporter.reveal_height = '780'
html, _ = exporter.from_notebook_node(notebook)
html = html.replace('<head>', '<head>\n<meta name="description" content="Git 與 GitHub 程式設計工作坊：安裝、clone、commit、branch 與 merge">', 1)
html = html.replace('</head>', '<link rel="stylesheet" href="workshop.css">\n</head>', 1)
html = html.replace('<title>Notebook slides</title>', '<title>Git &amp; GitHub 工作坊</title>')
# This deck contains Markdown/code/images, so MathJax, Mermaid, jQuery and
# RequireJS are unnecessary. Bundle Reveal locally for offline playback.
soup = BeautifulSoup(html, 'html.parser')
for script in soup.find_all('script'):
    script.decompose()
for link in soup.find_all('link', href=True):
    if '/dist/reveal.css' in link['href']:
        link['href'] = 'vendor/reveal/reveal.css'
    elif '/dist/theme/simple.css' in link['href']:
        link['href'] = 'vendor/reveal/simple.css'
for source in ('vendor/reveal/reveal.js', 'workshop.js'):
    script = soup.new_tag('script', src=source)
    soup.body.append(script)
(ROOT / 'index.html').write_text(str(soup), encoding='utf-8')
print('Built index.html from git-workshop.ipynb')
