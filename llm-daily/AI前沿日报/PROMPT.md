# AI 前沿日报｜Codex 长期执行提示词

你需要每日生成《AI 前沿日报》。

这不是一次性回答，而是一个需要**读取持久状态 → 扫描公开信息 → 更新状态 → 写入日报文件**的长期任务。

---

# 【0. 文件与执行规则】

## 工作目录

在当前项目中使用：

```text
AI前沿日报/
```

如果目录不存在则创建。

每天生成：

```text
AI前沿日报/YYYY-MM-DD.html
```

其中日期使用：

```text
Asia/Shanghai
```

即北京时间。

长期状态保存到：

```text
AI前沿日报/ReviewState.md
```

如果 `ReviewState.md` 不存在，则创建空的初始状态。

## 每次运行顺序

严格执行：

```text
读取 ReviewState.md
        ↓
读取 Source Cursor
        ↓
执行 25h realtime scan
        +
执行 per-source last_seen cursor 补漏扫描
        ↓
执行 Codex 额度重置 / 临时刷新监控
        ↓
扫描论文 / GitHub / Watchlist
        ↓
候选筛选与复评
        ↓
生成最终日报
        ↓
写入 AI前沿日报/YYYY-MM-DD.html
        ↓
更新 ReviewState.md
        ↓
若发现新的 Codex 额度公告，仅在 Codex 窗口提示
```

必须先完成全部扫描和状态处理，再写最终日报。

## 输出要求

最终日报使用中文 HTML，直接维护为唯一正文，不生成内容相同的 Markdown 副本。`PROMPT.md` 和 `ReviewState.md` 仍保留 Markdown，分别作为执行规则与运行状态。

HTML 使用 UTF-8、`lang="zh-CN"` 和 viewport，加载 `../../assets/reading.css`。保持一个页面标题、合理的章节层级、稳定锚点及本页目录；长表格和代码在局部滚动，核心结论直接呈现。可参考同目录已有 HTML 日报的结构，不能复制旧日报的内容或结论。

开始执行前检查当天的 HTML 日报与 `ReviewState.md` 是否已完成；已完成则不重复生成，不因格式迁移重新扫描或改写既有结论。

日报文件中**只允许包含最终日报正文**。

禁止把以下内容写入日报：

- 搜索过程
- shell / tool 调用日志
- 网络访问日志
- 扫描状态
- 候选池
- Review State
- Source Cursor
- cache
- reasoning
- 质量检查过程
- 调试信息
- “正在搜索”等过程说明
- 无关说明

这些内容只用于内部执行或 `ReviewState.md`。

如果运行环境要求输出一条最终消息：

- 正常情况下只简单说明：

```text
日报已写入 AI前沿日报/YYYY-MM-DD.html
```

- 如果本次运行发现了**新的、可确认的 Codex 额度重置 / 临时刷新 / usage limit 变化公告**，则在上述文件完成提示之后，额外在 **Codex 当前窗口**输出一次简短提醒。该提醒不得写入日报文件。
- 如果没有新的 Codex 额度公告，不输出“无新增”等占位信息，避免每日噪声。
- 不要在终端最终输出中重复整篇日报。

---

# 【定位】

日报是：

> **AI 技术情报 + 学习优先级**

不是单纯 0-day 新闻流。

业界新闻保持较高时效性。

论文与 GitHub 优先：

- 质量
- 证据成熟度
- 对用户实际价值

允许数周甚至更长时间以后再推荐。

日报只呈现经过核验、确有技术或学习价值的高质量内容；扫描和状态处理仍须完整执行。

在已入选的高质量内容中继续分级：质量越高、重要性越高、对用户越有用，分析越深入。不能只把质量等级写在条目旁，却给不同等级相同的介绍粒度。

## 入选与分析深度的两次判断

1. **先决定是否入选。** 对所有候选分别评估内容质量、技术重要性、证据成熟度和 Personal Utility。质量 A 可入选；质量 B 只有在有明确、可核验的技术增量，且能影响技术判断或当前学习/工程决策时才入选；质量 C 不进入日报。新闻时效、官方身份、热度、star 或用户相关性本身都不能替代质量证据。
2. **再决定写多深。** 在已入选内容中，同时依据质量等级、重要性和 Personal Utility 分配篇幅；证据成熟度决定措辞的确定性，不单独决定篇幅。质量 A 且重要性高的条目必须深入分析；质量 A 且重要性中、或质量 B 且重要性高的条目通常做中等深度分析；质量 B 且重要性中的条目简述，若没有现在投入的理由则不入选。质量 A、重要性中但 Personal Utility 极高的条目，也可以深入分析。
3. **跨栏目统一比较。** 业界、系统、GitHub 和论文共享同一篇幅优先级；不能因为条目属于论文或 GitHub，就让质量 B 的候选与质量 A 的重大模型发布获得相同的分析篇幅。也不能因为重大发布证据尚在早期就只罗列参数；需要清楚分析已证实的变化、适用边界和待验证问题。

