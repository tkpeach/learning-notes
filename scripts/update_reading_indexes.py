#!/usr/bin/env python3
"""Rebuild HTML catalogs from existing page titles; never rewrite learning bodies."""

from collections import defaultdict
from html import escape
from html.parser import HTMLParser
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


class Title(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.active = False
        self.parts = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.active = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.parts.append(data)


def link(path, parent, label=None):
    title = label or "".join(Title(path).parts)
    return f'<a href="{escape(os.path.relpath(path, parent), quote=True)}">{escape(title)}</a>'


def page(target, title, lead, groups):
    nav = []
    sections = []
    for index, (heading, body) in enumerate(groups, 1):
        anchor = f"group-{index}"
        nav.append(f'<li><a href="#{anchor}">{escape(heading)}</a></li>')
        sections.append(f'<section id="{anchor}"><h2>{escape(heading)}</h2>\n{body}\n</section>')
    home = os.path.relpath(ROOT / "index.html", target.parent)
    style = os.path.relpath(ROOT / "assets/reading.css", target.parent)
    target.write_text(f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="{style}">
</head>
<body>
  <a class="skip-link" href="#content">跳到正文</a>
  <header>
    <p><a href="{home}">学习首页</a></p>
    <div class="eyebrow">学习资料 · 分类目录</div>
    <h1>{escape(title)}</h1>
    <p class="lead">{escape(lead)}</p>
  </header>
  <nav aria-label="本页目录"><p>本页导航</p><ul>{''.join(nav)}</ul></nav>
  <main id="content">
{chr(10).join(sections)}
  </main>
  <footer><a href="{home}">返回学习首页</a></footer>
</body>
</html>
''', encoding="utf-8")


def items(paths, parent, dates=False):
    return '<ul class="catalog-list">\n' + '\n'.join(
        '<li>' + link(path, parent, path.stem if dates else None) + '</li>'
        for path in paths
    ) + '\n</ul>'


def main():
    catalogs = [
        (ROOT / "topics/index.html", "主题笔记", "按概念查阅与复习。部分条目仍待整理，笔记存在不代表已经掌握。"),
        (ROOT / "research/index.html", "研究与调查", "保留调查日期、证据和判断边界；历史归档与当前维护入口分别阅读。"),
        (ROOT / "llm-daily/论文分析/index.html", "论文与材料分析", "围绕机制、证据、差异与复现成本深入阅读，不将作者报告等同于独立验证。"),
    ]
    for target, title, lead in catalogs:
        paths = sorted(p for p in target.parent.glob("*.html") if p != target)
        groups = [("阅读入口", items(paths, target.parent))]
        archives = sorted((target.parent / "archive").glob("*.html"))
        if archives:
            groups.append(("历史归档", '<p>以下保留当时语境，当前判断请从正文中的后续链接核对。</p>' + items(archives, target.parent)))
        page(target, title, lead, groups)

    target = ROOT / "learning-plans/index.html"
    groups = []
    for slug, name in [("mlir", "MLIR"), ("rust-lifetimes", "Rust 生命周期"), ("cpp-proxy", "C++ Proxy"), ("arm64", "ARM64 与编译器后端"), ("llm-industrial-search", "LLM 如何参与大规模工业问题求解")]:
        directory = target.parent / slug
        entry = directory / "README.html"
        paths = sorted(p for p in directory.rglob("*.html") if p != entry)
        body = '<p>' + link(entry, target.parent, "进入完整学习路线") + '</p>'
        body += '<details><summary>展开讲义、练习与学习记录</summary>' + items(paths, target.parent) + '</details>'
        groups.append((name, body))
    page(target, "专题学习", "从完整路线开始，也可以直接回到讲义、练习或学习记录。计划、材料准备与实际掌握分别记录。", groups)

    years = sorted(p for p in ROOT.iterdir() if p.is_dir() and re.fullmatch(r"\d{4}", p.name))
    for directory in years:
        target = directory / "index.html"
        paths = sorted((p for p in directory.glob("*.html") if re.fullmatch(r"\d{2}", p.stem)), reverse=True)
        page(target, directory.name + " 年学习日志", "回看当时学到的结论；持续修订的解释可从主题笔记查阅。", [("按月回看", items(paths, directory, dates=True))])

    target = ROOT / "llm-daily/AI前沿日报/index.html"
    months = defaultdict(list)
    for path in sorted(target.parent.glob("*.html"), reverse=True):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.stem):
            months[path.stem[:7]].append(path)
    groups = [(month, items(paths, target.parent, dates=True)) for month, paths in sorted(months.items(), reverse=True)]
    page(target, "AI 前沿日报", "按日期回看技术情报与阅读线索。日期缺项不代表已补报，推荐不自动视为已学知识。", groups)
    print(f"已更新 {len(catalogs) + len(years) + 2} 个分类目录；学习正文未改动。")


if __name__ == "__main__":
    main()
