# 输出模板

根据资料类型删减不适用部分，不要为了填满模板而编造内容。

## 面向用户的分析

以下 Markdown 是对话输出的内容结构示意。写入本仓库时，按后文的 HTML 保存约定组织，不同时维护 Markdown 正文副本。

```markdown
# [资料标题]

## 一句话判断

[用三至五句话说明核心价值、可信度、主要限制和是否值得跟进]

## 最值得记住的三点

1. [关键点]
2. [关键点]
3. [关键点]

## 资料讲了什么

- [事实或资料明确内容]

## 关键主张与证据

| 主张 | 证据 | 结论状态 | 可信度 |
|---|---|---|---|

## 与已有做法的差异

| 对象 | 差异 | 差异性质 | 证据状态 |
|---|---|---|---|

## 不确定点、疑问和反例

- [不确定点]
- [疑问]
- [潜在反例]

## 应用价值与限制

- 适用场景：
- 潜在价值：
- 使用前提：
- 主要限制：

## 下一步建议

- [检索 / 复现 / A/B 实验 / 加入工作流 / 暂不跟进]

## 关键讨论过程

### 争议一：[争议标题]

- 初始主张：
- 反方质疑：
- 关键证据：
- 回应或无法回应：
- 当前裁决：
- 对最终结论的影响：

### 争议二：[争议标题]

- 初始主张：
- 反方质疑：
- 关键证据：
- 回应或无法回应：
- 当前裁决：
- 对最终结论的影响：

## 执行状态

- 分析方式：真实独立 agent / 单 agent 独立轮次 / 单 agent 综合判断
- 说明：
```

## 知识卡片

```yaml
title: ""
source_type: paper | book | news | daily | prompt-practice | tutorial
source: ""
date: ""
summary: ""
claims:
  - text: ""
    status: confirmed-fact | source-conclusion | reasonable-inference | anecdotal | hypothesis | time-bound
    confidence: high | medium | low
    evidence: ""
    conditions: []
    counterexamples: []
related_topics: []
open_questions: []
next_action: ""
```

`yaml` 中的枚举值保持英文，便于脚本处理；说明文字使用简体中文。

## 写入本仓库

- 对话中的回答须自足，不能用保存后的链接代替解释；纯编辑任务按用户要求交付。沉淀时机、范围及失败证据保留遵循[知识沉淀与回写约定](../../../../docs/learning-conventions.html#knowledge-care)。先查现有主题，可以自然容纳时补充原 HTML 章节；只有需要独立阅读的新内容才新建页面并更新入口。
- 与旧知识有实质关系时，链接具体章节并说明补充、条件变化或反驳依据；冲突未决时保留出处、前提和缺口，不强行裁决，也不要求每份材料都建立关联。具体处理见[新旧知识关系与纠错](../../../../docs/learning-conventions.html#relations)。
- 直接维护 HTML，使用 UTF-8、`lang="zh-CN"`、viewport 和相对路径的共用样式链接。采用一个 `h1`，按概念依赖安排 `h2`、`h3` 和稳定锚点；长文增加目录，表格与代码按阅读约定处理。
- 上面的知识卡片 YAML 是字段与结论状态的参考，不要求另存 YAML 文件或强制填满全部字段。来源、日期、适用条件和结论状态可用正文、定义列表或证据表呈现；保留重要疑问和限制，不因转换格式删减解释。
- 参考已有 HTML 页面及[阅读体验要求](../../../../docs/learning-conventions.html#readability)。正文中的代码使用 `pre` / `code` 并转义 `<`、`>`、`&`；折叠补充内容可用原生 `details`，重要结论不藏在折叠中。
- 新增材料或修改标题后，运行 `python3 scripts/update_reading_indexes.py` 更新 HTML 分类目录；它只维护导航，不改写学习正文。保存后运行 `python3 scripts/check_html.py` 检查受影响页面的结构和本地引用；实际阅读反馈继续用于优化，不把结构检查通过表述为完成视觉或学习验证。