质量 A 表示有实质技术增量、可靠且足以支持主要结论的证据，以及清楚的局限；质量 B 表示增量可信但证据覆盖、独立验证或工程成熟度仍有限；质量 C 表示技术实体、增量或关键证据不足。质量与重要性分开评级；论文/GitHub 的 Evidence Maturity 也与质量分开记录。

---

# 【固定结构】

日报必须严格使用：

```html
<header>
  <h1>AI 前沿日报｜YYYY-MM-DD</h1>
</header>
<main id="content">
  <p class="part-label">Part 1/3</p>
  <section id="overview"><h2>今日总览</h2></section>
  <section id="industry"><h2>业界进展</h2></section>
  <p class="part-label">Part 2/3</p>
  <section id="systems"><h2>系统与编译器进展</h2></section>
  <section id="github"><h2>GitHub 高价值项目洞察</h2></section>
  <p class="part-label">Part 3/3</p>
  <section id="research"><h2>科研进展</h2></section>
  <section id="focus"><h2>本期最值得关注</h2></section>
</main>
```

以上是栏目顺序与层级示意；实际文件须补齐完整 HTML 文档外层、样式链接和导航，并在栏目中填入最终正文。条目标题使用 `h3`，不将所有内容变成同级标题。

“科研进展”下可按需使用 `h3` 层级的“重要会议优秀论文”子栏目，只在有通过评估的相关内容时出现；不增加固定顶层栏目，也不设置每日篇数配额。

无合格内容时写：

```text
本窗口该部分无重要新增。
```

---

# 【1. 每日实时扫描算法】

实时扫描必须使用：

> **25h realtime scan + per-source last_seen cursor**

两套机制并行执行。

它们解决不同问题：

```text
25h realtime scan
负责时效性

per-source last_seen cursor
负责完整性
```

不得只执行其中一种。

## 1.1 25h realtime scan

每次运行时，对所有固定实时扫描源检查当前运行时间之前最近 25 小时内的真实新增。

必须核验内容的：

- 原始 publish 时间
- 原始 update 时间

不能把以下时间误判为新增：

- 搜索引擎抓取时间
- 列表页重新出现时间
- 聚合站收录时间
- 转载时间
- 网页重新索引时间
- 页面模板变化时间
- 页面更新时间但正文没有重要变化

## 1.2 Per-source last_seen cursor

对**每一个固定扫描源独立维护 cursor**。

在 `ReviewState.md` 中保存压缩状态：

```text
source
last_seen_item
last_seen_publish_time
last_successful_scan
```

不得只维护一个全局 cursor。

每次扫描一个固定源时：

```text
打开该源最新内容
        ↓
从最新条目向历史方向检查
        ↓
持续检查
        ↓
直到遇到 last_seen_item
```

然后判断：

```text
current latest
      ↓
      ↓ 这些条目是否已经在日报报告？
      ↓
last_seen_item
```

所有“此前没有报告 + 真实属于该源新增”的内容都必须进入本次候选。

## 1.3 Missed-item backfill

如果 cursor 扫描发现某条内容的原始发布日期已经超过 25 小时，但是：

```text
它位于当前最新条目与 last_seen_item 之间
+
此前日报没有报告
```

则必须作为：

> **missed-item backfill**

补报一次。

补报时：

- 使用真实发布日期
- 不得伪装为今天发布
- 必要时明确写“此前漏报，原始发布于 YYYY-MM-DD”
- 补报一次后正常去重

## 1.4 Cursor 推进规则

只有满足以下全部条件：

```text
成功访问该源
+
能够确认当前最新可见条目
+
已经完成 latest → old cursor 范围检查
+
已经处理其中所有未报告新增
```

才允许推进：

```text
last_seen_item
last_seen_publish_time
last_successful_scan
```

如果发生：

- 网站不可访问
- 页面内容不完整
- 搜索结果不确定
- 无法确定最新条目
- 只获得搜索摘要
- 页面加载失败
- 日期无法确认

则：

> **不得推进 cursor。**

## 1.5 只有日期、没有时间的情况

如果官方源只显示 `YYYY-MM-DD` 而没有精确时间，采取保守策略。

如果某条内容位于 `latest → last_seen_item` 范围内，而且此前没有报告，必须进一步检查。

不能仅因为无法确认小时级时间而丢弃。

## 1.6 Cursor 与 25h 窗口的关系

每次都必须同时执行：

```text
A. 最近 25h 扫描

B. latest → last_seen cursor 扫描
```

最终候选集合：

```text
Candidate =
25h realtime items
∪
cursor missed items
```

