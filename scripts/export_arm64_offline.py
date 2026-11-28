#!/usr/bin/env python3
"""Export the maintained ARM64 chapters as one portable offline HTML file."""

from html import escape
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'learning-plans/arm64'
OUTPUT = FOLDER / 'arm64-offline.html'


def export():
    paths = [FOLDER / 'README.html', *sorted(FOLDER.glob('0[1-6]-*.html'))]
    if len(paths) != 7:
        raise ValueError('Expected an overview and six complete chapters')
    texts = {p.name: p.read_text(encoding='utf-8') for p in paths}
    prefixes = {p.name: ('overview' if i == 0 else f'chapter-{i:02}')
                for i, p in enumerate(paths)}
    anchors = {
        name: {identifier: f'{prefixes[name]}-{identifier}'
               for identifier in re.findall(r'\bid="([^"]+)"', source)}
        for name, source in texts.items()
    }

    def reference(value, current):
        url = urlsplit(value)
        if url.scheme or url.netloc:
            return value
        target = unquote(url.path) or current
        if target == OUTPUT.name:
            return '#contents'
        if target not in texts:
            raise ValueError(f'Unexpected local link: {current}: {value}')
        if url.fragment:
            return '#' + anchors[target][unquote(url.fragment)]
        return '#' + prefixes[target]

    def rewrite(source, current):
        def attribute(match):
            name, value = match.groups()
            if name == 'href':
                value = reference(value, current)
            elif name == 'id':
                value = anchors[current][value]
            else:
                value = ' '.join(anchors[current][item] for item in value.split())
            return f'{name}="{escape(value, quote=True)}"'
        return re.sub(r'\b(id|href|for|aria-controls|aria-labelledby|aria-describedby)="([^"]*)"',
                      attribute, source)

    parts = []
    nav = []
    for i, path in enumerate(paths):
        source = texts[path.name]
        title = re.search(r'<h1>(.*?)</h1>', source, re.S).group(1)
        body = re.search(r'<main id="content">(.*?)</main>', source, re.S).group(1)
        body = re.sub(r'<div class="pager">.*?</div>', '', body, flags=re.S)
        # This is a derived portable edition; the maintained chapter bodies stay intact.
        if i == 0:
            body = re.sub(r'<p class="portable-entry">.*?</p>', '', body, flags=re.S)
            body = body.replace(
                '<strong>完整复制 arm64 文件夹，打开其中的 README.html。</strong>文件夹内有总目录、六章正文、样式和自测脚本。保持文件间相对位置；外部资料仅作可选延伸。不要只复制这一份目录文件。',
                '<strong>这是包含全部六章的单文件离线版。</strong>正文、样式、交互与答案全部内置；只需下载或复制本文件。目录与章节链接都在文件内跳转，外部资料仅作可选延伸。')
            body = body.replace(
                '阅读器须支持打开本地 HTML 及相对链接。若手机文件应用只显示预览或源码，请换用支持本地网页的浏览器或阅读器；这是打开方式的支持范围，正文与答案都已在文件夹里。',
                '请用支持 HTML 的浏览器或阅读器打开。若当前应用只显示源码或禁用脚本，交互可能不可用；正文仍可直接阅读，答案可用原生折叠项展开。即使目录跳转受应用限制，也可向下连续阅读全部六章。')
        body = rewrite(body, path.name)
        body = re.sub(r'<(/?)h([23])\b', lambda m: f'<{m[1]}h{int(m[2])+1}', body)
        anchor = prefixes[path.name]
        nav.append(f'<li><a href="#{anchor}">{title if i else "学习说明与总览"}</a></li>')
        parts.append(f'<article id="{anchor}" class="offline-chapter"><h2>{title if i else "学习说明与总览"}</h2>{body}<p class="back"><a href="#contents">返回全书目录 ↑</a></p></article>')
    css = (FOLDER / 'reading.css').read_text(encoding='utf-8')
    css += '''\n.offline-chapter { margin-bottom: 48px; }
.offline-chapter > h2 { font-size: 1.65rem; padding: 20px 0; border-bottom: 2px solid var(--accent); }
.offline-chapter section > h3 { margin-top: 0; font-size: 1.35rem; }
.offline-chapter h4 { font-size: 1.08rem; margin: 1.8em 0 .7em; }
.offline-chapter { scroll-margin-top: 1rem; }
'''
    js = (FOLDER / 'quiz.js').read_text(encoding='utf-8')
    result = f'''<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="generator" content="scripts/export_arm64_offline.py">
<title>ARM64 离线学习全书（六章完整版）</title>
<style>\n{css}\n</style>
</head><body>
<a class="skip-link" href="#content">跳到正文</a>
<header><div class="eyebrow">AARCH64 · 全六章 · 单文件离线版</div><h1>ARM64 离线学习全书</h1><p class="lead">全部正文、推导、自测和答案均在本文件中。章节跳转无需访问其他文件，断网可读。</p></header>
<nav id="contents" aria-label="全书目录"><p>全书目录</p><ul>{''.join(nav)}</ul></nav>
<main id="content">{''.join(parts)}</main>
<footer>由专题正文导出 · 单文件可独立复制 · 外部资料仅供延伸阅读</footer>
<script>\n{js}\n</script>
</body></html>
'''
    OUTPUT.write_text(result, encoding='utf-8')
    print(f'已导出 {OUTPUT.relative_to(ROOT)}（{OUTPUT.stat().st_size:,} 字节）')


if __name__ == '__main__':
    export()
