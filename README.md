# Engineering Learning Log

长期工程学习记录，覆盖 C++、编译器、EDA、系统开发与 AI / LLM。

**[打开 HTML 学习首页](index.html)**

- [专题学习](learning-plans/index.html)：路线、讲义、练习与学习记录。
- [主题笔记](topics/index.html)：概念查阅、联系与复习。
- [年月日志](2026/index.html)：回看当时的学习结论。
- [AI 前沿日报](llm-daily/AI前沿日报/index.html)：按日期浏览技术情报。
- [论文与材料分析](llm-daily/论文分析/index.html)：机制、证据与复现成本。
- [研究与调查](research/index.html)：候选方向、Issue/PR 分析和历史归档。

页面可直接打开，无需构建；同局域网跨设备访问见[阅读与访问](index.html#access)。

## 维护入口

- [学习内容组织与维护约定](docs/learning-conventions.html)
- [专题组织约定](learning-plans/README.md)
- [日常结论记录](docs/learning-conventions.html#daily-notes)

新增材料或修改页面标题后，运行 `python3 scripts/update_reading_indexes.py` 更新分类目录，再运行 `python3 scripts/check_html.py` 检查结构和本地引用。目录由现有 HTML 标题生成，学习正文仍直接维护，不生成 Markdown 副本。