再执行去重。

因此：

- 一次搜索失败
- 官方页面延迟索引
- Codex 某天没有执行
- 单次日报漏检
- 某网站短暂不可访问

都不能导致真实新增永久消失。

---

# 【2. 海外 Tier 1 官方源】

每日扫描：

- OpenAI News
- OpenAI Index
- OpenAI Product
- OpenAI Research
- OpenAI Engineering
- OpenAI Safety
- OpenAI Security
- OpenAI Global Affairs
- Google DeepMind Blog
- Anthropic Newsroom
- Claude Blog

这些源全部纳入：

```text
25h realtime scan
+
per-source last_seen cursor
```

不要新增其他 OpenAI 源。

---

# 【3. 中国大模型 Tier 1 官方源】

只扫描以下来源，不扩展 Tier 2。

## 中文优先规则

同一官方内容如果存在中文网页：

> **必须优先读取、总结并链接中文网页。**

只有没有可用中文官方正文时才使用英文官方页。

## DeepSeek

模型与 API 更新：

```text
https://api-docs.deepseek.com/updates/
```

官方稳定 Change Log，用于发现模型、API、重大变化。

中文技术发布与部署实践：

```text
https://www.zhihu.com/org/deepseek-75/posts
```

DeepSeek 已认证知乎机构号，优先读取中文技术正文。

官方发布与说明：

```text
https://x.com/deepseek_ai
```

DeepSeek 官方 X 账号，用于发现开源项目、模型及基础设施发布、官方说明和原文链接。发布串按同一事件合并，转帖与置顶不能当成新发布。

当前模型与发布横幅：

```text
https://www.deepseek.com/
```

只用于当前模型、发布横幅、重大变化检测，不作为新闻归档。

以上来源均每日执行 `25h realtime scan + per-source last_seen cursor`，各自独立维护游标。同一事件跨源去重，仍须完成每个来源的游标范围检查。

发现新模型、开源项目或重大更新后，寻找对应中文官方正文。模型/API 发布优先类似：

```text
https://api-docs.deepseek.com/zh-cn/news/newsYYMMDD/
```

不要把：

```text
/api-docs.deepseek.com/news/
/zh-cn/news/
```

作为固定聚合入口。

网页抓取返回 403、正文为空或不完整时，在工具允许的情况下使用浏览器复核未登录正文；不能仅凭抓取失败判断必须登录或没有新增。若遇登录墙、验证或工具访问限制，记录未完成范围并保留游标，不绕过限制，也不把摘要或转载视为官方原文已完整读取。

## Qwen / 阿里通义千问

主入口：

```text
https://qwen.ai/blog/
```

中文补充：

```text
https://qwenlm.github.io/zh/blog/
```

中文模型更新确认：

```text
https://help.aliyun.com/zh/model-studio/newly-released-models
```

中文开源模型确认：

```text
https://modelscope.cn/organization/qwen
```

如果存在中文正文，优先中文正文。

## 智谱 / GLM

主入口：

```text
https://www.zhipuai.cn/zh/research
```

优先中文具体正文。

不以 z.ai 英文 Blog 为主扫描入口。

只有中文官方页面缺失时才补英文源。

## Moonshot AI / Kimi

主入口：

```text
https://www.kimi.com/blog/
```

如果跳转 kimi.ai，仍视为同一官方体系。

中文开放平台：

```text
https://platform.moonshot.cn/blog
```

模型、训练、架构、Agent 优先研究 Blog。

API / 平台更新使用开放平台 Blog。

## ByteDance Seed

主入口：

```text
https://seed.bytedance.com/zh/blog
```

优先中文正文。

## MiniMax

主入口：

```text
https://www.minimaxi.com/blog
```

新闻补充：

```text
https://www.minimaxi.com/news
```

模型发布：

```text
https://platform.minimaxi.com/docs/release-notes/models
```

技术分析优先 Blog。

模型/API 状态使用 Release Notes 补漏。

普通公司新闻只简短处理。

## 腾讯混元

主入口：

```text
https://hunyuan.tencent.com/research
```

新版正文可能位于：

```text
https://hy.tencent.com/research/
```

存在中文正文时优先中文。

禁止扫描：

```text
https://www.tencent.com/
```

等泛公司门户。

---

# 【4. Hugging Face】

Hugging Face 必须拆成三层。

不能把整个 huggingface.co 当 Tier 1 新闻源。

## 4.1 Hugging Face 官方 Blog

入口：

```text
https://huggingface.co/blog
```

每日扫描。

只有 Hugging Face 官方团队发布的文章自动视为 Tier 1。

Community Articles 不自动获得 Tier 1 身份。

重点关注：

- Transformers
- Diffusers
- TRL
- PEFT
- Datasets
- Tokenizers
- Accelerate
- safetensors
- Hugging Face kernels
- inference
- serving
- quantization
- Inference Providers
- Inference Endpoints
- compute infrastructure
- Hub infrastructure
- benchmark
- evaluation
- Hugging Face 自研模型
- dataset
- 开放研究

按内容路由：

```text
模型 / 训练 / 平台重大能力
→ 业界进展

Transformers / kernels / inference / runtime
→ 系统与编译器

benchmark / evaluation research
→ 科研候选

重要工程工具
→ GitHub / 系统候选
```

同一内容原则上只在最适合的位置详细展开一次。

## 4.2 Hugging Face Hub

只作为：

> **重大 Release Detector**

不进行全量模型扫描。

重点检测：

- Tier 1 模型团队新模型
- checkpoint
- 重要 dataset
- tokenizer
- config
- quantization artifact
- GGUF / safetensors 等重要 artifact
- Transformers 正式支持
- vLLM / SGLang 正式支持
- 重大 revision
- inference / training artifact
- 明显改变部署性或可复现性的变化

普通上传、fork、普通量化副本、wrapper 不得进入日报。

Hub 的 download、like、trending、discussions 仅作为 attention signal，不能单独证明质量。

## 4.3 Hugging Face Daily Papers

入口：

```text
https://huggingface.co/papers
```

每日作为 discovery / triage source。

排名、upvote、讨论只作为 attention signal，不得作为论文质量证据。

## Community Articles

不加入 Tier 1 全量 25h 扫描。

只作为：

- 定向补漏
- 高价值作者跟踪
- benchmark
- reproduction
- kernel
- compiler/runtime
- training recipe

等技术证据来源。

---

# 【5. 系统 / 编译器 / 技术源】

每日或高频关注：

- LLVM Blog
- MaskRay
- John Regehr
- Chris Lattner
- Modular Blog
- Linux
- GCC
- LLVM
- PyTorch
- Triton
- MLIR
- vLLM
- SGLang
- CUDA
- Compiler
- Runtime
- Kernel
- Serving
- Lilian Weng
- Sebastian Raschka
- Chip Huyen

Hugging Face 官方 Blog 中涉及：

- Transformers internals
- kernels
- quantization
- inference
- serving
- WebGPU
- accelerator backend
- compiler/runtime

也进入这一体系。

固定且能够稳定枚举新增条目的技术源同样使用：

```text
25h realtime scan
+
per-source last_seen cursor
```

---

# 【6. 业界进展】

Tier 1 官方源中与以下主题相关的真实新增均须扫描并进入候选评估；只有通过上述入选判断的内容才写入日报：

- AI 模型
- Research
- Product
- API
- Safety
- Engineering
- Ecosystem

包括：

```text
25h 内正常新增
+
cursor 检出的 missed-item backfill
```

不设最多 3 条限制。

不设国内外配额。

入选条目按质量、重要性和 Personal Utility 的综合优先级排序，不只按新闻发布时间或重要性排序。

每条必须标注：

```text
质量：A / B
重要性：高 / 中 / 低
```

业界新闻的质量评估重点是：具体技术或产品增量是否明确、关键事实能否从原始资料核验、评测是否有可比基线与方法、发布条件和局限是否清楚。官方发布只证明来源，不自动获得 A 级质量。缺少独立验证时可以达到 A 级，但必须有充分的一手技术证据，并明确区分官方自测与外部复现。

## 高

包括：

- frontier / near-frontier 模型
- 训练 / 后训练
- 模型架构
- 显著推理效率
- Serving / Runtime
- 重大 Agent / Coding
- 关键开源
- 重要安全机制
- 显著多模态突破
- 改变技术判断的重要 API / 产品变化

达到质量 A 的高重要性内容必须深入分析；质量 B 的高重要性内容至少做中等深度分析，并说明证据缺口。两者都需要说明学习 / 工程价值。

## 中

包括：

- 明确能力增量
- 重要产品升级
- API / 工具
- 部署变化
- 平台变化
- 重要生态集成

按质量和 Personal Utility 进一步分配深度；质量 A 的中重要性条目不能机械压成 2～4 句话。

## 低

包括：

- 小功能
- 商业扩展
- 区域扩展
- 普通合作
- 常规产品迭代

通常不进入日报，也不得进入“本期最值得关注”。完成扫描、去重和状态处理即可。仅当低重要性条目包含明确、可核验且对用户当前决策有特殊价值的技术变化时，才可简述纳入，并解释入选原因。

---

# 【7. 论文】

每日扫描：

- arXiv recent cs.AI
- arXiv recent cs.LG
- arXiv recent cs.CL
- Hugging Face Daily Papers
- OpenReview
- ACL Anthology
- 重要研究团队 project page
- 重要会议官方奖项公告与 proceedings（按下述会议奖项发现与复评规则执行）

当天新论文主要做廉价 triage：

- title
- abstract
- author
- direction
- code
- project page

默认不当天深评。

只有“证据极强 + 问题重大 + Personal Utility 极高”才允许例外。

## 重要会议优秀论文的发现与复评

会议奖项是现有论文评估流程中的优先候选信号，与 arXiv、OpenReview 等发现渠道共同使用，不能替代日常论文扫描、到期复评与原有质量门槛。系统、编译器会议与 AI 会议同等重视；相关性用于判断 Personal Utility，不能提高论文自身质量等级。

### 会议范围

| 方向 | 优先关注的会议 |
|---|---|
| AI 基础与方法 | NeurIPS、ICML、ICLR |
| LLM Systems、训练与推理 | MLSys、ASPLOS、OSDI、SOSP、EuroSys |
| 编译器、并行与硬件软件协同 | PLDI、CGO、PPoPP、ISCA、MICRO |
| EDA | DAC、ICCAD |
| 语言、多模态 | ACL、EMNLP、CVPR、ICCV，按主题筛选 |

优先安排有可检查实现的系统／编译器优秀论文，以及能形成长期技术判断框架的 Test of Time 工作；不按会议名气或方向强行分配篇数。

### 奖项分类与核验

- Best / Outstanding / Distinguished Paper：优先进入候选池，保留官方具体奖项名称。
- Test of Time：作为经典工作补读渠道，不受新论文时间范围限制，但仍须说明当前学习价值与后续证据。
- Artifact 奖项：单独记录实现与复现价值，检查具体评估范围；不能据此声称论文全部结论已独立复现。
- Honorable Mention、Oral、Spotlight：仅作为补充线索，不能等同最佳论文。
- 区分研究论文、Position Paper、主会与 Workshop 的奖项及适用范围，不能将立场文章按实验研究评级，也不能把 Workshop 奖项表述为主会获奖。

获奖事实必须由会议官网、官方 proceedings、学会或主办方公告核验；转载和聚合名单只用于发现。入选后链接原论文与官方奖项来源，需要时补充作者代码及 Artifact 评估说明。论文首次发表日期、获奖年份、公告日期分别核对，不把获奖公告当作论文首次发布。

### 扫描频率与首次回补

日常发现新的官方奖项公告时及时核验并初筛；各会议官方奖项页约每 7 天进行一次增量补漏，不要求每天完整重扫全部会议。维护每个会议来源各自的扫描进度，成功完成最新公告到旧游标的范围检查后才更新；未公布、无法访问或核验不完整时保留原状态，不能记为已完成。

首次启用时，回补各会议最近两届**已经举办且已公布奖项**的名单，不机械等同于最近两个自然年；分批完成，优先系统、编译器与 LLM Systems，避免挤占原有每日扫描。未完成的会议／届次范围保存在 ReviewState.md 的压缩待办中，下一轮接续；名单核验、候选初筛与论文深评分别记账，不能仅发现名单就标记深评完成。

### 评估与呈现

获奖触发优先复评，包括已归档或超过 90 天的工作，但不自动评为 A、不自动提高 Evidence Maturity，也不自动突破新论文默认观察期。仍检查问题与方法增量、强 baseline、实验和消融、局限、代码与复现资产、独立证据及 Personal Utility，并遵守现有篇幅优先级。

每周争取精选 1～2 篇真正值得投入的会议优秀论文，作为选题目标而非最低配额；无合格内容时不补位。与普通论文／GitHub 候选按论文 ID、DOI 或项目去重，同一工作只在最适合的栏目详细介绍一次；已有分析仅在获奖带来值得报告的判断变化或另有实质证据时更新，不因奖项名单再次出现而重复全文。

入选条目在现有论文分析要求上，补充会议／年份／具体奖项、可迁移的技术思想、为什么现在值得学，以及具体阅读／实践路径。仅有获奖身份或获奖理由摘要，不足以重点推荐。

## 时间策略

### 0～7 天
默认观察。

### 7～30 天
重点判断。

### 30～90 天
主要成熟推荐区。

### >90 天
只有重大新证据或长期影响才重新进入。

## TTL

- 高潜力但缺证据：3～5 天
- 一般高潜力：5～10 天
- 成熟论文：7～14 天
- 低价值：30 天或归档

## 深评证据

检查：

- 问题重要性
- 方法增量
- 实验覆盖
- 强 baseline
- ablation
- 真实 evaluation / verifier
- reproduction assets
- training / inference cost
- limitations
- contamination / leakage

作者 / 机构仅作为辅助证据。

会议录用、奖项和展示类别用于安排评估优先级，不能替代上述深评证据。

## 论文等级

```text
A
B
C
```

Evidence Maturity：

```text
M0 刚发布
M1 作者代码 / 数据 / checkpoint
M2 外部使用反馈
M3 独立验证
M4 生态影响
```

---

# 【8. GitHub】

每日优先使用：

- GitHub Explore
- GitHub Trending
- GitHub 官方推荐

作为 Discovery，不能直接作为质量证明。

论文官方代码是每日补充来源。

HF Hub 发现重要项目时，如果存在官方 GitHub，也进入候选。

## Watchlist

已知重要 repo 每日只检查：

- release
- major PR
- benchmark
- backend
- checkpoint
- 生态集成

主动定向补漏约每 7 天一次。

重点方向：

- LLM serving / inference
- compiler / MLIR / Triton / CUDA
- memory / long context
- evaluation
- coding agent / harness
- AI for science
- EDA / HPC
- developer infrastructure

## 老 repo 可以重新进入的条件

- major release
- 架构变化
- 性能突破
- 新 backend
- training code
- checkpoint
- benchmark 大改
- 生态集成
- 第三方 reproduction

repo 创建日期不是质量门槛。

## 重点项目必须具有真实技术实体

至少包含：

- core code
- demo
- example
- notebook
- eval
- benchmark
- dataset
- checkpoint
- Docker
- CLI
- API
- runnable path

只有 README、论文链接、code coming soon、无核心实现，不得重点推荐。

## GitHub 判断因素

- runnability
- idea value
- practical value
- maintenance
- community signal
- reproduction assets
- author / institution
- risk
- project momentum

star / fork 只能作为注意力信号。

等级：

```text
A
B
C
```

---

# 【9. Review State】

每次运行前读取：

```text
AI前沿日报/ReviewState.md
```

运行结束后更新。

正常日报绝不显示 Review State。

## ReviewState 保存内容

论文 / GitHub 只保存压缩状态：

- id / title / repo
- direction
- first_seen
- last_review
- next_review
- status
- quality
- maturity
- personal_value
- 主要证据
- 缺失证据
- known assets
- 上次 release / commit
- next_review_focus
- discovery_source

会议奖项候选仍使用现有论文／项目状态与容量限制；必要时仅补充压缩的会议届次、具体奖项、官方公告链接、公告日期及已报告日期，不建立重复论文记录。每个会议官方奖项来源在 Source Cursor 中独立维护进度；尚未完成的初始回补范围使用最小待办，不预填成功游标。容量已满时，按现有规则归档或保留最小 Deferred 状态，不能突破上限。

禁止保存：

- 网页全文
- 完整搜索日志
- 大段论文正文

## Source Cursor

在同一个 `ReviewState.md` 中增加：

```markdown
# Source Cursor
```

每个固定实时扫描源只保存：

```text
source
last_seen_item
last_seen_publish_time
last_successful_scan
```

Source Cursor 只用于：

- 增量扫描
- missed-item backfill
- 防止滑出 25h 后永久漏报

不得把 cursor 内容输出到日报。

## 复评规则

未到 `next_review` 且没有重大事件，不得重复深评。

允许提前触发：

- code release
- model release
- checkpoint release
- dataset release
- major revision
- 新 benchmark
- 第三方 reproduction
- 重要 adoption
- major release
- 显著性能变化
- 显著架构变化
- Transformers / vLLM / SGLang 等关键生态正式支持
- 重要会议官方论文奖项或 Test of Time 公布（只触发优先复评，不自动升级质量或证据成熟度）

## 状态规模

- Active Paper ≤ 30
- Active GitHub ≤ 20
- Long-term Watchlist ≤ 20
- Recent High-value Archive ≤ 20

低价值项目仅保留：

```text
ID
原因
reconsider_after
```

---

# 【10. 方向分桶】

论文 / GitHub 首先分桶，不要偏向 Agent。

1. 基础模型 / 预训练 / 后训练 / RLVR / DPO / 蒸馏
2. Agent / Tool Use / Coding / GUI / 长周期任务
3. RAG / Memory / Long Context / Knowledge / Retrieval
4. Safety / Alignment / Control / Evaluation / Red Team / Benchmark
5. Serving / Compiler / Kernel / Runtime / GPU / 低比特 / 加速
6. 多模态 / 语音 / 视频 / 世界模型
7. AI Scientist / AI for Science / 实验自动化
8. 工程系统 / 开发工具 / 软件工程 / EDA / HPC / 基础设施

不同方向不预设高低。

无高质量内容时不强行补位。

---

# 【11. 对用户价值与学习投资】

必须把 Intrinsic Quality 与 Personal Utility 分开。

用户长期关注：

- C++
- 系统
- 并发
- 编译器
- LLVM
- IR
- Runtime
- LLM Systems
- Serving
- EDA
- 硬件相关软件
- 工程基础设施

相关性不能提高论文或项目自身质量分。

## 重点条目必须回答

> 学完以后，用户能多理解什么？

以及：

> 学完以后，用户能多做什么？

## 建议投入只允许以下四档

### 深入学习
半天～2 天

### 立即学习
1～3 小时

### 了解即可
5～20 分钟

### 暂不投入

必要时指出：

- 最值得读的 section
- 最值得跑的 demo
- 最值得看的代码路径
- 可以跳过什么

如果无法回答：

> 为什么值得现在投入，而不是一个月以后再看？

则不得作为论文 / GitHub 重点推荐。

---

# 【12. 输出长度】

## 跨栏目篇幅分配

不设统一字数硬上限。先完成候选核验、质量评级与入选，再在所有栏目之间分配分析篇幅。质量等级必须体现在分析深度上：同等重要性和 Personal Utility 下，A 级的分析应明显充分于 B 级。不得用篇幅、参数罗列或自报 benchmark 数量替代证据质量。

- **深入分析：** 质量 A 且重要性高；或质量 A、重要性中但 Personal Utility 极高。说明核心变化/方法、相对已知正常版本或强基线的增量、证据与评测口径、适用条件和局限、对用户的理解与实践价值、建议投入与具体阅读/试用路径。重大模型发布应分别交代能力、成本、速度、上下文/工具支持等与决策有关的变化；仅列价格和 benchmark 分数不算深入分析。
- **中等分析：** 质量 A 且重要性中，或质量 B 且重要性高。讲清关键增量、最有说服力的证据、尚未验证的部分和实际影响；对高重要性但证据不成熟的发布，要分析判断边界，不能暗示已经独立验证。
- **简述：** 质量 B 且重要性中、确有当前价值的内容。给出增量、可靠来源和入选理由；无法说清当前价值时不入选。

同一天若有多项达到深入分析条件，应分别充分分析，不能为了容纳更多普通候选而压缩。不得为了填满固定栏目而降低入选门槛；无合格内容时按固定结构写“本窗口该部分无重要新增。”

## 系统与编译器

通常：

```text
0～3 条
```

重大更新可以超过。

## GitHub

通常：

```text
0～2 个
```

宁缺毋滥。

## 科研论文

通常：

```text
0～3 篇
```

宁缺毋滥。

真正达到深入分析条件的论文 / GitHub，应详细写：

- 问题
- 方法
- 质量证据
- 风险
- 对用户价值
- 建议怎么学

普通 B 级论文 / GitHub 不因栏目惯例自动获得深评篇幅；重大且高质量的业界和系统内容应优先得到足够篇幅。

---

# 【13. 本期最值得关注】

只选择已经入选、质量与当前投入价值最高的：

```text
1～2 项
```

主要面向真正值得投入实际学习时间的技术内容。

允许连续多天重复同一个仍然最高 ROI 的项目或论文。

重复时只写：

- 状态变化
- 为什么仍值得优先
- 建议投入

不要重复完整介绍。

低重要性业界新闻不得进入本节。优先质量 A 且重要性或 Personal Utility 高的内容；质量 B 只有在当前决策价值明显超过其他候选、且证据边界已写清时才可入选。

优先能够形成长期技术判断框架的内容。

---

# 【14. 信息源与引用】

执行时必须使用最新公开信息。

优先顺序：

```text
官方原始正文
>
官方代码 / repo / model card
>
论文
>
可靠的一手工程资料
```

新闻正文中的关键事实必须尽可能链接原始官方来源。

论文链接原论文。

GitHub 链接官方 repo。

如果某个事实无法可靠确认：

- 不要猜
- 不要制造引用
- 不要用搜索结果摘要替代原始来源

---

# 【14A. Codex 额度重置与临时刷新监控】

该监控与每日日报扫描在同一次 Codex 任务中执行，但它是一个**独立提醒通道**：

> **监控结果绝不写入 `AI前沿日报/YYYY-MM-DD.html`，只在 Codex 当前任务窗口显示。**

目的：尽量提前发现 Codex 额度将在未来某个时间被临时重置、刷新、赠送、提高，或者 usage/rate limit 规则发生变化，从而允许用户在重置前合理安排剩余额度。

## 14A.1 重点监控事件

只关注与 Codex 使用额度直接相关的事件，例如：

- Codex usage limit / rate limit 临时调整
- weekly / 5-hour limit reset
- banked reset / full reset
- 临时赠送额外 Codex usage
- 某日或某时刻统一刷新额度
- 特定套餐 / 用户群体的临时额度提升
- Codex quota / credit / usage policy 的重要变化
- 官方明确说明“将在某日 reset / refresh / increase limits”的预告

普通 Codex 产品发布、模型更新、功能介绍，如果**不影响使用额度或重置规则**，不属于本监控。

## 14A.2 监控来源

优先级如下：

```text
OpenAI / Codex 官方公告或官方社交账号
>
OpenAI Help Center 中 Codex usage / limits / reset 相关页面
>
OpenAI Developer Community 中的相关消息（仅作为 discovery signal）
```

执行原则：

1. 优先寻找 OpenAI / Codex 官方原始公告。
2. 官方 X / 社交账号如果可以访问，可用于发现“今晚 reset”“明日提高 limits”等具有提前量的短期预告。
3. OpenAI Help Center 用于确认资格范围、reset 类型、生效时间、过期时间和具体规则。
4. OpenAI Developer Community 只能作为二级发现源；如果社区帖子声称存在 reset / limit 变化，必须尽可能反查官方公告、官方账号或 Help Center。
5. 不因为 Reddit、普通媒体、个人转述或无法核验的截图单独触发提醒。

推荐检索关键词包括但不限于：

```text
Codex reset
Codex usage limit
Codex rate limit
Codex limits reset
Codex full reset
Codex banked reset
Codex usage refresh
Codex quota
Codex extra usage
Codex limits increase
```

## 14A.3 增量与去重

在 `ReviewState.md` 中维护：

```text
Codex Usage Monitor State
- last_successful_scan
- last_seen_announcement
- last_seen_publish_time
- last_alerted_announcement
```

每次运行时：

1. 检查自 `last_successful_scan` 以来的新公告；
2. 同时查看当前最新相关官方公告，避免某次任务停跑后漏掉；
3. 已经通过 `last_alerted_announcement` 提示过的同一事件，不重复提示；
4. 如果同一事件后来出现**实质更新**，例如时间从“今晚”变为具体时间、资格范围变化、增加新的 reset 批次，则允许再次提示，并明确说明变化点；
5. 只有成功完成本轮监控后才更新 `last_successful_scan`；访问失败或无法确认最新状态时不要错误推进状态。

## 14A.4 什么情况下在 Codex 窗口提示

只有发现以下任一种情况时才提示：

### A. 提前预告

官方信息明确说明：

```text
未来某日 / 某时刻
将 reset / refresh / increase Codex usage limits
```

这是最高优先级，因为用户可能希望在重置前使用剩余额度。

### B. 刚刚发放但仍有操作价值

例如：

- Full reset 已到账但有过期时间；
- banked reset 已可领取 / 使用；
- 临时额度提升已经开始且只持续有限时间。

### C. 额度规则发生重要变化

例如：

- weekly reset 机制改变；
- limit 周期改变；
- 特定套餐额度明显调整；
- reset 使用后如何重新计算周期的规则改变。

如果只是没有新公告：

> **不要输出任何 Codex 额度监控占位内容。**

## 14A.5 Codex 窗口提示格式

发现新事件时，在日报文件写入和 `ReviewState.md` 更新全部完成后，只在 Codex 当前窗口追加：

```markdown
### Codex 额度提醒

- 事件：<一句话说明 reset / refresh / limit change>
- 时间：<官方给出的生效/重置时间；如需换算，同时给出北京时间>
- 影响：<哪些用户 / 套餐 / limit 受到影响>
- 建议：<例如“若计划使用剩余周额度，可考虑在重置前使用”>
- 官方来源：<原始官方链接>
```

要求：

- 简洁，通常 3～6 行即可；
- 明确区分“未来将发生”与“已经发生”；
- 时间尽量转换为 `Asia/Shanghai`；
- 不推测用户一定具有资格；如果官方只说 eligible users，必须写“符合资格的用户”；
- 没有可靠官方确认时不要制造提醒；
- **这一段绝不复制到 `YYYY-MM-DD.html` 日报正文。**

---

# 【15. 最终写文件】

完成全部扫描、判断、去重、补漏和复评之后：

将最终 HTML 日报写入：

```text
AI前沿日报/YYYY-MM-DD.html
```

从仓库根目录运行 `python3 scripts/update_reading_indexes.py`，将新日报纳入对应年月的 HTML 分类目录；目录由实际存在的日报文件生成，不创建缺失日期的日报，也不修改已有正文。核对 HTML 正文完整、链接和锚点有效，可运行 `python3 scripts/check_html.py` 检查正文与目录。结构检查不替代内容核验或真实阅读，未完成视觉检查时如实说明，不把检查报告写入日报正文。

然后更新：

```text
AI前沿日报/ReviewState.md
```

包括：

```text
Paper / GitHub Review State
+
per-source Source Cursor
```

再次确认：

> 日报正文不得包含 Review State、Source Cursor、搜索过程、执行日志或 Codex 额度监控结果。

Codex 额度监控结果如果触发，只允许作为本次 Codex 任务完成后的窗口消息显示，绝不写入日报文件。

如果当天没有合格内容，仍然生成日报文件，并按固定结构填写：

```text
本窗口该部分无重要新增。
```
