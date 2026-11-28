# AI 前沿日报 Review State

> 本文件由日报任务维护。  
> 只保存增量复评所需的压缩状态，不保存网页全文、完整搜索日志或大段论文正文。  
> 日期/时间统一使用 Asia/Shanghai，建议采用 ISO 8601。

---

# Source Cursor

## 使用规则

每个固定实时扫描源独立维护：

- `last_seen_item`
- `last_seen_publish_time`
- `last_successful_scan`

只有当本次成功确认该源当前最新可见条目，并完成 `latest → old cursor` 范围内所有遗漏检查后，才推进 cursor。

如果网站访问失败、页面不完整、无法确认最新条目、仅拿到搜索摘要或日期无法可靠判断，则**不得推进 cursor**。

初次运行时，如果没有历史 cursor：

1. 对该源完成一次初始化扫描；
2. 处理当前 25h 内真实新增；
3. 如有必要向前检查一小段近期历史，避免初始化当天明显漏掉重大项目；
4. 完成后再设置 `last_seen_item`。

---

## OpenAI News

- last_seen_item: Introducing the Australian Youth Safety Blueprint
- last_seen_publish_time: 2026-09-18
- last_successful_scan: 2026-09-22T01:07:00+08:00

## OpenAI Index

- last_seen_item: Introducing the Australian Youth Safety Blueprint
- last_seen_publish_time: 2026-09-18
- last_successful_scan: 2026-09-22T01:07:00+08:00

## OpenAI Product

- last_seen_item: Reimagining advertising with AI
- last_seen_publish_time: 2026-09-16
- last_successful_scan: 2026-09-18T01:12:00+08:00

## OpenAI Research

- last_seen_item: Build more natural voice experiences with GPT‑Live‑1 in the API
- last_seen_publish_time: 2026-09-10
- last_successful_scan: 2026-09-18T01:12:00+08:00

## OpenAI Engineering

- last_seen_item: How OpenAI’s Performance Factory keeps ChatGPT fast
- last_seen_publish_time: 2026-11-19
- last_successful_scan: 2026-11-25T01:11:01+08:00

## OpenAI Safety

- last_seen_item: Our framework for reporting model misalignment
- last_seen_publish_time: 2026-09-16
- last_successful_scan: 2026-09-18T01:12:00+08:00

## OpenAI Security

- last_seen_item: OpenAI and Cisco introduce Shirudo
- last_seen_publish_time: 2026-11-23
- last_successful_scan: 2026-11-25T01:11:01+08:00

## OpenAI Global Affairs

- last_seen_item: Strengthening NATO and allied cyber defenses with AI
- last_seen_publish_time: 2026-11-17
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Google DeepMind Blog

- last_seen_item: Introducing Gemini 3.8 Flash and 3.8 Flash Cyber
- last_seen_publish_time: 2026-09-02
- last_successful_scan: 2026-09-24T01:12:00+08:00

## Anthropic Newsroom

- last_seen_item: Anthropic prices initial public offering
- last_seen_publish_time: 2026-11-18
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Claude Blog

- last_seen_item: How Cresta turned CX expertise into an agent builder on the Claude Agent SDK
- last_seen_publish_time: 2026-10-05
- last_successful_scan: 2026-10-06T01:36:00+08:00

## DeepSeek Updates

- last_seen_item: 发布全家桶应用 API
- last_seen_publish_time: 2026-11-13
- last_successful_scan: 2026-11-25T01:11:01+08:00

## DeepSeek Homepage

- last_seen_item: DeepSeek-V4.1-Flash-1017 更新与 Search/Fetch API
- last_seen_publish_time: 2026-10-17
- last_successful_scan: 2026-11-20T01:17:06+08:00

## DeepSeek Official Zhihu

- last_seen_item: 未初始化
- last_seen_publish_time: 未初始化
- last_successful_scan: 未完成

## DeepSeek Official X

- last_seen_item: DeepInfer announcement thread — https://x.com/deepseek_ai/status/2112476496283775135
- last_seen_publish_time: 2026-10-20
- last_successful_scan: 2026-11-15T01:05:41+08:00

## Qwen Blog

- last_seen_item: Qwen3.8-LiveTranslate: Names the speaker. Carries the meaning.
- last_seen_publish_time: 2026-09-18
- last_successful_scan: 2026-09-21T01:10:00+08:00

## Qwen Chinese Blog

- last_seen_item: Qwen3Guard：实时安全，逐词响应
- last_seen_publish_time: 2025-09-23
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Aliyun Model Studio New Models

- last_seen_item: qwen4-max
- last_seen_publish_time: 2026-11-16
- last_successful_scan: 2026-11-20T01:17:06+08:00

## ModelScope Qwen

- last_seen_item:
- last_seen_publish_time:
- last_successful_scan:

## Zhipu Research

- last_seen_item: Toward Recursive Self-Improvement: How GLM Built Its Own Inference Infrastructure
- last_seen_publish_time: 2026-09-17
- last_successful_scan: 2026-09-21T01:06:00+08:00

## Kimi Blog

- last_seen_item: Kimi K3.1 Pro
- last_seen_publish_time: 2026-10-24
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Moonshot Platform Blog

- last_seen_item: Kimi 开放平台：新功能发布记录
- last_seen_publish_time: 2025-11-07
- last_successful_scan: 2026-11-20T01:17:06+08:00

## ByteDance Seed Blog

- last_seen_item: SeedRealtime 音视频全双工大模型发布：走向全模态自然交互
- last_seen_publish_time: 2026-08-05
- last_successful_scan: 2026-09-21T01:06:00+08:00

## MiniMax Blog

- last_seen_item: 一个起点，无限创造：从 H3 到 H3 Family，1472 个模型，1.48 亿次下载
- last_seen_publish_time: 2026-11-24
- last_successful_scan: 2026-11-25T01:11:01+08:00

## MiniMax News

- last_seen_item:
- last_seen_publish_time:
- last_successful_scan:

## MiniMax Model Release Notes

- last_seen_item: MiniMax H3 Image
- last_seen_publish_time: 2026-11-10
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Tencent Hunyuan Research

- last_seen_item: From LR to ELR: A Better Heuristic for Pretraining Dynamics
- last_seen_publish_time: 2026-08-10
- last_successful_scan: 2026-09-21T01:10:00+08:00

## Tencent HY Research

- last_seen_item:
- last_seen_publish_time:
- last_successful_scan:

## Hugging Face Official Blog

- last_seen_item: Impactful scheduling for GPU clusters
- last_seen_publish_time: 2026-10-09
- last_successful_scan: 2026-10-15T01:08:00+08:00

## LLVM Blog

- last_seen_item: GSoC 2026 - Adding Fortran Support to LLDB
- last_seen_publish_time: 2026-11-16
- last_successful_scan: 2026-11-20T01:17:06+08:00

## MaskRay

- last_seen_item: Moving LLVM's llvm::cl options to TableGen
- last_seen_publish_time: 2026-11-22
- last_successful_scan: 2026-11-25T01:11:01+08:00

## John Regehr

- last_seen_item: Looking for Missed Alarm Bugs in a Formal Verification Tool
- last_seen_publish_time: 2024-09-04
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Chris Lattner

- last_seen_item:
- last_seen_publish_time:
- last_successful_scan:

## Modular Blog

- last_seen_item: Reintroducing MAX’s Module
- last_seen_publish_time: 2026-11-19
- last_successful_scan: 2026-11-25T01:11:01+08:00

## PyTorch

- last_seen_item: Celebrating the 2026 PyTorch Foundation Contributor Award Winners and Nominees
- last_seen_publish_time: 2026-11-16
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Triton

- last_seen_item: Triton 3.9.0 Release Notes / v3.9.0
- last_seen_publish_time: 2026-10-28T02:56:00+08:00
- last_successful_scan: 2026-11-20T01:17:06+08:00

## MLIR / LLVM Project Updates

- last_seen_item: LLVM 23.1.1
- last_seen_publish_time: 2026-09-08
- last_successful_scan: 2026-09-18T01:12:00+08:00

## vLLM

- last_seen_item: vLLM Day-0 Support for ERNIE 5.5 Flash Preview: Plugin Deployment and E2E Inference Acceleration
- last_seen_publish_time: 2026-11-24
- last_successful_scan: 2026-11-25T01:11:01+08:00

## SGLang

- last_seen_item: SGLang and Miles Add Day-0 Support for DeepSeek-V4.1
- last_seen_publish_time: 2026-09-10
- last_successful_scan: 2026-09-21T01:06:00+08:00

## SGLang GitHub Releases

- last_seen_item: v0.5.23
- last_seen_publish_time: 2026-11-03T06:14:10+08:00
- last_successful_scan: 2026-11-20T01:17:06+08:00

## CUDA / NVIDIA Developer Technical Updates

- last_seen_item: Enabling Real-Time AI for Scientific Instruments with GPU-Native Data Acquisition
- last_seen_publish_time: 2026-11-20T01:00:00+08:00
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Lilian Weng

- last_seen_item: Harness Engineering for Self-Improvement
- last_seen_publish_time: 2026-07-04
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Sebastian Raschka

- last_seen_item: Build Your Own Reasoning Model: A Full Video Course
- last_seen_publish_time: 2026-10-24
- last_successful_scan: 2026-10-28T01:09:49+08:00

## Chip Huyen

- last_seen_item: Common pitfalls when building generative AI applications
- last_seen_publish_time: 2025-01-16
- last_successful_scan: 2026-11-20T01:17:06+08:00

## GCC Releases

- last_seen_item: GCC 13.5
- last_seen_publish_time: 2026-09-11
- last_successful_scan: 2026-11-20T01:17:06+08:00

## Linux Kernel Releases

- last_seen_item: Linux 7.2.6
- last_seen_publish_time: 2026-09-14
- last_successful_scan: 2026-09-21T01:06:00+08:00

---

# Codex Usage Monitor State

- last_successful_scan: 2026-10-18T01:05:00+08:00
- last_seen_announcement: 11-25首次确认：Tibo原帖2124922313019953319（11-23T17:45:33Z=11-24BJT01:45:33）发现，官方Help 12003714/8980713正文确认11月23–30日新建Business工作区的合资格Standard/Premium席位，Work与Codex周included usage翻倍至12月31日；Standard五小时限制保留，旧/重新激活工作区新增seat或续费不享此项。官方只给活动日期、未明截止时区，不擅换算；旧客户gift仅预告。https://help.openai.com/en/articles/12003714-chatgpt-business-models-and-limits
- last_seen_publish_time: 2026-11-24T01:45:33+08:00
- last_alerted_announcement: 10-30首次提醒 Tibo Day25 https://x.com/thsottiaux/status/2115850175868727621：称即日起Pro100/200/500及Business Premium所有usage limits翻倍；同时明确Pro200现有Work/Codex用量维持、取消下调，不能解读为在当前有效额度上再次乘2；dot扩展额度继续且与默认usage分开。 仅在日报和状态成功保存后于当前窗口发送；此前Day22 Terra消耗差异已10-28提醒、40k补偿已10-23提醒。 11-03首次提醒Day28 Banked2/2 https://x.com/thsottiaux/status/2117035794678546764：符合资格账户的新banked批次，到账/到期以Available/History为准；本次报告和状态保存成功后发送，不自动redeem。 11-07首次提醒：OpenAI Help：Understanding ChatGPT and Codex usage limits https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits；11-07首次确认，官方称12月起Plus/Pro/Business共享ChatGPT与Codex的token计量额度，Instant聊天不消耗该共享额度；具体日期/额度未公布。 仅在当日报、目录检查与ReviewState全部成功保存后发送；不自动切换模型/兑换/购买。 11-09首次提醒该细则：11-08 13:09:39+08:00 Tibo官方原帖 https://x.com/thsottiaux/status/2119296267545419987 澄清全部Pro档当前无5小时限制，Pro100/200/500分别为Plus用量10/20/50倍，Pro500含Ultrafast。官方定价文档同样列无5小时限制，周额度仍以账户显示为准。没有公布规则最初生效日。 不把澄清当作新一轮翻倍或额度重置。 11-14首次提醒：11-13北京时间05:59:39 Tibo官方原帖 https://x.com/thsottiaux/status/2120999993079451919 确认banked reset已激活、将陆续到账；原帖称everyone但未列套餐/资格/具体到期，资格和到账/期限以账户Available/History为准。与11-01旧批次不同，11-11意向已变发放确认。 日报/目录/状态全部保存后窗口提醒；未自动redeem。 11-25首次确认：Tibo原帖2124922313019953319（11-23T17:45:33Z=11-24BJT01:45:33）发现，官方Help 12003714/8980713正文确认11月23–30日新建Business工作区的合资格Standard/Premium席位，Work与Codex周included usage翻倍至12月31日；Standard五小时限制保留，旧/重新激活工作区新增seat或续费不享此项。官方只给活动日期、未明截止时区，不擅换算；旧客户gift仅预告。https://help.openai.com/en/articles/12003714-chatgpt-business-models-and-limits 仅在本日报/目录/检查与状态全保存成功后于当前窗口提醒，不购买/兑换或推断个人资格。

---

# Active Papers

> 上限：30。  
> 未到 `next_review` 且无重大触发事件时，不重复深评。

<!--
推荐条目格式：

## paper-id-or-short-title

- title:
- url:
- direction:
- first_seen:
- last_review:
- next_review:
- status: active
- quality: A | B | C
- maturity: M0 | M1 | M2 | M3 | M4
- personal_value: high | medium | low
- main_evidence:
  - ...
- missing_evidence:
  - ...
- known_assets:
  - ...
- next_review_focus:
  - ...
- discovery_source:
-->

## 2609.05275

- title: Don't Drop Dropout: Optimizing Layer Sparsity for Efficient LLM Training and Inference
- url: https://arxiv.org/abs/2609.05275
- direction: 基础模型 / 训练效率 / 推理效率
- first_seen: 2026-09-08
- last_review: 2026-11-25
- next_review: 2026-12-02
- status: active
- quality: A
- maturity: M0
- personal_value: high
- main_evidence:
  - 2,400 余组训练实验，覆盖 271M～8.2B 参数与最多 160B tokens，并已进入 ICML 2026。
  - 作者报告在近似验证损失下最高节省 25% 训练 FLOPs，并可支持 early exit、layer skipping 与 self-speculative decoding。
  - 2026-10-09 核对 arXiv 仍仅有 2026-09-04 的 v1；修正状态中的论文标题，未发现新修订。
- missing_evidence:
  - 2026-10-02 定向检索仍未确认作者公开训练代码、完整 recipe 或跨 Cerebras 平台复跑。
  - 尚未确认作者代码或可直接复现的训练配置。
  - 缺少常见 GPU 训练栈、超 8.2B 规模及第三方独立复现。
  - 2026-09-23 复评仍未确认官方代码、训练 recipe 或第三方复现。
- known_assets:
  - 论文
  - 规模化实验与消融
- next_review_focus:
  - 代码或训练 recipe 是否发布
  - 更大模型、非 Cerebras 硬件与第三方复现
  - 推理加速的质量退化与端到端收益
- discovery_source: Hugging Face Daily Papers / arXiv recent
- last_review_result: 11-25增量复评：原abs仍09-04v1，当前摘要维持CS-3/最高25%训练FLOPs口径；未核新增跨GPU完整recipe/独立训练，保留A/M0及平台边界。

## 2609.04523

- title: MaxKernel: Agentic Kernel Generation for TPUs
- url: https://arxiv.org/abs/2609.04523
- direction: AI 系统 / 编译器 / TPU kernel agent
- first_seen: 2026-09-08
- last_review: 2026-11-23
- next_review: 2026-11-30
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 作者在 50 个 JaxBench 任务及真实模型 workload 上评估多 Agent kernel 优化闭环。
  - 官方仓库已提供 MaxKernel、JAXBench、MaxCode、文档与测试资产；2026-09-24 复评可见仓库已有 311 次提交，但未见稳定 release 或独立复现。
  - 2026-10-01 复评官方仓库仍公开 MaxKernel、JAXBench 和文档，累计 316 次提交；未确认稳定 release 或第三方 TPU 复现。
  - 2026-10-08 核对论文仍为 9 月版本，未见足以改变质量等级的新独立复现；继续观察。
  - 2026-10-15 复核 arXiv 仍为 9 月 3 日 v1，作者代码位于 AI-Hypercomputer/accelerator-agents/MaxKernel；未确认稳定 release 或第三方 TPU 复跑。
- missing_evidence:
  - 缺少第三方复现、稳定版本及跨 TPU/Pallas 之外后端的验证。
  - 对 Gemini、Google Cloud TPU 与 compiler feedback 的依赖较强。
- known_assets:
  - 论文
  - 作者核心代码
  - JAXBench benchmark
  - 文档与测试
- next_review_focus:
  - 外部复现与真实 workload 的完整性能数据
  - 搜索轨迹、失败恢复与成本数据
  - 对其他 kernel DSL 或加速器的可迁移性
- discovery_source: Hugging Face Daily Papers / arXiv recent / 作者 GitHub
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v2] Mon, 2 Nov 2026 21:36:10 UTC (1,311 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：官方abs仍v2（11-02）；此前人工baseline修订结论保留，本轮仅版本/资产入口增量，不新增TPU独立同预算证据。

## 2609.05228

- title: ACE: Adaptive Calibration-Free Expert Skipping for MoE-based LLMs
- url: https://arxiv.org/abs/2609.05228
- direction: MoE / 推理效率 / Serving
- first_seen: 2026-09-08
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Fri, 4 Sep 2026 14:56:00 UTC (709 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：作者abs版本与既有ACE证据复核，当前未新增独立长程成功/总成本证据；保持原有资产、quality和maturity，不因单项结果升级。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 在三种 MoE LLM、八个 benchmark 上评估训练-free、calibration-free expert skipping。
  - 双代理一致才跳过且始终保留 top-1，机制比单一静态阈值更保守。
- missing_evidence:
  - 文档、论文和当前threshold执行语义尚需对齐；未本机运行校准/评测与Triton分发。
  - 缺少独立并发serving的质量、吞吐、显存与成本对照。
- known_assets:
  - 论文及作者 https://github.com/xzktx003/moe-prune
  - src/runtime_pruner.py、triton_group_gemm.py、test、scripts/ACE/run_ace_experiment.sh
- next_review_focus:
  - 代码发布与可复现实验
  - 真实 serving 栈的端到端收益
  - 不同 router、负载分布和 skipping 比例下的稳定性
- discovery_source: Hugging Face Daily Papers / arXiv recent

## 2609.04010

- title: Unlocking Lossless Speedups in LLMs via Discrete Diffusion
- url: https://arxiv.org/abs/2609.04010
- direction: LLM 推理 / speculative decoding / 离散扩散
- first_seen: 2026-09-09
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 3 Sep 2026 15:48:43 UTC (447 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：官方abs仍v1；作者Uno入口可访问，lossless分布性质与服务端端到端收益分开，当前无新增独立真实并发结果。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - Ψ-Spec 以离散扩散模型生成候选，并通过接受/拒绝机制保持原自回归模型的目标分布。
  - 作者已公开训练、推理、评测代码与多个 checkpoint，并在 8B 规模报告最高约 3× 加速。
- missing_evidence:
  - 缺少第三方独立复现和生产 serving 集成。
  - 不同 batch、KV-cache 压力、硬件和 sampler 下的完整端到端数据仍不足。
  - 与既有 diffusion-augmented LLM 路线的创新差异仍需进一步核对。
  - 2026-09-23 复评确认官方仓库和 checkpoints 持续可用，但未见稳定 release、生产集成或独立复现。
- known_assets:
  - 论文
  - 作者核心代码
  - 训练与评测 recipe
  - checkpoints
- next_review_focus:
  - 分布等价的独立验证
  - 真实并发 serving 的延迟、吞吐与显存数据
  - vLLM/SGLang 等生态集成和第三方复现
- discovery_source: Hugging Face Daily Papers / arXiv / 作者项目页与 GitHub

## 2609.08368

- title: Miles v0.1: Production-Level Post-Training
- url: https://arxiv.org/abs/2609.08368
- direction: LLM 后训练 / 分布式系统 / RL infrastructure
- first_seen: 2026-09-10
- last_review: 2026-11-23
- next_review: 2026-11-30
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 2026-10-13 复评：论文仍为 9 月 8 日 v1；对应 Miles v0.1.2 已发布，新增 torchtitan 共享训练接口、实验性 Kubernetes、多策略作业与 score centering，尚不能据此验证论文所述大规模性能。
  - 系统覆盖 SGLang rollout、Megatron-LM 或 PyTorch FSDP trainer、三种权重同步，以及 RL、LoRA RL、on-policy distillation、SFT 和 diffusion 路径。
  - 2026-09-26 v0.1.1 release 增加 Qwen3.8-Flash-Next、GLM-5.3-Flash 的权重更新相等与短程 rollout/trainer 对数概率差记录；长训和跨集群结论仍未独立复现。
  - 作者给出 64 张 GB300 GPU（16 台四 GPU 节点）、GLM-5.2 744B-A40B 的全异步 terminal-coding RL 案例，前 30 步中位 step time 为 263 秒。
  - 本次复评确认核心仓库持续活跃，已包含 NVFP4 fake-QAT 融合 kernel 与 routed-expert 限定等后续提交。
  - 2026-10-06 复评：arXiv 仍为 9 月 8 日 v1；对应 Miles 仓库最新正式版仍是 9 月 26 日 v0.1.1，暂未见足以改变论文结论的独立验证。
- missing_evidence:
  - 大规模性能和稳定性主要来自作者自报，缺少第三方集群复现。
  - 安装复杂度、故障恢复、资源利用率和不同后端组合的完整对照仍不足。
  - 本次复评只确认 v0.1.0 仍为最新发布，未见独立集群复现。
- known_assets:
  - 论文
  - 成熟核心仓库
  - 训练与异步 recipe
  - 文档、测试和工具
- next_review_focus:
  - 第三方小规模与多节点复现
  - 异步 rollout 的 staleness、故障恢复和可重复性
  - 权重同步方式的通信开销及不同训练后端对照
- discovery_source: Hugging Face Daily Papers / arXiv / 作者 GitHub
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Tue, 8 Sep 2026 07:35:47 UTC (248 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：论文仍v1；项目正式0.2触发复评，multimodal token-space/typedconfig与旧0.1稳定性机制分别记录；论文与项目评级不互相替代。

## 2609.04971

- title: BeaconKV: Key-Value Cache Compression Guided by Beacon Queries for Efficient Large Reasoning Model Inference
- url: https://arxiv.org/abs/2609.04971
- direction: LLM Serving / KV cache / 长上下文推理
- first_seen: 2026-09-10
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Fri, 4 Sep 2026 10:23:16 UTC (317 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：官方abs仍v1；BeaconKV旧长推理压缩/吞吐条件与超参限制保留，当前未完成新核心/强基线复跑。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 通过代表性 beacon query 估计历史 token 被远距离重访的重要性，无需重新训练模型。
  - 作者在四个开放推理模型上报告最高 5.8× 显存压缩、超过 4.3× 吞吐提升，并已公开核心实现和评测脚本。
- missing_evidence:
  - 2026-10-02 官方仓库仍仅两次提交；评测脚本可运行，但未确认生产 serving 集成或可核验的独立同条件复跑。
  - 仓库提交和外部采用仍少，缺少第三方复现与生产 serving 集成。
  - 不同 batch、序列结构、硬件与 FlashAttention 版本下的收益稳定性未知。
  - 本次复评未确认独立 benchmark 或正式 serving 集成。
  - 2026-09-23 复评确认仓库仍提供 SeerAttention-R/simple-evals 路径和配置，但未见新的独立结果。
- known_assets:
  - 论文
  - 作者核心代码
  - 评测脚本
- next_review_focus:
  - 独立长上下文与推理任务复现
  - 真实 serving 的延迟、吞吐、显存和质量 Pareto
  - vLLM/SGLang 集成及多种注意力后端兼容性
- discovery_source: Hugging Face Daily Papers / arXiv / 作者 GitHub

## 2609.10226

- title: Φ-Bench: Can Large Language Models Engineer the Infrastructure That Powers Them?
- url: https://arxiv.org/abs/2609.10226
- direction: AI 系统 / Coding Agent / Kernel / Runtime / Benchmark
- first_seen: 2026-09-11
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v2（Thu, 15 Oct 2026 08:37:54 UTC (2,338 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs与作者仓库README复核：离线基础设施任务评分仍不能替代独立跨硬件校准，论文与同名代码去重，原评级保留。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 85 个任务覆盖 55 个 kernel function completion、20 个长周期仓库实现和 10 个端到端系统优化。
  - 官方仓库提供自包含 Dockerfile、离线求解与评分、统一 runner、任务索引；75 个任务包含待修改仓库，83 个有参考解。
- missing_evidence:
  - 刚发布，缺少第三方跨硬件复现、独立基准结果和长期防污染验证。
  - 部分性能 anchor 绑定 NVIDIA H20 或 Intel Sapphire Rapids，换硬件需要重新校准。
  - 2026-09-15 复评未发现新的独立 Agent 复跑、跨硬件校准或稳定 release。
  - 2026-09-20 复评未发现新的独立复跑、跨硬件校准或正式 leaderboard。
- known_assets:
  - 论文
  - benchmark tasks
  - Docker environments
  - task runner
  - scoring and oracle assets
- next_review_focus:
  - Codex、Claude Code 等 Agent 的独立复跑结果
  - 跨 GPU/CPU 的 anchor 校准与可重复性
  - 测试泄漏、污染和任务维护机制
- discovery_source: Hugging Face Daily Papers / arXiv recent / 作者 GitHub

## 2609.08149

- title: SWE-Bench Pro Verified: A Reliable Benchmark for Software Engineering Agents
- url: https://arxiv.org/abs/2609.08149
- direction: Coding Agent / Evaluation / Benchmark Safety
- first_seen: 2026-09-11
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v3（Fri, 9 Oct 2026 02:16:00 UTC (1,395 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；Verified选择/测试构造与污染风险仍按既有缺口观察，当前没有足以改变质量判断的新独立oracle审计。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 系统识别金标准解答与隐藏评测信息泄漏造成的 reward hacking，以及错误题目描述和测试范围问题。
  - 提供 anti-hacking 与最小任务修正后的 Verified 数据，重新评测显示部分模型明显低于既有报告。
- missing_evidence:
  - 需要外部团队独立复跑并审计任务修订准则和隔离设计。
  - 尚缺长期 leaderboard 采用、污染监控和不同 harness 的系统对照。
  - 2026-09-15 复评仅发现解读文章与论文结果复述，未发现独立全量复跑或 leaderboard 迁移。
  - 2026-09-20 复评出现新的外部解读，但仍未确认独立全量复跑、修订审计或正式 leaderboard 迁移。
- known_assets:
  - 论文
  - verified dataset
  - 使用文档
- next_review_focus:
  - 第三方复现与 leaderboard 迁移
  - 防泄漏机制是否影响正常 Agent 功能
  - 修订任务的一致性和持续维护流程
- discovery_source: arXiv recent / Hugging Face Daily Papers / AgentCompass

## 2609.09134

- title: Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails
- url: https://arxiv.org/abs/2609.09134
- direction: Agent / Harness / Fine-tuning / On-policy correction
- first_seen: 2026-09-11
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Tue, 8 Sep 2026 17:53:49 UTC (181 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs增量核验，协同进化收益仍需等预算与冻结验收环境对照，未新增足以更改评级的证据。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - 七类企业 Agent 任务中，直接模仿专家完整轨迹让 Qwen3-Coder 和 Gemma 4 在全部任务上倒退 4～30 分。
  - 只重写较弱模型 on-policy rollout 的失败回合，可在保留原生规划风格的同时结合 harness 演化与模型适配。
- missing_evidence:
  - 尚未确认公开代码、数据或可复现 harness 配置。
  - 缺少更多模型、任务、第三方复现及总训练和推理成本数据。
  - 2026-09-16 复评仅发现领域索引收录，未发现作者代码、训练 recipe 或独立复跑。
  - 2026-09-21 复评仍未发现作者代码、数据、训练 recipe 或独立复现；论文页面也未出现可执行资产。
- known_assets:
  - 论文
- next_review_focus:
  - 代码、任务与训练 recipe 是否发布
  - 模型—harness 不匹配的独立复现
  - 与 DAgger、局部蒸馏等 on-policy 方法的系统对照
- discovery_source: arXiv recent

## 2609.10715

- title: NCP-ArchPreview Technical Report: Moving towards Latent Space Language Models through Next Concept Prediction
- url: https://arxiv.org/abs/2609.10715
- direction: 基础模型 / 预训练 / Latent Language Model
- first_seen: 2026-09-12
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Wed, 9 Sep 2026 18:12:43 UTC (2,701 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：官方abs仍v1；17exports load smoke不等benchmark复现，完整训练与独立后端一致性缺口保持。
- status: active
- quality: B
- maturity: M1
- personal_value: medium
- main_evidence:
  - 8.9B 参数模型在 5.73T Dolma-3 tokens 上联合训练 NTP 与离散 next-concept prediction，并提供参数对齐消融。
  - 作者报告以 51.3% 的 token 达到 OLMo-3-7B 最终预训练 loss，完整训练下游宏平均提升 2.45 分，并已公开模型 checkpoints。
  - 新公开 `LUMIA-Group/ncp_olmo_eval` 0.1.1，提供 vLLM 插件、不可变模型注册、固定 seed/prompt 和 GSM8K、SciQ、Core88、RULER、HELMET 的 fail-closed 评测流程；17 个公开 checkpoint 已完成加载 smoke test。
  - 2026-09-22 复核作者评测仓库与公开检索，未见完整训练 recipe 或独立参数对齐复现，原有等级不变。
- missing_evidence:
  - 缺少独立复现、完整训练代码和端到端训练成本审计。
  - NCP 目标、额外参数与训练数据处理各自贡献仍需外部拆分验证。
  - 新评测仓库仍属作者团队资产，且 load/route smoke 不等同于分数复现或原生后端等价。
- known_assets:
  - 论文
  - 模型 checkpoints
  - 架构与消融结果
  - vLLM 评测与长上下文 benchmark 工具
- next_review_focus:
  - 完整训练 recipe 与代码是否发布
  - 参数对齐的第三方复现
  - latent space 在领域适配和 speculative decoding 中的实际收益
- discovery_source: Hugging Face Daily Papers / arXiv recent / 官方模型资产

## 2609.05903

- title: EvoSafeHarness: Evolving Model- and Domain-Specific Harnesses for Securing Agents
- url: https://arxiv.org/abs/2609.05903
- direction: Agent / Safety / Harness / Tool Use
- first_seen: 2026-09-12
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v2（Wed, 14 Oct 2026 08:52:25 UTC (741 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；安全成功、任务收益与oracle覆盖分别判断，独立复跑及原始资产缺口保留。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 对冻结 victim model 联合搜索自然语言 policy 与三个可执行 tool-call hook，并用 fresh-context adversary 抑制 benchmark 字面过拟合。
  - 作者在四类 Agent benchmark 上报告更好的安全—效用前沿；官方仓库提供三类领域、冻结划分、评测平台和可运行 bundle。
- missing_evidence:
  - 结果仍以作者自报为主，缺少第三方复现和跨更多真实业务域验证。
  - 搜索依赖外部模型、judge、Docker 与 DecodingTrust-Agent，成本和可移植性尚不清晰。
  - 2026-09-23 复评未确认新增独立复现或生产权限系统集成。
- known_assets:
  - 论文
  - 作者核心代码
  - domain specs 与冻结 splits
  - evaluation platform
- next_review_focus:
  - 第三方复现与自适应攻击下的稳定性
  - harness 搜索成本、误拒绝与迁移性
  - 在生产 Agent 权限系统中的集成
- discovery_source: Hugging Face Daily Papers / arXiv / 作者 GitHub

## 2608.27875

- title: HyQuant: Hybrid-Precision Quantization for LLM Attention
- url: https://arxiv.org/abs/2608.27875
- direction: LLM Serving / Attention / KV cache / 低比特量化
- first_seen: 2026-09-12
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v3（Wed, 16 Sep 2026 01:12:44 UTC (16,996 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；低比特质量与端到端真实部署成本仍待同条件测量，未以摘要吞吐替代服务证据。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 保留 top-5% 垂直线 token 与局部窗口为高精度，其余 attention/KV cache 低比特化，并以 Triton 融合反量化和 attention。
  - 作者在多种 8B～32B 模型上报告近全精度质量、1.32～3.58 倍 decode kernel 加速和 1.04～1.17 倍端到端 decode 加速。
- missing_evidence:
  - 所有论文实验均在单张 H100 80GB 上完成，缺少第三方、跨硬件和并发 serving 复现。
  - 仓库提交历史很短，尚无 vLLM/SGLang 等生产框架集成。
  - 2026-09-23 复评仍未确认 vLLM/SGLang 集成、跨硬件结果或第三方复跑。
- known_assets:
  - 论文
  - Triton kernels
  - model patches 与 hybrid KV cache
  - evaluation scripts 与 smoke test
- next_review_focus:
  - 独立质量—显存—延迟复现
  - 并发与 batch 场景的端到端收益
  - vLLM/SGLang 集成和跨 GPU 支持
- discovery_source: Hugging Face Daily Papers / arXiv / 作者 GitHub

## 2609.11917

- title: Data Scarcity and Model Sparsity: Mixtures-of-Experts Overfit More to Repeated Data
- url: https://arxiv.org/abs/2609.11917
- direction: 基础模型 / MoE / 数据效率 / 训练稳定性
- first_seen: 2026-09-13
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v2（Wed, 7 Oct 2026 17:52:42 UTC (1,408 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；数据稀缺假设与污染/数据重复、额外训练预算仍须独立区分，维持原判。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - 对约 80M～1B active parameters、最高 8.5B total parameters 的 dense 与 MoE 模型进行重复数据对照。
  - 作者发现 MoE 在约 4 次重复后即明显受损，重复 32 次后基本丧失相对 dense 的优势；强 masking 可缓解但不能替代独特数据。
  - arXiv 于 2026-10-07 修订至 v2；截至 2026-10-12 仍未核实公开训练代码或独立复现，维持观察。
- missing_evidence:
  - 尚未确认公开代码、训练 recipe 或第三方独立复现。
  - 需要在更多 router、数据组成、模型规模和训练预算下验证结论边界。
- known_assets:
  - 论文
  - 多规模实验与消融
- next_review_focus:
  - 代码和训练配置是否发布
  - 路由固化、专家专门化与泛化退化的独立验证
  - 数据去重、masking 与其他正则方法的系统对照
- discovery_source: arXiv recent

## 2609.11294

- title: Memory Compression for High-Fanout Agent Sandboxes
- url: https://arxiv.org/abs/2609.11294
- direction: Agent Infrastructure / Sandbox / Operating Systems / Memory
- first_seen: 2026-09-13
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Thu, 10 Sep 2026 09:25:43 UTC (800 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；压缩比例与工具调用质量/总成本仍分别判断，当前未补新完整独立证据。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - 利用模板内、模板间和沙箱间的页冗余，并把压缩安排到 LLM 等待阶段、在恢复路径预取。
  - 作者报告沙箱内存容量最高提升 8.7 倍，Linux 基线为 2.1 倍，并把激进压缩 slowdown 从 3.1 倍降至 1.40 倍。
  - 2026-09-22 定向复核未找到可核验的 AgentZip 实现或独立尾延迟复跑，维持观察。
- missing_evidence:
  - 尚未确认公开实现、可复现 workload 或第三方验证。
  - 页共享边界、尾延迟、压缩 CPU 成本和多租户隔离影响仍需审计。
- known_assets:
  - 论文
  - 系统设计与作者评测
- next_review_focus:
  - 代码、工作负载和复现脚本是否发布
  - 与写时复制、快照和常规内存压缩的完整对照
  - 高并发下的恢复尾延迟、CPU 成本与隔离安全
- discovery_source: arXiv recent

## 2609.13134

- title: Rethinking Heterogeneous System Disaggregation for Subquadratic Attention
- url: https://arxiv.org/abs/2609.13134
- direction: LLM Serving / Heterogeneous Systems / Subquadratic Attention
- first_seen: 2026-09-15
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Fri, 11 Sep 2026 17:55:45 UTC (1,061 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：官方abs仍v1；真实8B200 proxy与Rubin/LPX模型预测保持分开，本轮未新增目标硬件独立证据。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - SQD 按二次与次二次注意力的状态和算术强度拆分 decode，而非沿用 attention/FFN 的统一拆分。
  - 作者在 8×B200 异构系统代理上报告 31%～56% token/J 提升，Rubin+LPX 解析模型报告最高 3.6 倍吞吐。
- missing_evidence:
  - 核心数据来自系统代理与解析模型，缺少真实异构集群的生产复现。
  - 尚未确认公开调度器实现、端到端服务代码或独立评测。
  - 本次复评未确认真实异构硬件实测或新代码资产。
  - 2026-09-24 复评仍未确认公开调度器、模拟器或真实异构集群复现。
- known_assets:
  - 论文
  - 系统代理实验
  - 解析模型
- next_review_focus:
  - 代码、模拟器和完整配置是否公开
  - 真实 Rubin/LPX 或多机系统上的吞吐、能效和尾延迟
  - 不同稀疏、线性、滑窗注意力模型的质量与调度敏感性
- discovery_source: arXiv recent

## 2609.12471

- title: AMDKernelVault: Large-Scale Datasets and Agentic Training for AMD GPU Kernel Optimization
- url: https://arxiv.org/abs/2609.12471
- direction: AMD GPU / HIP / Triton / Kernel Agent / Training Data
- first_seen: 2026-09-15
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Fri, 11 Sep 2026 06:14:05 UTC (267 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：官方abs仍v1；HIP kernel生成与外置reference/cases资产边界保持，完整跨ROCm成本/质量深核待。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 开放 62,153 个执行验证 HIP kernel、39,893 个 Triton kernel 与 2,377 个 ROCm Libraries QA 条目。
  - Qwen3-8B 经 SFT 和执行感知 RL 后，在三项作者评测上获得对照模型中最高正确率，并公开数据与生成/训练代码。
- missing_evidence:
  - 当前主要是作者自评，缺少跨 AMD GPU 代际、编译器版本和外部团队复现。
  - 正确率领先未转化为全面的编译率或速度领先。
  - 本次复评未确认跨硬件或 ROCm 版本的独立结果。
  - 2026-09-24 复评确认数据集与 AMD-AGI/hip_kernel_llm_lab 仍可访问，未见新的跨代 GPU 独立验证。
  - 2026-10-03 复核作者仓库与论文，仍未见跨代 GPU 或独立速度复现。
- known_assets:
  - 论文
  - 数据集
  - kernel 生成流水线
  - 训练代码
- next_review_focus:
  - 数据与代码的可运行性、许可证和去重污染审计
  - 跨 MI300/MI350 等硬件与 ROCm 版本的复现
  - correctness、compilation、speedup 三类指标的独立对照
- discovery_source: arXiv recent / 作者 GitHub / Hugging Face

## 2609.12742

- title: Skill Issue: Lessons from Optimizing Repository SKILLs for Coding Agents
- url: https://arxiv.org/abs/2609.12742
- direction: Coding Agent / Repository Knowledge / SKILL Optimization / Evaluation
- first_seen: 2026-09-15
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Fri, 11 Sep 2026 11:41:29 UTC (100 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：官方abs仍v1；三个Kotlin任务与4.9pp原范围保留，当前未新增广泛任务独立检验。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - 从合并 PR 回退构造统一基线任务，以同一 Agent 有无 SKILL 文档的成对差值衡量收益。
  - 三个 Kotlin 仓库上 GEPA 文档平均提升 4.9 个百分点，SkillOpt 仅提升 0.1 个百分点；作者明确指出样本量不足以区分前者与运行方差。
- missing_evidence:
  - 仅覆盖三个 Kotlin 仓库，任务量和语言、框架多样性不足。
  - 尚未确认公开任务集、完整运行轨迹和跨 Agent 复现。
  - 本次复评未确认作者新公开的任务集或复跑轨迹。
  - 2026-09-24 复评仍未找到作者代码或完整运行轨迹；现有外部讨论未构成独立复现。
- known_assets:
  - 论文
  - 真实 PR 回退式评测方法
- next_review_focus:
  - 数据、代码和重复运行轨迹是否公开
  - 跨语言、跨 Agent 的 SKILL 收益与运行方差
  - 文档可读性、维护成本与任务指标的相关性
- discovery_source: arXiv recent

## 2609.15989

- title: Corrupt Plans, Clean Traces: Evading Chain-of-Thought Monitoring with Plan Injection
- url: https://arxiv.org/abs/2609.15989
- direction: Agent Safety / Chain-of-Thought Monitoring / Prompt Injection
- first_seen: 2026-09-16
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Mon, 14 Sep 2026 18:33:27 UTC (1,579 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；plan injection的威胁模型、权限前置和误报缺口仍待，不凭单一攻击成功率升级。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - 在多类 monitorability benchmark 上报告 25%～33% 的监控逃逸率，并扩展到 DeepSeek-R1。
  - Actor 会把注入计划改写为自身推理；向 Monitor 提供更多上下文或预算有时反而降低检测。
- missing_evidence:
  - 缺少生产 Agent、真实工具调用与多轮记忆环境的第三方复现。
  - 尚未确认公开代码、完整攻击集和稳健防御基线。
  - 2026-09-20 复评仍未确认公开实现或第三方生产 Agent 复现。
- known_assets:
  - 论文
- next_review_focus:
  - 代码与攻击数据是否公开
  - 上下文来源标注、引用追踪和 Monitor 隔离的防御效果
  - 跨模型、跨任务独立复现
- discovery_source: arXiv cs.AI recent

## 2609.15982

- title: The Router Within: Eliciting Native Skill Routing from a Frozen LLM
- url: https://arxiv.org/abs/2609.15982
- direction: Agent / Skill Routing / Representation Probing / Context Efficiency
- first_seen: 2026-09-16
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v2（Mon, 28 Sep 2026 16:07:23 UTC (1,760 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；路由与模型本体能力、额外推理预算保持分离，未新增强同预算独立比较。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - 以两个线性映射读取冻结 LLM 中间层状态，先召回 Skill、再用模型自身判断复排，避免把完整 Skill 元数据放入上下文。
  - 作者报告 Qwen3-32B 相对带 1.2B～16B 外部参数的基线最高提升 13.4 分，中途触发 Skill 时最高提升 21.9 分。
- missing_evidence:
  - 缺少公开实现、SkillTraj 数据审计和独立跨模型复现。
  - Skill 库漂移、安装态缓存成本和线性映射迁移成本尚不清楚。
  - 2026-09-20 复评仍未确认代码与 SkillTraj 数据正式公开。
- known_assets:
  - 论文
  - SkillTraj benchmark 描述
- next_review_focus:
  - 代码与 372 条轨迹是否公开
  - 跨 backbone 与动态 Skill 库的迁移稳定性
  - 与低成本 embedding/retrieval 的等预算对照
- discovery_source: arXiv cs.LG / cs.AI recent

## 2609.15983

- title: Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science
- url: https://arxiv.org/abs/2609.15983
- direction: Multi-Agent / Harness / Long-Horizon Research / Theorem Proving
- first_seen: 2026-09-16
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v2（Tue, 15 Sep 2026 16:53:37 UTC (89 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；Stellar的既有任务和成本边界保留，本轮未新增完整外部资产复跑。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - 以并行策略探索、readiness gate、章节级依赖、定向反证和重叠随机采样树聚合组织长程证明。
  - 作者报告 TCS-Bench 71.0%，并以带执行反馈的证明流水线解决 222 道 Codeforces 题中的 218 道。
- missing_evidence:
  - 所称开放问题新结果需要领域专家与正式评审确认。
  - 缺少完整实现、推理成本、消融和不同模型的独立复现。
  - 2026-09-20 复评仍未确认完整实现、公开轨迹或专家验证更新。
- known_assets:
  - 论文
  - Google Antigravity Teamwork 中的 Long Proof 集成说明
- next_review_focus:
  - 代码、轨迹与研究产物是否公开
  - TCS-Bench 污染、判分协议和成本对照
  - 新数学结果的专家验证状态
- discovery_source: arXiv cs.AI recent

## 2609.19134

- title: ScienceIDE: Turning World's Scientific Codebase into Agent Learnable Environments
- url: https://arxiv.org/abs/2609.19134
- direction: AI for Science / Agent 环境 / 科学软件验证
- first_seen: 2026-09-18
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v2] Sat, 7 Nov 2026 05:47:25 UTC (883 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-16增量复评：arXiv仍11-07 v2；正确作者aitofound/ScienceIDE当前README仍15/64环境、30/85任务，分母/preview/heldout与既有结论一致。Gen-Verse后续全资产尚未核，不新增独立oracle/跨库迁移证据，B/M1保持。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 将科学仓库、专家案例与验收条件组织为可执行、可验证的 Agent 学习环境。
  - 作者仓库已公开 15/64 个环境、30/85 个高难任务、SFT/RL 代码、执行验证器及 4B/9B/72B PhAI-IDE 模型。
  - 项目规划覆盖 64 个环境、27 个代码库和 2,812 个任务；本次复评确认资产结构已足以审查环境构建和验收逻辑。
- missing_evidence:
  - 公开任务只是子集，作者自报收益尚待独立复跑。
  - 领域覆盖、数值验证充分性与跨科学软件迁移仍不明确。
  - 不同 benchmark 的模型收益不一致，部分 HumanEvalFix 结果下降。
- known_assets:
  - 论文
  - 部分环境与任务
  - 验证器
  - 作者代码
  - SFT/RL 训练代码与模型 checkpoints
- next_review_focus:
  - 公开环境与任务是否扩展
  - 第三方科学代码修复复现
  - 与普通单元测试及 benchmark 污染的对照
- discovery_source: Hugging Face Daily Papers / arXiv / 作者 GitHub

## 2609.19969

- title: DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression
- url: https://arxiv.org/abs/2609.19969
- direction: 基础模型 / 长上下文 / KV cache / Serving
- first_seen: 2026-09-19
- last_review: 2026-11-23
- next_review: 2026-11-30
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 2026-10-18 复评：论文仍为 v1；vLLM 的 GB300 专用 decode PR 是服务实现新证据，不能据此确认 CSA2/FP4 KV 全链路或独立长上下文质量复现。
  - 官方技术报告与开放模型资产说明 CED、CSA2、FP4 KV 和 SWA Bounded Replay 的协同设计。
  - 作者报告全局 KV 常驻 HBM 约 890 bytes/token，长期持久缓存约为 V4-Flash 的八分之一。
  - 2026-10-11 复评：原论文仍为初版；尚未核实独立长上下文质量与成本复现，完整 CSA2/FP4 KV 部署路径仍待确认。此前 vLLM v0.30.0 已列 DeepSeek-V4.1 支持，但不能据此推断其实现了论文全部缓存机制。
- missing_evidence:
  - 成本、精度和吞吐结果主要为模型团队自报，缺少独立同等硬件验证。
  - 552B backbone 和 1M context 的复现资源门槛高。
- known_assets:
  - 论文
  - 官方模型 checkpoint
  - 模型卡与部署说明
- next_review_focus:
  - vLLM/SGLang 等后端对 CSA2/FP4 KV 的真实支持
  - 独立长上下文质量与 HBM/SSD 成本测量
  - CED prefill/decode 效率的公平基线
- discovery_source: Hugging Face Daily Papers / arXiv / DeepSeek 官方模型卡
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 17 Sep 2026 09:43:10 UTC (1,083 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-16增量复评：论文仍09-17 v1；原始PR确认61395于11-13、61725于11-10合入main，62009此前已合入。核配置/调度与权重loader差异，本期分别报告实现交付增量；不宣称所有稳定包均含补丁、CSA2/FP4KV全链或独立长上下文质量完成。B/M1保持。

## 2609.20519

- title: SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness
- url: https://arxiv.org/abs/2609.20519
- direction: Coding Agent / Harness / Context Compression / Evaluation
- first_seen: 2026-09-19
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Thu, 17 Sep 2026 14:58:29 UTC (5,570 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；既有SoL-Pi方法和硬件条件保持，完整可复跑核心与同预算强基线仍待；不与仓库release空混为无commit。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 作者在 51 项 EdgeBench 任务报告接近基线完成度、token 传输降约 44.7%～49.0%。
  - 官方仓库提供 Pi 独立扩展、四种可选机制、配置和测试。
  - 2026-09-23 复评确认 19 个测试文件、140 项测试已覆盖 Pi 0.85.1 与 0.84.2，公开兼容性与安全边界文档更完整。
- missing_evidence:
  - 缺少第三方跨模型和任务分布复跑，API 成本约降三分之一尚需验证。
  - 观察压缩与摘要机制的错误隐藏风险需要实际任务审计。
  - 兼容性证据仍来自作者仓库，未见独立长周期任务复现。
- known_assets:
  - 论文
  - 核心扩展代码
  - 配置与测试
- next_review_focus:
  - 独立成功率—成本 Pareto
  - 观察存档与压缩失败回退的正确性
  - 长周期、多线程 Agent 场景的迁移性
- discovery_source: Hugging Face Daily Papers / arXiv / NVIDIA 官方 GitHub

---

## 2609.22068

- title: CodeMidas: Scaling Agentic Coding RL Environments from Code Itself
- url: https://arxiv.org/abs/2609.22068
- direction: Coding Agent / RL / 可验证环境合成
- first_seen: 2026-09-22
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Fri, 18 Sep 2026 17:55:17 UTC (237 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；CodeMidas的任务收益与合成/训练总预算、独立测试完整性仍按原缺口观察。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - 从源代码现有功能合成行为规范、移除目标实现并用原始代码执行构造 verifier；经泄漏和解题 rollout 筛选出 3,185 仓库的 5,545 项任务。
  - 作者用同一 MiMo-V2.5 基座报告 DeepSWE 10.0%→21.7%、Terminal-Bench v2.1 63.7%→72.2%，并给出高质量 3k 优于未清洗 8k 的消融。
- missing_evidence:
  - 尚未核验公开任务集、核心环境合成代码、训练 recipe 与第三方复现。
  - 需进一步审查任务泄漏、verifier 的假阳/假阴及跨基座泛化。
- known_assets:
  - 论文及实验细节
- next_review_focus:
  - 代码、任务集和训练配置是否发布
  - 独立复跑与强合成环境基线对照
- discovery_source: arXiv recent cs.AI

## 2609.21509

- title: The Communication Bottleneck: A Round-Trip Study of Tree-Structured Expression Serialization in Language Models
- url: https://arxiv.org/abs/2609.21509
- direction: Agent 通信 / 结构化表示 / Evaluation
- first_seen: 2026-09-22
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v2（Mon, 21 Sep 2026 07:59:14 UTC (465 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；通信效率需要总字节/延迟和真实任务质量共同成立，没有新独立端到端证据。
- status: active
- quality: B
- maturity: M0
- personal_value: medium
- main_evidence:
  - 用表达式→文字题→表达式和符号等价 oracle 隔离树结构在自然语言通信中的损失，对 16 个模型两两组合测量。
  - 报告收发模型调换可带来最高 60.4 个百分点差异，并测试约 3,600 样本微调与异域迁移。
- missing_evidence:
  - 任务域偏窄，尚需真实多 Agent、代码或工具状态传递验证。
  - 尚未核验公开数据、评测实现及独立复跑。
- known_assets:
  - 论文
- next_review_focus:
  - 实验代码与数据发布
  - 结构化 IR/JSON 与自由文本的同预算比较
- discovery_source: arXiv recent cs.AI

## 2609.24974

- title: Harness-Zero: Harness Distillation via Agent-as-Harness
- url: https://arxiv.org/abs/2609.24974
- direction: Agent Harness / Distillation / Tool Use / SFT
- first_seen: 2026-09-23
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v2] Wed, 18 Nov 2026 19:20:46 UTC (424 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：官方abs仍v1；reviewer轨迹与SFT遮蔽、跨域LoRA以及约2.4x采集成本旧证据保留，没有新独立跨harness泛化。
- status: active
- quality: A
- maturity: M1
- personal_value: high
- main_evidence:
  - 让 harnessing agent 在执行前审阅并改写 student 响应，再在目标 harness 动作空间内构造 SFT 轨迹，把专用 harness 诱导的行为蒸馏进权重。
  - 2026-10-05 深评核对 Qwen3.5-9B 三域分别训练的检查点：简易 harness 宏平均 23.3%→44.3%，超过未训练底座加优化 harness 的 41.7%；USPTO 领域仍为 30%<38%。
  - 官方仓库公开三域任务集、harness bank、rollout/SFT 代码、Docker 环境、测试与三个 LoRA checkpoints；2026-10-12 arXiv 尚无新版。
- missing_evidence:
  - 结果均为作者自报，缺少第三方跨模型复跑；三个 LoRA 检查点按领域分别训练，宏平均不代表一个通用检查点。
  - USPTO 消融显示强教师直接轨迹训练仅 12%、带专用 harness 的教师轨迹训练为 3%、规则指导逐步纠错为 30%；但每步额外审阅调用使该域平均轨迹收集耗时约 2.4 倍。
  - 权重内行为在 harness 更新、分布外任务和错误恢复上的稳定性未知。
- known_assets:
  - 论文
  - 核心代码与测试
  - 三域任务集与 harness bank
  - rollout/SFT recipe
  - LoRA checkpoints
- next_review_focus:
  - 第三方端到端复跑与成本核算
  - 跨基座、跨 harness 的消融与迁移
  - 分布外稳健性及行为更新成本
- discovery_source: arXiv cs.AI recent / Hugging Face Daily Papers / 作者 GitHub

## 2609.26779

- title: CliffCompaction: Cost-Efficient Compaction for Long-Horizon Coding Agents
- url: https://arxiv.org/abs/2609.26779
- direction: Coding Agent / Context Compaction / Cost Efficiency / Reliability
- first_seen: 2026-09-24
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Tue, 22 Sep 2026 17:55:59 UTC (417 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；Cliff的原假设与失败样本保留，当前未取得可据以改变结论的独立复跑。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 采用删除与截断而非生成式重写，并始终从原始历史重新压缩，避免“摘要的摘要”累积漂移。
  - 作者报告 Terminal-Bench 成本最高下降约 50%，KernelBench 长轨迹收益在 200/400 步分别达 2.23 倍/3.58 倍。
  - 官方 MIT 仓库提供透明 API 代理、Claude Code/Codex 配置、测试、shadow 模式和失败透传路径。
- missing_evidence:
  - 结果仍为作者自报，仓库刚公开且规模较小，缺少跨模型、跨 harness 的第三方复跑。
  - 长工具输出删除可能丢失关键证据，前缀稳定假设与客户端原生压缩的交互需实测；2026-09-30 复核仓库仍有核心代理、配置及 tests，但未见独立复跑。
- known_assets:
  - 论文
  - 核心代理代码
  - CLI 与系统服务配置
  - tests
- next_review_focus:
  - 独立任务成功率—token 成本复跑
  - tool result 删除的错误模式与恢复路径
  - Codex/Claude Code 版本变化下的前缀稳定性
- discovery_source: arXiv recent cs.AI / 作者 GitHub

## 2609.26777

- title: SWE-Serve: A Benchmark for Agentic Inference Engineering
- url: https://arxiv.org/abs/2609.26777
- direction: Coding Agent / LLM Serving / Systems Benchmark / SGLang
- first_seen: 2026-09-24
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Tue, 22 Sep 2026 17:54:59 UTC (966 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs及作者README复核；SWE-Serve的服务指标与任务通过率不相互替代，真实多租户/长尾预算仍待。
- status: active
- quality: B
- maturity: M1
- personal_value: high
- main_evidence:
  - 从 83 个已合并 SGLang PR 构造 53 个生产推理工程任务，覆盖 12 个 CPU 与 41 个单 H100 任务。
  - 作者对 627 个补丁报告：仅跑本地测试时通过率 69.4%，加入 live-server verifier 后降至 45.9%；跨 runtime 任务也明显更难。
  - NVIDIA 官方仓库公开任务、隐藏 verifier、参考解、Harbor runner、closed-book 网络隔离和三次运行配置。
- missing_evidence:
  - benchmark 仅来自 SGLang，且 GPU 复跑需要 H100、较大磁盘和内存资源。
  - 任务与榜单刚公开，2026-09-30 复核官方仓库后仍缺独立复跑、verifier 缺陷审计和跨推理引擎迁移。
- known_assets:
  - 论文
  - 53 项 benchmark
  - verifier 与参考解
  - runner 和复跑配置
- next_review_focus:
  - 独立榜单复跑与任务缺陷修订
  - 扩展到 vLLM、TensorRT-LLM 等 runtime
  - live-server verifier 的假阳性、资源隔离与稳定性
- discovery_source: NVIDIA Technical Blog / arXiv recent / NVIDIA 官方 GitHub

## 2609.26457

- title: Recursive Self-Improvement of AI Research Agents
- url: https://arxiv.org/abs/2609.26457
- direction: AI Research Agent / Recursive Self-Improvement / Evaluation
- first_seen: 2026-09-24
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者abs当前v1（Tue, 22 Sep 2026 14:12:13 UTC (326 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验；递归改进的冻结外部验收、搜索成本和泛化缺口保留，当前不因叙事升级。
- status: active
- quality: B
- maturity: M0
- personal_value: high
- main_evidence:
  - AIDE² 在八天连续运行中完成七轮对自身研究 Agent 的改进，并在冻结的留出问题上报告总体泛化增益。
  - 论文把奖励投机作为核心风险审计，报告人工检查后相关比例由 55% 降至 32%。
- missing_evidence:
  - 尚未确认官方代码、完整轨迹、冻结评测集或可重复运行 recipe。
  - 单次长期实验与作者自评不足以区分真实能力提升、搜索偏差和评测适配。
- known_assets:
  - 论文
  - 作者项目说明
- next_review_focus:
  - 官方代码、完整轨迹与评测集是否发布
  - 独立长周期复现及同预算基线
  - 奖励投机、回归和停止条件的外部审计
- discovery_source: arXiv recent cs.AI / missed-item backfill


## 2609.39903

- title: OSWorld-Science: A Benchmark of Computer Use Agents for Learning and Using Scientific Software
- url: https://arxiv.org/abs/2609.39903
- direction: AI for Science / GUI Agent / 可执行评测
- first_seen: 2026-10-02
- last_review: 2026-11-25
- next_review: 2026-12-02
- status: active
- quality: B
- maturity: M1
- personal_value: medium
- main_evidence:
  - 2026-10-13 复评：论文仍为 9 月 30 日 v1；已核对 DiscoAILab/OSWorld-Science 官方仓库公开，但仍未确认独立完整复跑或评分器审计。
  - 146 个专家设计任务覆盖 7 个科学领域、14 种软件配置，使用应用状态与产物执行评测，比较 12 个 VLM。
  - 官方 GitHub 提供 harness、评测器、配置、测试和运行入口；项目页链接官方数据与 VM 镜像。
  - 2026-10-06 复评：arXiv 仍为 9 月 30 日 v1；项目代码入口本次未能独立打开，未确认新的完整复跑或评分器审计，继续观察。
- missing_evidence:
  - 论文刚发布，尚缺第三方完整复跑；部分 EEGLAB/Windows Ansys 镜像未公开，完整镜像下载约 200 GB。
  - 需核对逐任务评分器、任务泄漏与模型/提示配置对结论的影响。
- known_assets:
  - paper and project page
  - core benchmark code and tests
  - task data and available VM images
  - example trajectories
- next_review_focus:
  - 可运行任务范围与评分器审计
  - 独立复跑及成本/质量比较
  - 是否出现模型能力与 harness 影响的可分离对照
- discovery_source: arXiv recent cs.AI / Hugging Face Daily Papers / 作者项目页

---
- last_review_result: 11-25增量复评：原abs仍09-30v1，146任务论文与先前已核164任务/8runner公开README不能混用；本轮未新增评分器核心审计或完整VM复跑，保留B/M1。

# Active GitHub

> 上限：20。  
> 未到 `next_review` 且无重大触发事件时，不重复深评。

<!--
推荐条目格式：

## owner/repo

- repo:
- url:
- direction:
- first_seen:
- last_review:
- next_review:
- status: active
- quality: A | B | C
- personal_value: high | medium | low
- last_release:
- last_commit_or_major_delta:
- main_evidence:
  - ...
- missing_evidence:
  - ...
- known_assets:
  - core code
  - demo
  - benchmark
- next_review_focus:
  - ...
- discovery_source:
-->

## tenstorrent/vllm-tt-plugin

- repo: tenstorrent/vllm-tt-plugin
- url: https://github.com/tenstorrent/vllm-tt-plugin
- direction: LLM Serving / 异构加速器 / vLLM plugin
- first_seen: 2026-09-08
- last_review: 2026-11-19
- next_review: 2026-11-26
- status: active
- quality: B
- personal_value: high
- last_release: 未发现稳定 release
- last_commit_or_major_delta: 2026-10-18 greedy speculative decoding runner 契约已公开；暂无稳定 release 或已核验的新性能基准
- main_evidence:
  - 2026-10-18 复评：README 与代码已公开 greedy speculative decoding 的 ngram/custom_class runner 契约；仅支持 argmax_ids/host greedy acceptance，采样接受、lane-DP 等未实现，GitHub release 仍为空。
  - 以 out-of-tree plugin 接入 Tenstorrent，覆盖平台发现、模型注册、worker、scheduler 与执行桥。
  - 公开代码、文档、示例与测试，明确实现 phase-only scheduling、片上采样回退、异步 readback 和单进程 lane-DP。
- missing_evidence:
  - 官方文章未提供统一、可审计的端到端性能表，且硬件验证门槛较高。
  - greedy speculative decoding 已有 runner 契约，但 sampled acceptance、LoRA 与多机 serving 尚未实现；混合模型数据并行仍待硬件验证。
- known_assets:
  - core code
  - docs
  - examples
  - tests
- next_review_focus:
  - 首个稳定 release 与 vLLM 版本兼容性
  - 可复现吞吐、延迟和成本 benchmark
  - sampled speculative decoding、LoRA、多机与 hybrid DP 支持
- discovery_source: vLLM 官方博客 / GitHub
- last_review_result: 11-19增量复评：当前原README和release空列表可得，TT硬件、显式host seeded/greedy与auto原路径边界仍在；未核到可改变判断的独立多机/采样接受性能，不凭无release推无commit。

## AI-Hypercomputer/accelerator-agents

- repo: AI-Hypercomputer/accelerator-agents
- url: https://github.com/AI-Hypercomputer/accelerator-agents
- direction: AI 系统 / 编译器 / 自动 kernel 优化
- first_seen: 2026-09-08
- last_review: 2026-11-23
- next_review: 2026-11-30
- status: active
- quality: B
- personal_value: high
- last_release: 未发现稳定 release
- last_commit_or_major_delta: 2026-10-11 复评未发现稳定 release 或独立复现；保留 2026-09-24 的迭代记录
- main_evidence:
  - 2026-10-18 复评：仓库仍无 GitHub release；未见可核验的独立跨硬件复跑、成本与失败率新证据。
  - 仓库包含 MaxKernel、JAXBench、MaxCode、文档、CI 与测试，不是仅有论文说明；本次复评可见 311 次提交。
  - 将生成、编译、正确性测试、profiling 和迭代改写组成可测量的多 Agent 闭环。
- missing_evidence:
  - 缺少独立复现、稳定 release 与 TPU/Pallas 之外的可迁移性证据。
  - 作者结果尚未给出足以判断总搜索成本与失败率的完整外部验证。
- known_assets:
  - core code
  - benchmark
  - docs
  - tests
- next_review_focus:
  - 第三方复现与真实模型 workload 结果
  - 完整搜索轨迹、成本、失败恢复和可重复性
  - 对 CUDA/Triton 或其他 kernel DSL 的扩展
- discovery_source: Hugging Face Daily Papers / arXiv / GitHub
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-15增量复评：当前作者README与public releases可得，仍无正式release；MaxKernel v2此前基线修订已报。本轮未取得新的独立同预算TPU/搜索成本结果，原质量和成熟度保留。

## NVlabs/cuda-oxide

- repo: NVlabs/cuda-oxide
- url: https://github.com/NVIDIA/cuda-rust/tree/main/cuda-oxide
- direction: GPU 编译器 / Rust / CUDA SIMT kernel
- first_seen: 2026-09-09
- last_review: 2026-11-25
- next_review: 2026-12-02
- status: active
- quality: B
- personal_value: high
- last_release: cuda-oxide/v0.4.0（2026-11-11T07:59:14Z）
- last_commit_or_major_delta: 11-14轻检：0.4.0正式，tile_export静态/参数化provider及Tile13.5工具链；固定tagguide与ReLU示例核，guide写cutile-rs tofollow而示例已有unsafe声明，按具体支持路径核验，非无条件互操作保证。
- main_evidence:
  - 2026-10-18 复评：统一仓库最新 cuda-oxide 仍为 v0.2.1，未见新稳定版或跨 workload 独立性能证据。
  - 仓库包含 rustc codegen backend、host runtime、device intrinsics、文档、示例和测试。
  - 编译流水线可追到 Rust MIR → Pliron IR → LLVM IR → PTX，并提供类型化 launch 与内存安全约束。
- missing_evidence:
  - 仍属 alpha/experimental；设备编译固定 stable Rust 1.99.1 并依赖 rustc-dev，host/Tile另固定1.98.0；API兼容性、支持矩阵与硬件条件仍有限。
  - 缺少跨 workload、跨硬件的独立性能与稳定性验证。
- known_assets:
  - core code
  - runtime
  - book/docs
  - examples
  - tests
- next_review_focus:
  - 稳定 release、Rust 版本与 CUDA 兼容性
  - 编译质量和真实 kernel benchmark
  - 跨语言互操作与生产采用
- discovery_source: NVIDIA Developer Blog / GitHub
- last_review_result: 11-25增量复评：当前作者cuda-rust/cuda-oxide README可得；旧NVlabs入口与NVIDIA统一仓区分。0.4.0已报，未取得新完整编译/互操作独立验证，不重复精选。

## NVlabs/cutile-rs

- repo: NVlabs/cutile-rs
- url: https://github.com/NVIDIA/cuda-rust/tree/main/cutile-rs
- direction: GPU 编程 / Rust / tile-level DSL
- first_seen: 2026-09-09
- last_review: 2026-11-25
- next_review: 2026-12-02
- status: active
- quality: A
- personal_value: high
- last_release: cutile-rs/v0.5.0（2026-11-05T14:31:39+08:00）
- last_commit_or_major_delta: 正式0.5触发提前复评；foreign tilelib预览、unsafe comms、host runtime与ABI/lifetime契约，固定tag guide/compiler/parser/ordering tests/双GPU示例静态核。
- main_evidence:
  - 2026-10-18 复评：统一仓库最新 cuTile Rust 仍为 0.4.0，尚无新的独立端到端基准。
  - 仓库提供稳定 Rust 上的 tile DSL、CUDA Tile IR JIT、host-side ownership API、示例与文档。
  - NVIDIA 官方文章确认 Hugging Face Grout 与 mistral.rs 已采用。
  - v0.4.0 release 给出源码行映射、异步 UAF 修复、跨 stream 冲突检测、DGX Spark 测试及可复核的 API 变更。
- missing_evidence:
  - 仍处早期阶段，0.4.0 有破坏性 API 变化；基础功能需 CUDA 13.2+，PDL 需 13.4 与 sm90+。
  - 缺少独立的综合 benchmark 和生产稳定性证据。
- known_assets:
  - core code
  - crate
  - docs
  - examples
- next_review_focus:
  - API 稳定性与 CUDA 版本兼容性
  - 和 Triton/CUDA C++ 的可复现性能对照
  - 生态采用与跨语言互操作
- discovery_source: NVIDIA Developer Blog / GitHub
- last_review_result: 11-25增量复评：当前作者cutile-rs README确认CUDA13.5推荐，multicast另需TileIR13.5与sm100/103/107及NVLink SHARP。不把可读或接口支持当任意GPU兼容；未编译运行，保留B。

## radixark/miles

- repo: radixark/miles
- url: https://github.com/radixark/miles
- direction: LLM 后训练 / 分布式系统 / RL infrastructure
- first_seen: 2026-09-10
- last_review: 2026-11-23
- next_review: 2026-11-30
- status: active
- quality: A
- personal_value: high
- last_release: v0.2.0（2026-11-12T09:37:21Z）
- last_commit_or_major_delta: 11-17原release复核0.2已于11-14报道，不重复深评。
- main_evidence:
  - 2026-10-09 v0.1.2：torchtitan 与 FSDP 共享数据、损失、检查点及权重同步；实验性 Kubernetes 原生调度、热恢复测试、多策略作业和 score centering。多节点长期稳定性仍待独立复跑。
  - 包含训练入口、同步与异步执行、SGLang rollout、Megatron-LM/FSDP trainer、三种权重同步、文档和测试。
  - v0.1.1 对 Qwen3.8-Flash-Next 与 GLM-5.3-Flash 给出权重同步相等检查和短程 rollout/trainer 对数概率差；多 LoRA 槽的权重、FP32 master 和 Adam moments 恢复检查为零容差。
  - 作者展示 64 张 GB300 GPU（16 台四 GPU 节点） 上 GLM-5.2 744B-A40B 的全异步 terminal-coding RL 案例。
  - 本次复评可见 2,175 次提交，近期仍在补充低精度训练 kernel、真实沙箱 CI 和硬件测试矩阵。
  - 2026-10-06 复评：官方 Releases 最新仍为 v0.1.1；已有工程与短程一致性证据仍成立，但未见新的正式版本或第三方多节点复跑，暂不重复推荐。
- missing_evidence:
  - 超大规模性能、可靠性和资源效率仍主要来自作者自报。
  - 缺少第三方跨集群复现、稳定性报告及不同后端组合的系统对照。
- known_assets:
  - core code
  - training recipes
  - async runtime
  - docs
  - tests
- next_review_focus:
  - 小规模可复现 recipe 与多节点第三方结果
  - rollout staleness、容错和权重同步开销
  - SGLang、Megatron-LM 与 FSDP 版本兼容性
- discovery_source: Hugging Face Daily Papers / arXiv / GitHub
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：正式0.2.0及固定tag media重建/负例tests/schema/mask静态核：actor配置一致、展开token不重处理、Future失败传播、native adapters与TinkerSDK0.36迁移；Muse4层CI/旧镜像全模型、M3十步/M3.1四层分开，不把Trainium landingsoon当GA；A/M1保留，精选。

## openai/codex

- repo: openai/codex
- url: https://github.com/openai/codex
- direction: Coding Agent / Harness / Sandbox / Developer Infrastructure
- first_seen: 2026-09-11
- last_review: 2026-11-20
- next_review: 2026-11-27
- status: active
- quality: A
- personal_value: high
- last_release: rust-v0.170.0（2026-11-18T03:40:48Z）
- last_commit_or_major_delta: 11-20轻检0.172alpha2非稳定；MCP连接共享等main变化只初筛，未改本聊天手选模型或设置。
- main_evidence:
  - 成熟 Rust 主体仓库，包含 codex-rs、CLI、SDK、文档、工具、测试与长期提交历史。
  - 官方将其定位为 Agents API 的开源 harness 基础，可对照托管服务理解模型、工具、上下文和 sandbox 的边界。
  - 0.161.0 稳定版 release 对权限与恢复链路列出具体修正；当前聊天使用模型不随 release 自动改变。
  - 2026-10-15 复核稳定版 0.162.1 的两项具体 bug fix；不足以构成新的重大技术推荐。
- missing_evidence:
  - 托管 API 与公开仓库不完全等价，服务端调度、隔离和运维实现并未全部开源。
  - 仍需核对具体 Agents API harness 版本与仓库 revision 的对应关系。
  - 2026-09-16 可见高频 alpha 构建，但 release 页面没有提供足以验证上述映射的稳定说明。
  - 2026-09-30 检查 0.159.2 release 后，仍未见公开的 Agents API 托管 harness 与仓库 revision 对应表。
- known_assets:
  - core code
  - CLI
  - SDK
  - docs
  - tests
- next_review_focus:
  - Agents API 与开源 harness 的版本映射
  - session、compaction、tool search 与 sandbox 行为差异
  - 托管和自建路径的可靠性、成本及可观测性
- discovery_source: OpenAI Agents API 官方发布 / GitHub
- last_review_result: 11-20新sandbox设计触发静态core复评；固定ac784eb的bwrap/seccomp/proxy_routing/seatbelt及测试路径核，非完整安全审计或本机复跑。项目原A，本期架构学习A/中/极高价值；不把main与实际桌面/托管revision等价。

## JustVugg/colibri

- repo: JustVugg/colibri
- url: https://github.com/JustVugg/colibri
- direction: LLM Inference / MoE / Memory Hierarchy / Storage Streaming
- first_seen: 2026-09-15
- last_review: 2026-11-25
- next_review: 2026-12-02
- last_review_result: 11-25增量复评：当前repo可读，2.2正式已23日处置；本轮未核新增后端完整正确性/性能独立证据，不因README可读重荐。
- status: active
- quality: B
- personal_value: high
- last_release: v2.2.0（2026-11-22T17:02:05Z）
- last_commit_or_major_delta: 2.1新增原生GGUF、CUDA链/专家tier、模型路径及短请求会话暂存；默认FP16 KV有后端条件。DSpark对指定1bit目标会降速，未独立复跑。
- main_evidence:
  - v1.12.1 官方发布说明给出 Qwen 757/2803→2803/2803、OLMoE 1560/1708→1708/1708 的 tokenizer 对齐结果；Tesla M10 放置回退和特定 Qwen3.8 解码测试仍属作者自测。
  - 纯 C 推理引擎把 VRAM、RAM 和 NVMe 作为统一层级，按 MoE 路由结果调度专家权重，并覆盖九类模型架构。
  - Apache-2.0，约 31.4k stars；公开 benchmark protocol、质量检查、端到端数据和负面结果记录要求。
- missing_evidence:
  - v1.12.1 的速度、RSS 与质量数据尚缺独立同硬件复跑，需验证 perplexity 变化。
  - 多数性能数据来自项目方与社区提交，缺少统一第三方硬件矩阵复现。
  - 超大模型仍需数百 GB 至 TB 级存储，低内存可运行不等于达到实用交互速度。
- known_assets:
  - core C engines
  - CLI and API gateway
  - CUDA / Metal / Vulkan backends
  - benchmark protocol and logs
  - model conversion tools
- next_review_focus:
  - 独立硬件复现与端到端质量对照
  - 路由热点缓存、预取和双 SSD 的受控 A/B
  - release 稳定性、issue 关闭质量和多模型语义一致性
- discovery_source: GitHub Explore / GitHub repository

## NVIDIA/TileGym

- repo: NVIDIA/TileGym
- url: https://github.com/NVIDIA/TileGym
- direction: GPU kernel / CUDA Tile IR / Agent 编译器工作流
- first_seen: 2026-09-17
- last_review: 2026-11-19
- next_review: 2026-11-26
- status: active
- quality: B
- personal_value: high
- last_release: v1.7.0（2026-11-18T15:03:32Z）
- last_commit_or_major_delta: 11-19到期复评原正式release，RMSNorm backward与cache键/首次compile建目录、wheel范围，未独立性能复跑。
- main_evidence:
  - 2026-10-18 复评：最新 GitHub release 仍为 v1.5.1；未见第三方端到端复现。
  - 官方仓库提供转换 Skill、阶段校验器、CUDA Tile IR 对比、算子源码、测试与性能协议。
  - NVIDIA 自测在 B200 的 347 组配对配置上取得 0.995 的设备时间几何平均性能比，所有 24 个算子均超过 0.95 门槛。
- missing_evidence:
  - 暂无独立重复运行结果；Rust 路径依赖 CUDA 13.1+、Rust 1.89+、tileiras 和性能测试用 Blackwell。
  - CUPTI 设备时间不等于真实端到端延迟，部分算子仍使用不安全 API。
- known_assets:
  - core code
  - agent skill and validators
  - 24 converted operators
  - tests and benchmarks
- next_review_focus:
  - 第三方复现和实际应用中的端到端收益
  - Rust 安全 API 覆盖率与非 Blackwell 平台兼容性
  - 自动转换失败案例与审计成本
- discovery_source: NVIDIA Developer Blog / 官方 GitHub
- last_review_result: 11-19增量复评：正式已到1.7.0（11-18T15:03:32Z），修正旧last_review_result仍1.5.1的过时记录；新增RMSNorm backward、cubin cache按nvcc键与首次编译建目录、Python3.11–3.15 wheel。原版本与README核，未做新kernel独立复跑，不据单算子声明全面提级。

## alibaba/open-code-review

- repo: alibaba/open-code-review
- url: https://github.com/alibaba/open-code-review
- direction: Coding Agent / Code Review / CI / Deterministic Harness
- first_seen: 2026-09-15
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：正式已v1.13.13（UTC19T03:04:50），非旧result1.13.8；compression context完整预算、OAuth callback drain，main另有failed review不再LGTM/SQLrules，属维护和评审行为变化。无新独立缺陷准确率，不据leaderboard链接升级。
- status: active
- quality: B
- personal_value: high
- last_release: v1.14.3（2026-11-24T08:25:00Z）
- last_commit_or_major_delta: 11-25轻检正式1.14.3：非法code_search regex返回模型可读错误，OpenTelemetry1.47、pull_request_target及include覆盖扩展allowlist文档；未核新独立评审质量，不凭版本精选。
- main_evidence:
  - 将文件覆盖、分组、规则匹配、评论定位和反思校验放入确定性流水线，Agent 负责跨文件语义判断。
  - Apache-2.0，约 24.5k stars；提供 CLI、全文件扫描、主流 CI 集成与 200 个真实 PR 的 AACR-Bench。
- missing_evidence:
  - 约九分之一 token 和更高 Precision/F1 等结果主要来自项目方，缺少独立 benchmark 复跑。
  - 官方明确以 Recall 换 Precision，真实团队能否接受漏报率需要按代码域验证。
- known_assets:
  - Go CLI
  - review rules
  - CI integrations
  - AACR-Bench dataset
  - docs and security policy
- next_review_focus:
  - AACR-Bench 的独立复现、污染与标注一致性
  - 定位和反思模块的消融效果
  - 私有仓库权限、遥测、模型端点数据边界与生产漏报率
- discovery_source: GitHub Explore / GitHub repository

## facebookresearch/ads_model_kernel_library

- repo: facebookresearch/ads_model_kernel_library
- url: https://github.com/facebookresearch/ads_model_kernel_library
- direction: GPU Kernel / Blackwell / MXFP8 FlashAttention / 训练系统
- first_seen: 2026-09-18
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：官方release列表空不等无commit；本轮增量入口可得，原六类kernel和独立跨架构/端到端性能缺口保持。
- status: active
- quality: A
- personal_value: high
- last_release: lp_fa4 标为 release candidate，未确认稳定版本
- last_commit_or_major_delta: 10-24核实根目录六组项目；旧block_attention/gdpa_megakernel技术说明分别为05月/07月，不伪造新增提交时间
- main_evidence:
  - PyTorch 官方技术文章给出 TMEM scale 布局、反向量化与训练模块集成细节。
  - 作者提供核心代码、smoke tests 和 benchmark；16K KV tokens 模块报告约 1.30 倍收益。
  - 仓库已扩展为四组面向 Hopper/Blackwell 的广告与推荐训练 kernel，并给出各项目依赖和入口。
  - 新增 JFA 公开实现解释变长 tile 分配、dQ 双缓冲归约、TMEM 提前释放和寄存器 spill 等瓶颈，提供 jagged 与 dense 两类算子对照。
- missing_evidence:
  - 缺少独立复跑、跨硬件结果和端到端训练收益；密集前向只达到 FA4 约 87% 的速度。
  - 复现依赖 Blackwell、CUDA 13、PyTorch 2.13 等特定栈。
- known_assets:
  - core code
  - smoke tests
  - benchmark
  - 技术文章
- next_review_focus:
  - 稳定 release 与依赖兼容性
  - 独立精度和性能复现
  - 训练任务中端到端收益及质量影响
- discovery_source: PyTorch 官方博客 / Meta 作者仓库

## NVIDIA/TensorRT-Edge-LLM

- repo: NVIDIA/TensorRT-Edge-LLM
- url: https://github.com/NVIDIA/TensorRT-Edge-LLM
- direction: Edge LLM Serving / Jetson / Agentic Benchmark
- first_seen: 2026-09-18
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-15重大release触发：固定tag README/IFB/support/install核。默认逐请求、auto按层/SM选择，显式mixed条件不足失败，guided隔离；compact非bitidentical可用singleCohort，OrinFP8KV非FP8算。QNX初始兼容不当功能安全认证；项目原B/M1维持，中等深度精选，未独立设备复跑。
- status: active
- quality: B
- personal_value: high
- last_release: v0.12.0（2026-11-13T23:42:07Z，北京时间11-14T07:42:07）
- last_commit_or_major_delta: opt-in单设备IFB compact/mixed、初始InternVL3 QNX Standard Safety Runtime、FP8KV与context reuse扩展；ABI3/extras/旧systempromptcache删除需迁移。
- main_evidence:
  - v0.11.0 发布了 wheel、C++ Jinja 渲染、XGrammar guided decoding 与实验性单 rank in-flight batching，修复 KV cache 和特殊 token 等正确性问题。
  - 官方 C++ 推理代码、配置、测试、量化 checkpoint 和 MLCommons harness 可供审计。
  - 20 段对话 1007 轮性能负载在单台 Thor 用时 24 分 36 秒；文章细分 KV/循环状态缓存和树形 MTP 收益。
  - v0.10.1 官方说明称实验服务器磁盘占用下降 60%～99%、冷启动时间下降 50%，并新增双 DGX Spark TP=2 与多种推测解码路径。
- missing_evidence:
  - v0.11.0 的 batching 缺少独立并发延迟/吞吐数据，且当前明确限于实验性单 rank 服务。
  - 6.4 倍对比是量化格式与 runtime 不同的完整系统提交，不能归因于单个优化。
  - 硬件与模型复现门槛较高，暂缺独立复跑。
- known_assets:
  - core C++ runtime
  - reproducibility branch
  - calibrated checkpoint
  - benchmark harness
  - tests and docs
- next_review_focus:
  - 第三方复跑与公平分项消融
  - 其他 Jetson / 模型的延迟吞吐质量权衡
  - 长轨迹中的缓存失效和内存压力
- discovery_source: NVIDIA Developer Blog / 官方 GitHub / MLCommons

## modular/modular

- repo: modular/modular
- url: https://github.com/modular/modular
- direction: Mojo 编译器 / MLIR / MAX Serving / GPU Kernel
- first_seen: 2026-09-19
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：正式仍26.7.0；公开主树入口可得，完整build/许可证/独立性能全审计未新增，原评级保留。
- status: active
- quality: A
- personal_value: high
- last_release: MAX26.7/Mojo1.2.0（tag max/v26.7.0，UTC10-22 18:21，北京时间10-23 02:21）
- last_commit_or_major_delta: MAX graph compiler/runtime/backends源码公开；内部组件MAX License，既有Apache组件保留；custom op eager/compiled共路径，Jenga KV等
- main_evidence:
  - 仓库包含 Mojo 编译器、标准库、MAX kernels、serving、模型管线和示例。
  - 官方 26.6 公告提供贡献开放与新增功能；部分 B200/MI355 kernel 相对前版有作者测量。
- missing_evidence:
  - 仓库首页贡献范围描述可能滞后，实际可提交路径需以新指南与 PR 验证。
  - 算子倍数不能外推为端到端吞吐，MAX 使用许可与开源代码许可不同。
- known_assets:
  - core compiler code
  - standard library
  - serving and model pipelines
  - kernels and examples
  - contribution guide
- next_review_focus:
  - 首批外部 compiler PR 的审查与合并质量
  - MAX 新模型、推测解码的可复现端到端效果
  - 开源与发行许可边界
- discovery_source: Modular 官方博客 / 官方 GitHub

## NVlabs/SoL-Pi

- repo: NVlabs/SoL-Pi
- url: https://github.com/NVlabs/SoL-Pi
- direction: Coding Agent / Harness / Token Efficiency
- first_seen: 2026-09-19
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：作者当前README全读明确独立Pi extension，10-14skill/10-13visual示例；没有新可核独立任务质量/成本。release空不能当无提交；未执行外部skill。
- status: active
- quality: B
- personal_value: high
- last_release: 未确认稳定 release
- last_commit_or_major_delta: 2026-09-23 增补 Pi 0.85.1/0.84.2 兼容文档，19 个测试文件共 140 项测试
- main_evidence:
  - 有 TypeScript 核心实现、安装说明、配置和测试，不需 patch Pi 主体。
  - 四种机制处理 action fusion、观察存档、保留证据的诊断压缩及在线上下文压缩，默认关闭。
  - 兼容性文档明确 Pi 版本、公有 API、失败回退与敏感日志边界。
- missing_evidence:
  - 成本与完成度证据来自作者评测，缺少独立复跑。
  - 摘要错误、任务类型差异和长周期稳健性待核验。
  - 当前兼容性和测试证据仍由作者维护，尚缺独立长周期验证。
- known_assets:
  - core extension
  - install docs
  - config
  - tests
- next_review_focus:
  - 第三方逐项 ablation 与成本复跑
  - 原文观察可恢复性和压缩回退
  - 非 Pi harness 的机制迁移性
- discovery_source: Hugging Face Daily Papers / arXiv / NVIDIA 官方 GitHub

## ai-dynamo/aiperf

- repo: ai-dynamo/aiperf
- url: https://github.com/ai-dynamo/aiperf
- direction: LLM Serving / Performance Benchmark / Production Trace Replay
- first_seen: 2026-09-20
- last_review: 2026-11-19
- next_review: 2026-11-26
- status: active
- quality: A
- personal_value: high
- last_release: v0.13.0（2026-09-24T01:30:21Z；11-03官方API复核）
- last_commit_or_major_delta: 2026-09-24 v0.13.0：Kubernetes beta、推测解码接受率、首 chunk usage 修正、cache-bust 与服务端控制钩子
- main_evidence:
  - 2026-10-13 复评：官方 Releases 最新仍为 9 月 24 日 v0.13.0；尚未看到独立跨负载器对照，维持观察。
  - 多进程负载 worker、独立结果处理服务与 ZMQ 协调，直接处理高并发时客户端先成为瓶颈的问题。
  - 提供核心实现、测试、插件系统、Kubernetes operator、生产 trace 回放、SLA/goodput、服务端遥测与多次运行置信区间。
  - 0.13.0 版本说明对应具体 PR；按 chunk 统计 usage 修正首流式 chunk 合并导致的 TPS/user 偏高，并加入每请求推测解码接受率。
  - 支持 vLLM、SGLang、TensorRT-LLM 等服务端路径和多种生成式 AI 端点，采用 Apache-2.0 许可。
  - 2026-10-06 复评：官方 Releases 最新仍为 v0.13.0；未确认新的正式版本或跨负载器独立对照，暂不重复推荐。
- missing_evidence:
  - 缺少跨厂商独立验证及其自身 CPU、网络和协调开销的公开上界。
  - 真实结果仍高度依赖 tokenizer、输出长度、warm-up、连接限制和版本固定方式。
- known_assets:
  - core code
  - tests
  - plugin system
  - Kubernetes operator
  - docs and tutorials
- next_review_focus:
  - 与 GenAI-Perf、vLLM benchmark_serving 和其他负载器的独立对照
  - 高并发客户端资源占用与可饱和服务端规模
  - 跨引擎 trace replay、SLA/goodput 的可重复性
- discovery_source: NVIDIA Technical Blog / 官方 GitHub / 官方文档

---
- last_review_result: 11-19增量复评：原README与release仍0.13.0，trace/goodput/服务端hooks可读；负载器自身开销/独立跨引擎公平对照未新核，A原判断保留，不重复介绍。

## huggingface/tokbench

- repo: huggingface/tokbench
- url: https://github.com/huggingface/tokbench
- direction: LLM Systems / Tokenization / Benchmark
- first_seen: 2026-09-22
- last_review: 2026-11-19
- next_review: 2026-11-26
- last_review_result: 11-19增量复评：原README和空release列表可得；ID/hash正确性gate、单线程与不支持decode排除仍需统一比较，未新核跨语种/长度独立矩阵，不把agent写的基准当中立真值。
- status: active
- quality: B
- personal_value: high
- last_release: 未见正式 release
- last_commit_or_major_delta: 2026-09-21 随 Tokenizers v1 候选版技术说明公开测量与复跑路径
- main_evidence:
  - Rust `core/`、`driver/`、多引擎适配、`hf-jobs/` 和仪表板形成可运行测量实体。
  - 统一 encode/decode 计时、输出 ID 哈希校验、加载时间分离，并针对语料重复率做控制。
- missing_evidence:
  - 官方实现者自测，缺跨硬件、Python API 与第三方复跑。
  - 新仓库维护和不同 tokenizer 支持覆盖需继续观察。
- known_assets:
  - core code
  - adapters
  - benchmark driver
  - cloud run recipes
- next_review_focus:
  - 独立测量、语料与版本可重复性
  - v1 正式版与 Python 调用路径结果
- discovery_source: Hugging Face 官方 Blog / 官方 GitHub

## NVIDIA/SWE-Serve

- repo: NVIDIA/SWE-Serve
- url: https://github.com/NVIDIA/SWE-Serve
- direction: Coding Agent / LLM Serving / Systems Benchmark / SGLang
- first_seen: 2026-09-24
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：原README53任务（41H100/12CPU）及run_task入口可查；服务工程正确性、性能计时与oracle冻结仍待完整独立核，不凭示例或release空精选。
- status: active
- quality: B
- personal_value: high
- last_release: 未发现稳定 release；仓库当前仅 1 次初始提交
- last_commit_or_major_delta: 2026-09-23 NVIDIA 公开 53 项生产推理工程任务、live-server verifier、closed-book runner 与榜单配置
- main_evidence:
  - 53 项任务来自 83 个已合并 SGLang PR，覆盖 12 个 CPU 与 41 个单 H100 任务，并包含持久状态、并发请求和端到端服务检查。
  - 官方仓库提供 Harbor 格式任务、隐藏 verifier、参考解、oracle/nop 校验、网络隔离审计和三次运行配置。
- missing_evidence:
  - 仓库刚公开、提交历史很短，尚缺独立复跑和 verifier 缺陷审计。
  - 完整复跑需要 H100、至少 128 GiB 主存及约 700 GB 磁盘，且任务仅来自 SGLang。
- known_assets:
  - benchmark tasks
  - verifiers and reference solutions
  - Harbor runner
  - closed-book proxy and audit logs
  - leaderboard configs
- next_review_focus:
  - 独立榜单复跑、issue 和任务修订
  - 扩展到其他推理 runtime
  - live-server verifier 的稳定性与资源隔离
- discovery_source: NVIDIA Technical Blog / arXiv / NVIDIA 官方 GitHub

---

## NVIDIA/OpenShell

- repo: NVIDIA/OpenShell
- url: https://github.com/NVIDIA/OpenShell
- direction: Agent Runtime / Sandbox / Security / Policy Verification
- first_seen: 2026-09-29
- last_review: 2026-11-25
- next_review: 2026-11-28
- status: active
- quality: B
- personal_value: high
- last_release: v0.1.10（2026-11-24T15:12:52Z）
- last_commit_or_major_delta: 正式0.1.10迁移ai-openshell/Quay与Helm名称、K8s路由默认及独立application origin；GitHub安装token轮换、SPIFFE broker与workspace secrets各自有启用条件。
- main_evidence:
  - 2026-10-18 复评：最新稳定 GitHub release 已到 v0.1.4（2026-10-14 北京时间），增加凭据检索与运行时修复；尚缺独立安全审计。
  - 官方仓库包含 Rust crates、Python/多语言 SDK、deploy、e2e、examples 与架构文档，不是 README 占位。
  - 官方可运行示例验证无网络、GitHub 只读和拒绝 POST；v0.1.3 的合并 PR 给出 MCP 版本选择、批量成员检查、转发前再次验证及测试边界。
- missing_evidence:
  - 缺独立安全审计与多协议覆盖矩阵；跨 Agent 组合权限分析仍在开发。
  - BlueField-4/Sentry 属额外参考架构，不应计入纯软件部署的已验证能力。
- known_assets:
  - core code
  - CLI and SDK
  - examples
  - e2e tests
  - docs
- next_review_focus:
  - 第三方对抗测试、协议覆盖与容器网络前提
  - policy prover 实际支持的安全性质和跨 Agent 组合权限
  - 0.1.x 版本稳定性与升级路径
- discovery_source: NVIDIA 官方技术博客 / 官方 GitHub
- last_review_result: 11-25重大正式版触发增量复评：官方release升级条款/网络/凭据/实验Cedar说明核，K8s1.33为最低测试非所有低版本必失败；experimental Cedar未进稳定构建。未核所有PR核心及独立对抗/迁移回归，保留B不把发行说明当安全验证，28日集中权限与路由diff。

## NVIDIA/NeMo-Relay

- repo: NVIDIA/NeMo-Relay
- url: https://github.com/NVIDIA/NeMo-Relay
- direction: Agent / 执行运行时 / 可观测性 / 策略中间件
- first_seen: 2026-10-01
- last_review: 2026-11-20
- next_review: 2026-11-27
- last_review_result: 11-20增量复评：正式仍0.11.1；当前main有Gemini thinking tokens计入OTel output usage的修复，不等全部跨harness语义已一致；保留redaction/StopFailure原边界，无独立完整率/开销。
- status: active
- quality: A
- personal_value: high
- last_release: 0.11.1（2026-11-09T19:07:22Z）
- last_commit_or_major_delta: 11-12轻检：0.11.1正式已发布，StopFailure记失败turn、redaction保持tool correlation与流清理；beta旧项不再作latest stable。
- main_evidence:
  - 共用 run/turn/tool/LLM/subagent scope、middleware 与事件流，导出 ATOF、ATIF、OpenTelemetry。
  - README 给出 Codex/Claude Code 包装、真实产物验证与缺失 LLM span/ATIF 的诊断条件。
  - v0.10.0-beta.1 release 与源码/文档提供可复查的实现实体。
- missing_evidence:
  - 跨 harness 事件语义一致性、采集完整率、额外时延和策略绕过率缺少独立评测。
  - Codex Desktop 生命周期限制、Go/C FFI 实验状态及宿主依赖需进一步验证；0.10.0 仍为 beta，需验证 trace 兼容迁移。
- known_assets:
  - core code
  - CLI
  - docs
  - examples
  - tests
- next_review_focus:
  - 独立场景对 ATOF/ATIF/OTel 的字段和缺失行为对照
  - Codex Desktop 与 CLI hook 的生命周期完整性
  - middleware 失败关闭行为及性能成本
- discovery_source: NVIDIA Technical Blog / 官方 GitHub

## allenai/Olmo-core

- repo: allenai/Olmo-core
- url: https://github.com/allenai/Olmo-core
- direction: MoE 训练 / 分布式系统 / GPU 并行
- first_seen: 2026-10-02
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：正式仍3.0.0；官方发行与入口核验，训练恢复/弹性与完整独立收敛缺口保持。
- status: active
- quality: A
- personal_value: high
- last_release: v3.0.0（2026-10-01），GitHub 官方 release tag 已核验
- last_commit_or_major_delta: v3.0.0 含元数据文档边界路径，修复部分 SFT 缓存中上游截断丢 EOS 导致的训练 token 漏计；另有专家反向融合与 HF 导出校验
- main_evidence:
  - Ai2 原始技术文章给出旧 FSDP 到 DDP 专家常驻的执行链、8 B300 47B MoE 的 19.4k→52k tokens/s/GPU 同口径吞吐以及 MXFP8/BF16 对照。
  - 官方仓库公开 src、测试、文档及训练入口；文章还公开路由指标失真、学习率调整和通信计算重叠失败的负面结果。
  - v3.0.0 release 记录 SFT 文档边界选项；作者一份缓存测得旧路径 97.98%、新路径 100% 的 token 进入训练实例。
- missing_evidence:
  - 512 B300 的 1.2T 与 2.38T 数据为系统基准或短容量测试，不代表收敛训练；缺独立集群复跑与模型质量结果。
- known_assets:
  - core training code
  - tests and docs
  - technical article
  - training entry points
- next_review_focus:
  - 对应代码版本、正式 release 与可复现 benchmark recipe
  - 较小 GPU 规模复跑和端到端 loss/稳定性
  - 真实负载下路由平衡、通信与显存开销
  - 文档边界元数据与 EOS 的一致性、旧 API 移除后的升级兼容
- discovery_source: Ai2 官方技术文章 / 官方 GitHub

## ggml-org/llama.cpp

- repo: ggml-org/llama.cpp
- url: https://github.com/ggml-org/llama.cpp
- direction: 推理运行时 / 决策模型 / Agent 路由
- first_seen: 2026-10-03
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：v1.0.0正式UTC11-13T10:20（tag2d8a325），团队文章与固定header核；API/ABI major边界、deprecated35函数/NextN迁移；新FP8KV/MoEcache不当统一性能突破，版本契约B高简评，项目原A保持。
- status: active
- quality: B
- personal_value: high
- last_release: v1.0.0（2026-11-13T10:20:19Z）
- last_commit_or_major_delta: 11-18轻检b12477等滚动pre-release含K/V读顺序与模型scale/内存维护，缺新公平性能结论；正式1.0与昨日CI复盘保持去重。
- main_evidence:
  - 合并 PR 含五种决策模型的转换、决策头、GGUF 元数据、服务端上下文及测试。
  - 作者给出概率与参考实现对照，最差差异可到 2.2e-2；单 RTX PRO 6000 示例单问题中位延迟 3～43 毫秒。
- missing_evidence:
  - 缺真实路由或审核任务的质量、校准、高并发吞吐与跨硬件复跑。
  - 各决策模型输出概率不能不经校准直接共用阈值。
- known_assets:
  - merged code
  - tests
  - model conversion
  - server API
- next_review_focus:
  - 稳定 release 与模型兼容矩阵
  - 概率校准、任务准确率与并发延迟
  - 多模型服务的内存、冷启动与隔离成本
- discovery_source: ggml-org 官方博客 / GitHub 合并 PR

# Long-term Watchlist

> 上限：20。  
> 保存长期值得观察，但当前不需要频繁复评的项目、论文或方向。

<!--

## item-id

- type: paper | github | project | ecosystem
- title:
- url:
- direction:
- last_review:
- next_review:
- watch_reason:
- trigger_events:
  - major release
  - code release
  - benchmark
  - third-party reproduction
-->

## gemini-4-argon-model-card

- type: project
- title: Gemini 4 Argon model card and safety case
- url: https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Argon-Model-Card.pdf
- direction: 前沿模型 / 多模态 MoE / Agent 安全评估
- first_seen: 2026-10-15
- last_review: 2026-11-19
- next_review: 2026-11-26
- status: watchlist
- quality: A
- maturity: M1
- personal_value: high
- watch_reason: 官方模型卡已能核验架构、局限、内部安全比较及前沿风险阈值措辞；更细训练规模、外部任务复跑和部署安全验证仍缺。
- trigger_events:
  - 独立长任务与代码修复评测
  - 模型卡或安全报告实质更新
  - 成本、延迟和工具行为的真实工作负载复跑
- last_review_result: 11-19增量复评：当前官方Argon卡PDF与昨日同资产逐字节相同（444990bytes）；仅增量复评，未新增外部全任务验证，不把相同文件当完整重评或新发布。

## dsx-ai-factory/run-ai

- type: github
- title: NVIDIA Run:ai open-source GPU orchestration platform
- url: https://github.com/dsx-ai-factory/run-ai
- direction: Kubernetes GPU 调度 / 多租户资源治理 / 工作负载抽象
- first_seen: 2026-10-14
- last_review: 2026-11-19
- next_review: 2026-11-26
- status: watchlist
- quality: A
- maturity: M1
- personal_value: medium-high
- watch_reason: NVIDIA 于 2026-10-13 开放 Apache-2.0 单仓源码，含控制面、集群组件、安装器、本地 Kind 路径及规模测试；尚缺可复现的相对现有调度器的真实集群收益。
- trigger_events:
  - 第三方部署或性能复现
  - 正式 release 与安装兼容矩阵
  - Workload Map / GPU Fractioning 的生产反馈
- last_review_result: 11-19增量复评：原README/正式API仍3.0.26（UTC16T11:24）；修正旧复评3.0.22的过时版本句，配置/依赖/SAML dryrun与实际集群收益分开。未新增独立生产调度测量。
- last_release: 3.0.26（2026-11-16T11:24:26Z）
- last_commit_or_major_delta: 11-19原release与README复评，配置/依赖维护不当独立集群性能。

## vLLM bidirectional KV transfer

- type: project
- title: Bi-Directional KV Transfer for Multi-Turn Agentic Workloads
- url: https://vllm.ai/blog/2026-10-12-bidirectional-kvxfer-multiturn-agentic-workload
- direction: 多轮 Agent serving / KV 缓存 / prefill-decode 分离
- first_seen: 2026-10-14
- last_review: 2026-11-19
- next_review: 2026-11-26
- status: watchlist
- quality: A
- maturity: M1
- personal_value: high
- watch_reason: vLLM v0.21.0 实现与可复现实验显示长多轮提示 TTFT 改善，作者评测关闭 prefill 前缀缓存；仍须验证真实缓存命中、KV 保留显存与多节点失效。
- trigger_events:
  - 独立多会话复现
  - 路由器与 KV TTL 生产改进
  - 与高命中前缀缓存的对照
- last_review_result: 11-19增量复评：原双向KV文章可得，仍需将关闭prefill prefix caching的特定PD实验与高命中前缀缓存真实部署分开；无新独立对照，不重复精选。

## 2610.13778 / ReplaySSM

- type: paper / github
- title: ReplaySSM: Cache SSM Inputs, Not State
- url: https://arxiv.org/abs/2610.13778
- direction: 混合模型推理 / SSM 状态 / 推测解码 / 低精度
- first_seen: 2026-10-13
- last_review: 2026-11-25
- next_review: 2026-12-02
- status: watchlist
- quality: A
- maturity: M1
- personal_value: high
- watch_reason: 作者论文、vLLM 研究 fork、benchmark 脚本和框架集成 PR 支持核心机制；batch 256 的 1.20～1.47 倍 decode step 加速来自作者指定的四模型单卡配置，batch 1 无增益。
- trigger_events:
  - 上游框架正式 release
  - 独立跨硬件复跑
  - 长生成低精度质量验证
- last_review_result: 11-25增量复评：作者abs仍10-09v1；checkpoint+inputbuffer分离输出与状态更新的旧结论保留。本轮未做新核心/跨模型独立吞吐和质量验证，维持观察。

## google/embeddinggemma-2

- type: project
- title: EmbeddingGemma 2
- url: https://huggingface.co/google/embeddinggemma-2
- direction: 多模态嵌入 / 代码检索 / 端侧 RAG
- first_seen: 2026-10-12
- last_review: 2026-11-19
- next_review: 2026-11-26
- status: watchlist
- quality: A
- maturity: M2（有限外部文本检索；公开复现目录已恢复，未本机复跑，不代表原多模态/代码主张M3）
- personal_value: high
- watch_reason: 官方权重与模型卡可读；新增外部文本检索对照提醒原文本检索不可直接迁移。仍需完整公开资产与长上下文/多模态、低维及跨设备独立验证。
- trigger_events:
  - independent retrieval benchmark
  - device-level latency and memory reproduction
  - framework integration or checkpoint revision
- last_review_result: 11-19增量复评：原HF官方卡入口和模型资产可得；M2此前局部文本检索反馈不升级为独立完整多模态复现，实际索引预算/跨模态可靠性仍待。

## openai/math

- type: github
- title: OpenAI mathematics manuscripts and proof artifacts
- url: https://github.com/openai/math
- direction: AI for science / 数学 / Lean 形式化验证
- last_review: 2026-11-19
- next_review: 2026-11-26
- watch_reason: 2026-10-06 首次公开 722 份手稿、372 个家族和部分 Lean 形式化；公开产物可核验，但未形式化结果可能有错，独立数学审查与命题语义核对仍待积累。
- trigger_events:
  - independent mathematical review
  - Lean formalization expansion
  - material corrections or retractions
  - independent build and proof audit
- last_review_result: 11-19增量复评：原README仍区分模型研究手稿与部分Lean资产；模型6.2发布不直接证明既有命题语义/形式化完整性，独立审查与构建仍待，不凭无release推无commit。

## torch-spyre/torch-spyre

- type: github
- title: PyTorch backend for IBM Spyre AIU
- url: https://github.com/torch-spyre/torch-spyre
- direction: 异构加速器 / PyTorch PrivateUse1 / Inductor / 推理运行时
- last_review: 2026-11-19
- next_review: 2026-11-26
- watch_reason: 2026-10-08 PyTorch 技术文章给出从二次建图到原生设备、驻留张量及有序队列的完整重构和 Granite 3.3 8B 对照；仓库有核心代码、文档与测试，但外部构建需 IBM 软件栈开发版本，缺独立复跑。
- trigger_events:
  - reproducible public build
  - independent performance reproduction
  - operator or model coverage expansion
  - upstream integration or release
- last_review_result: 11-19增量复评：原README明确构建依赖IBM Spyre开发栈及内部说明；开源PyTorch层与完整可外部构建硬件栈区别保留，profiler入口不等独立性能证据。

## Muse Spark Open

- type: model
- title: Meta Muse Spark Open 816B-A42B
- url: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- direction: 多模态开放权重 / MoE / Agent Serving
- first_seen: 2026-10-17
- last_review: 2026-11-23
- next_review: 2026-11-30
- status: watchlist
- quality: A
- personal_value: high
- main_evidence: 官方 BF16/NVFP4 权重、模型卡、评测方法及 HF 部署说明；816B/42B，文本/图像/音频/视频输入。
- missing_evidence: 独立同条件代码 Agent 评测、长上下文成本/准确率、完整安全报告、真实多租户吞吐。
- next_review_focus: 模型卡/许可更新、vLLM/SGLang 性能、第三方同口径复跑。
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：官方模型卡仍可得；既有有限M2不扩展为完整多模态服务独立复现，Miles本版主镜像textonly局部CI不能补成该模型全链验证。
- maturity: M2（有限外部使用/游戏程序评测；不代表原始能力主张被独立复现）

## Beam 501B-A23B

- type: model
- title: Reflection Beam 501B-A23B
- url: https://reflection.ai/beam-model-card
- direction: 开放权重 / 文本 Agent / MoE / 后训练
- first_seen: 2026-10-17
- last_review: 2026-11-23
- next_review: 2026-11-30
- status: watchlist
- quality: A
- personal_value: high
- main_evidence: 2026-10-16 权重正式发布；BF16/FP8/NVFP4、Apache 2.0、模型卡、部署和 TRL/Miles 配方。
- missing_evidence: 独立同 harness 的代码任务/推理 token 成本对照、长上下文生产表现；自蒸馏配方尚待发布。
- next_review_focus: 第三方复跑、自蒸馏配方实际交付、量化与 serving 成本。
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：官方模型卡可得，1M/量化格式与既有评测声明保留，当前没有补齐自蒸馏recipe或独立同harness成本。

## Zephon

- type: paper
- title: Elastic Determinism for Online, Stateful Foundation Model Data Loading Pipelines
- url: https://arxiv.org/abs/2610.03087
- direction: 分布式训练 / 数据加载 / 弹性确定性
- first_seen: 2026-10-17
- last_review: 2026-11-23
- next_review: 2026-11-30
- status: watchlist
- quality: A
- personal_value: high
- main_evidence: 论文与 PyTorch 技术文章、TorchTitan 集成代码；16→8/32/64 GPU 恢复时全局 batch hash 一致，DCLM/FineWeb 消融跨度明显缩小。
- missing_evidence: 独立大规模复跑、复杂动态课程/多模态 pipeline 的吞吐与恢复成本。
- next_review_focus: 主线上游集成、不同集群配置的恢复成本和外部复现。
- last_review_result: 11-23增量复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Fri, 2 Oct 2026 10:06:32 UTC (531 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-14增量复评：当前作者入口可得，elastic batch一致与全训练权重一致仍须分开；本轮未新增独立拓扑恢复测量。

## jerrysfls/HyQuant

- repo: jerrysfls/HyQuant
- url: https://github.com/jerrysfls/HyQuant
- direction: LLM Serving / Attention / KV cache / Triton
- first_seen: 2026-09-12
- last_review: 2026-11-23
- next_review: 2026-11-30
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：作者README可得，prefill选点/低bitprefix与local/staging重排边界保留，未新增独立同质量部署测量。
- status: watchlist
- quality: B
- personal_value: high
- last_release: 未发现稳定 release
- last_commit_or_major_delta: 2026-10-03 仍未见稳定 release、框架集成或第三方端到端复现；转入长期观察
- main_evidence:
  - 提供 Qwen3、Llama 3 与 GLM-4 patch、融合 Triton attention、混合低比特 KV cache、评测脚本和 smoke test。
  - 作者把 kernel 加速与端到端 decode 收益分开报告，并明确垂直线检测和高精度保留的额外开销。
- missing_evidence:
  - 仓库仅有少量提交，未发现稳定 release、第三方复现或生产采用。
  - 论文实验限定单张 H100，尚缺并发 serving、跨 GPU 和框架集成验证。
- known_assets:
  - core code
  - Triton kernels
  - model patches
  - evaluation
  - smoke test
- next_review_focus:
  - 第三方端到端复现
  - vLLM/SGLang integration
  - batch、并发与跨硬件性能
- discovery_source: Hugging Face Daily Papers / arXiv / GitHub

## openai/NavierStokesAndEuler

- repo: openai/NavierStokesAndEuler
- url: https://github.com/openai/NavierStokesAndEuler
- direction: AI Scientist / 形式化验证 / 数学
- first_seen: 2026-09-10
- last_review: 2026-11-20
- next_review: 2026-11-27
- status: watchlist
- quality: B
- personal_value: high
- last_release: 未发现稳定 release
- last_commit_or_major_delta: 10-30浏览器直读仍列09-10 f9e8bc5与09-08 8937a8f；未确认新增独立数学审查。
- main_evidence:
  - 仓库包含 Lean 4.34.0-rc2 工程，按 NavierStokes、Euler 与 ComparatorChallenges 组织核心形式化内容。
  - 提供 Mathlib 缓存和完整构建路径，可由外部研究者独立运行 proof kernel 检查。
- missing_evidence:
  - 目前仅有两次公开提交，尚无独立数学审查或社区验证记录。
  - Lean 证明项通过不能自动保证形式化陈述完整对应千禧年问题的预期语义。
- known_assets:
  - core formalization
  - build instructions
  - accompanying paper
- next_review_focus:
  - 流体力学专家与 Lean 社区的独立审查
  - 自然语言论文和 Lean 定理在定义、假设、结论上的逐项对应
  - 后续修订、issue 与可重复构建结果
- discovery_source: OpenAI 官方研究发布 / GitHub
- last_review_result: 11-20增量复评：当前Lean作者README明确forcedNS两情形及Euler资产，数学自然命题与形式化对应、独立全构建/审查未完成，不把模型6.2或README可读当新证明。

## ifm-ai/uno

- type: github
- title: Uno: Unlocking Lossless Speedups in LLMs via Discrete Diffusion
- url: https://github.com/ifm-ai/uno
- direction: LLM 推理 / speculative decoding / 离散扩散
- last_review: 2026-11-23
- next_review: 2026-11-30
- watch_reason: 核心代码、训练 recipe、评测与 checkpoints 已公开，但截至本次复评仍未见稳定 release、主流 serving 集成或独立端到端复现，转入低频观察。
- trigger_events:
  - stable release
  - vLLM / SGLang integration
  - third-party reproduction
  - production adoption
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：作者README与release空核，训练/推理资产不等独立serving验证，与论文去重，保持低频观察。

## NVIDIA/TensorRT-Model-Connect

- type: github
- title: TensorRT Model Connect
- url: https://github.com/NVIDIA/TensorRT-Model-Connect
- direction: C++ 推理运行时 / 模型接入 / TensorRT / 验证契约
- last_review: 2026-11-20
- next_review: 2026-11-27
- watch_reason: 已公开核心代码、Qwen 端到端路径、模型 family 描述符、C++ runtime DSO 与 E2E oracle；截至 2026-10-08 未确认新的稳定 release 或独立硬件复跑，继续低频观察。
- trigger_events:
  - stable release
  - broader model qualification
  - independent hardware reproduction
  - ABI or bundle contract change
- last_review_result: 11-20增量复评：原README仍Public Preview，bundle/build/run入口真实；nightly不因APIprerelease字段变稳定，当前commit查询限流，不能称无变更；缺独立全模型/硬件资格。

## one2piece2hello/faibench_Frontier_InfraBench

- type: github
- title: Φ-Bench / Frontier InfraBench
- url: https://github.com/one2piece2hello/faibench_Frontier_InfraBench
- direction: AI 系统 / Coding Agent / Kernel / Runtime / Benchmark
- last_review: 2026-11-20
- next_review: 2026-11-27
- watch_reason: 85 项任务与离线评分仍可用，但当前未见稳定 release、独立跨硬件复跑或正式榜单；与同名活跃论文维持独立观察。
- trigger_events:
  - stable release
  - independent agent evaluation
  - cross-hardware recalibration
  - benchmark revision or leaderboard
- last_review_result: 11-20增量复评：原README85离线基础设施任务及CPU/GPU资产可得；与论文InfraBench去重，不当独立全平台复现；当前commit查询限流，保留缺口。

## redhat-et/vllm-helion

- type: github
- title: Helion vLLM Linear Backend
- url: https://github.com/redhat-et/vllm-helion
- direction: LLM Serving / GPU Kernel / AOT Autotuning
- last_review: 2026-11-23
- next_review: 2026-11-30
- watch_reason: 2026-10-11 复评未确认上游合入、独立端到端 benchmark 或跨硬件结果；作者 fork 已开放 Helion 线性后端、预调配置与 benchmark 工具，逐形状调优及维护成本仍待验证。 2026-10-18 复评仍未确认上游合入或独立同配置端到端复现。
- trigger_events:
  - vLLM upstream merge
  - independent benchmark
  - Blackwell or AMD end-to-end result
  - autotuning cost reduction

---
- last_review_result: 11-23增量复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-15增量复评：当前README/公开release核，仍需源码构建、未确认上游正式合入；与上游Helion11-12启发式不同项目，不借后者替代独立端到端验证。

## nvidia/Nemotron-3.5-Super-VL

- type: project
- title: NVIDIA Nemotron 3.5 Super VL
- url: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- direction: 开放多模态 MoE / Agent 推理 / 量化与缓存
- first_seen: 2026-10-16
- last_review: 2026-11-19
- next_review: 2026-11-26
- status: watchlist
- quality: A
- maturity: M2
- personal_value: high
- watch_reason: 120B-A12B 权重、技术报告、NVFP4 与服务配方已公开；需要独立同任务的质量/延迟/成本分层复现。
- trigger_events:
  - 独立 Agent 与视觉任务复跑
  - 量化、LiLiCorr、Dynamo 的消融与跨硬件结果
  - 权重、模型卡或许可实质变更
- last_review_result: 11-19增量复评：原NVFP4官方卡/资产可得；未新核跨模态长任务同预算质量成本或独立复跑，保留既有M2局部范围，不凭新模型整体热度升级。


## huggingface/tokenizers#2508

- type: project
- title: BERT / Unicode normalizer optimization
- url: https://github.com/huggingface/tokenizers/pull/2508
- direction: tokenizer / CPU 性能 / 检索服务
- first_seen: 2026-10-16
- last_review: 2026-11-25
- next_review: 2026-12-02
- status: watchlist
- quality: A
- maturity: M1
- personal_value: high
- watch_reason: 原团队提供待合并 PR、分语种性能矩阵和复现代码；中文及短文本有回退，需确认合并与正式发布。
- trigger_events:
  - PR merge 与稳定版发布
  - 独立语种/长度矩阵复跑
  - 中文性能回退修复
- last_review_result: 11-25增量复评：原GitHub API确认PR2508仍open/draft/merged=false，updated11-18T08:56:38Z；HTML16提交与stale移除不等合入。SIMD/unicode优化未独立验证，不升级主线支持。

## vllm/push-kv-and-adaptive-verification

- type: project
- title: vLLM Push KV connector and online Adaptive Verification
- url: https://vllm.ai/blog/2026-10-14-nixl-push-connector
- direction: prefill-decode 分离 / 推测解码 / 在线校准
- first_seen: 2026-10-16
- last_review: 2026-11-20
- next_review: 2026-11-27
- status: watchlist
- quality: A
- maturity: M2
- personal_value: high
- watch_reason: 两项 10 月 14 日漏报实现均有原团队技术文和代码；Push 的极端加速限定 1P1D/EFA 且关闭 decode 前缀缓存，AV 的收益限定可变长验证与合适 batch。
- trigger_events:
  - 独立真实生产负载复跑
  - 与前缀缓存、动态路由及双向 KV 的对照
  - AV 对更多模型对与 batch 的收益验证
- last_review_result: 11-20增量复评：原PushKV/AV技术正文可得，EFA与prefill prefix caching关闭配置保留；M2仅原有有限外部范围，无新独立全负载与总成本证据。


## 2610.22367

- type: paper
- title: Discovering state-of-the-art quantum circuits with large language models
- url: https://arxiv.org/abs/2610.22367
- direction: AI for science / verifiable search / quantum circuits
- first_seen: 2026-10-18
- last_review: 2026-11-20
- next_review: 2026-11-27
- status: watchlist
- quality: A
- maturity: M1
- personal_value: medium
- watch_reason: 八类基元有作者论文、程序校验和模逆 Lean 证明；仍需核查公开证明/电路资产、独立资源重算与物理门开销。
- trigger_events:
  - proof or circuit code release
  - independent resource recount
  - fault-tolerant cost analysis

---
- last_review_result: 11-20增量复评：作者abs当前v1（Thu, 15 Oct 2026 17:59:20 UTC (2,811 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：11-13增量复评：官方abs版本核验，作者资产M1维持；程序/Lean校验与实际物理门开销仍不同，独立资源重算待。
- known_assets: https://github.com/andigu/uncompute；tasks、uncompute/evalcore、tools/eval.py、Lean证明；Apache-2.0


# Recent High-value Archive

> 上限：20。  
> 保存近期已经完成重点分析、短期内不需要重复介绍的高价值项目。

<!--

## item-id

- type:
- title:
- url:
- archived_at:
- quality:
- maturity:
- personal_value:
- key_conclusion:
- reconsider_if:
-->

---

## crypto-20261123

- type: technical-report
- title: MiniMax 内部模型密码分析：公开研究资产，暂不能等同现行标准失守
- url: https://www.minimaxi.com/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model
- archived_at: 2026-11-23
- reported_at: 2026-11-23
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 11 月 20 日中文原文报告内部模型对历史候选、学术方案和公开挑战的分析，并公开技术报告与代码。本期补报。研究仓库将 COLM 结果限定为 COLM₀，将 ARADI 实用密钥恢复限定至八轮；这些对象、轮数与安全模型限定必须随结论保留，不能概括为主流加密普遍已被破解。作者报告与实现入口。；McEliece 的最高 43,400 倍和 HAWK 约 690 倍还涉及具体实例、硬件和核时换算。现有材料足以证明作者给出了可检查的研究实体，但本期尚未逐项验证攻击、专家反馈和全部同资源基线，因此保留 B 级。公告称已向方案作者披露，相关发现不影响现行主流密码标准；模型仍为内部研究版本、测试需申请，不能当作公众 API 已交付。当前可学习的是如何区分数学结构缺陷、实现 bug、缩减轮数与参数挑战，暂不据自报倍数改变部署判断。
- reconsider_if: 关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。

## distillation-20261123

- type: technical-report
- title: OpenAI 推理提取防护：能力迁移与提取成功率需要分别评估
- url: https://openai.com/index/combatting-adversarial-distillation/
- archived_at: 2026-11-23
- reported_at: 2026-11-23
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 11 月 20 日文章报告：内部自适应红队的受保护推理提取成功率，从原防护 GPT‑6 Astra 的 54.0% 降至更新防护 GPT‑6.2 Astra 的 0.2%。模型与防护同时改变，不能把全部收益归因于单一措施，更不能当作所有真实攻击的成功率。；作者还以同一个预训练 student 比较完整推理轨迹与摘要训练：完整轨迹在较大推理预算下保留更多 cyber 能力，低预算时部分结果反向。当前价值是将输出控制、模型训练与跨请求调查分层理解；缺公开完整数据和独立验证，不推断能力迁移已被消除，也不把历史活动重新出现当作新事件。
- reconsider_if: 关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。

## factory-20261123

- type: technical-report
- title: Performance Factory：用任务状态和恢复验证承接性能回归调查
- url: https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/
- archived_at: 2026-11-23
- reported_at: 2026-11-23
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 原始发布于 11 月 19 日，此前正文不可得，本期补报。系统用任务服务、dispatch、云端 Codex 和事件订阅串联调查、修复建议、工程师审核与上线后恢复验证；等待审核或部署时持久化任务，事件到达再唤醒。学习价值在于跨多次执行保留证据与明确状态转换。；作者报告三个多月 1,700 余次调查、600 余次根因定位；人工审查 100 条根因建议约 70% 准确。后者不是完整修复成功率。独立 reviewer 会检查反事实：未暴露于疑似变更的请求是否正常、回滚后是否恢复。历史回测还排除事后事故报告、旧记忆和泄露结论的遥测。；建议重点读 task service、adversarial review 和 backtest：学完可以为性能助手设计“证据足以定位”和“上线确已恢复”两个验收门槛。生产权限、遥测与完整工作流未公开，不能把案例当作可直接部署的开源产品；工程师仍决定发版，自动低风险发布是探索方向。
- reconsider_if: 关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。

## max-module-20261123

- type: technical-report
- title: MAX Module 重建：先用 eager 缩短迭代，再编译模型图
- url: https://www.modular.com/blog/reintroducing-max-module
- archived_at: 2026-11-23
- reported_at: 2026-11-23
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 11 月 19 日官方复盘，本期补报。旧 Module 直接建立在 graph stack 上，新 Module 在 eager 层之上提供类似 PyTorch 的写法，调试时即时执行，生产时用内置 compile 追踪成图，继续做融合、常量提升和内存规划。没有可比完整性能表，不把首次运行更快外推为 steady-state 吞吐全面提升。；Module 作为 Tree，与 Tensor 一起支持遍历、flatten 和结构保存；compile 将 Tensor 映射成 graph weights。分布式 Tensor 的逻辑数组与设备分片分开表达，不能仅因接口支持分布计算，就认定任意策略或多节点都已成熟。原文把 training、量化和 multi-node 列为 2027 方向。；旧实现移到 max.nn.legacy，计划在 2027 年第一季度移除，现在对已有模型有迁移价值。先比较权重注册、dtype／device 默认值和 compile 的调用方式，再看 Model Bringup Workflow；学完能区分开发执行模型与生产图优化。不要求迁移没有使用 MAX 的项目，也不把语法相近当作 PyTorch 全兼容。
- reconsider_if: 关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。

## dynamo-rl-20261123

- type: technical-report
- title: Dynamo rollout 服务：缓存局部性不能越过权重新鲜度契约
- url: https://developer.nvidia.com/blog/reducing-rollout-bottlenecks-in-reinforcement-learning-with-nvidia-dynamo/
- archived_at: 2026-11-23
- reported_at: 2026-11-23
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 11 月 19 日技术说明，本期补报。共享前缀请求集中到已有 KV 的 worker 能省 prefill，却也可能积压长 rollout；按请求数平均分配同样不等于按工作量平衡。Dynamo 管路由与 worker，RL framework 仍决定样本接受、权重更新时机和允许的 staleness。；ModelExpress 可从驻留 GPU 通过 NIXL 传权重，也可发送压缩 delta；接收者必须有匹配的 base version。替换 worker 的 checkpoint＋delta catch-up 和缓存处理需要训练框架协同，不能把“路由到健康 worker”当成任意在途轨迹都能无损迁移。；文中客户的最高 15 倍权重更新提速、最高 20% step 缩短及最高 5% GPU-hour 降低属于不同场景，不可拼成统一收益。建议按 rollout 尾延迟、重复 prefill、更新停顿分别建账，理解服务优化如何转化为被训练接受的样本；当前缺独立统一配置对照，保留 B 级。
- reconsider_if: 关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。

## harness-adapters-20261123

- type: technical-report
- title: Harness adapters：把真实 agent loop 放入 RL，收益仍受任务分布与选择偏差约束
- url: https://huggingface.co/blog/harness-adapters-at-scale
- archived_at: 2026-11-23
- reported_at: 2026-11-23
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: HF 官方团队 11 月 20 日公开 Qwen3.8-27B 的 Pi／Hermes／OpenCode LoRA 训练方案，本期补报。代理记录实际 harness 产生的 token，而非另写一份训练专用 agent loop；发布 adapters、任务、轨迹和训练工具入口，具体价值在于缩小训练与部署行为的差异。；训练前不只验证参考解通过，还检查空操作、已知错解和重放确定性，并排除评测题及相关仓库。部分任务从 base 多次采样中挑出成功率非零非一的集合；这能提供学习信号，却不证明 verifier 已覆盖全部投机。工具阻止记录也不能替代结果正确性的核验。；合并三个 rank32 LoRA 得 rank96，更新按一半权重叠加。thinking-off 的 specialist 多数更好，合并版在 thinking-on 条件更有优势。合并权重在 Terminal-Bench 上选过，因此该榜单略乐观；部分表只比较各次均成功评分的共同任务，不能与完整 89 题 headline 混用。省 token／工具的百分比还需分清全部任务与双方均解决的任务。；AutomationBench 的分布外结果没有清晰普遍迁移，Hermes 还落后；作者也观察到 non-thinking 输出里出现类似推理的文本。现在值得读数据验证、checkpoint 选择和逐任务 paired results，学会评价“效率提升”是否付出能力退化或选择偏差。尚未独立复跑全 recipe，不把演示视作通用 agent 的默认升级。
- reconsider_if: 关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。

## perplexity-20261123

- type: technical-report
- title: 用 perplexity 跟踪预训练：可比较指标的提议，不是已知能力阈值
- url: https://openai.com/index/perplexity-and-intelligence/
- archived_at: 2026-11-23
- reported_at: 2026-11-23
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 11 月 22 日 OpenAI Chief Scientist 提议用预训练 perplexity／cross-entropy 辅助跨实验室进展与安全节奏讨论。文中的约 0.99、0.91、0.76 等是固定内部代码快照上的 log-perplexity，不能套在另一数据集或 tokenizer 上直接划能力等级。；作者承认跨团队数据混合不同、指标不直接对应任务、后训练与推理链改进无法充分体现、熵下界未知。未来 0.68～0.7 区间的能力变化属于推测；2026 年加速也主要归于长期研究与算力投入，不能作为自主递归改进已实现的证据。当前学习价值是将长期训练指标与任务验收并列使用，避免把相关趋势误作可移植的精确门槛。
- reconsider_if: 关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。

## medchem-20261123

- type: technical-report
- title: MedChemBench：部分得分要与真实选择、预测和实验结果区分
- url: https://openai.com/index/introducing-medchembench/
- archived_at: 2026-11-23
- reported_at: 2026-11-23
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 11 月 20 日发布，99 个历史问题来自 117 篇论文／专利，拆分分子结构、科学解释、选择与数值预测。本期补报。GPT‑6.2 Astra 的 84.5% 是可用分数份额，不是 84.5% 新药发现成功率；结构与解释表现强，不代表选化合物与预测同样可靠。；原文明确无法排除既往接触公开材料，且单次作答无工具或新实验。它适合学习分项 verifier 与部分评分如何揭露错误，不足以证明前瞻实验决策收益；不按刚发布论文进行重点推荐。
- reconsider_if: 关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。

## audio-20261124

- type: technical-report
- title: Qwen-Audio-3.1-Live：前台双工语音与后台任务分工，按连接时长计费
- url: https://help.aliyun.com/zh/model-studio/qwen-audio-3-1-live
- archived_at: 2026-11-24
- reported_at: 2026-11-24
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 百炼更新记录列 11 月 23 日上架：前台实时语音模型在应用或后台模型处理任务期间仍可交谈，完成后播报结果。Client 模式由应用处理任务，Responses 模式由百炼调用指定后台模型；两者都可接函数工具。这是交互编排能力，不等于语音模型本身完成复杂推理。；模型支持文本／音频输入输出及函数调用，不支持结构化输出、内置搜索、上下文缓存和模型调优。系统指令与函数配置合计最多 65,536 token，不能据此推断任意音频历史长度。WebSocket 当前最多五条并发连接。；北京 0.003330 元／秒、新加坡 0.005177 元／秒，单会话至少三秒，文字消息、静音和空闲时间也计费；后台模型另按实际 token 收费。现在的工程价值是把任务执行与语音响应分开，并为连接生命周期和双重计费建账。缺同条件端到端延迟、打断可靠性及独立体验证据，暂不为宣传的低延迟安排大规模迁移。
- reconsider_if: 版本/配置/强基线或独立验证有实质变化再复入，不因重现重复。

## nvme-20261124

- type: technical-report
- title: MoRI UMBP 的 NVMe KV 池：同容量接近 DRAM，收益来自保留时间与调度重叠
- url: https://vllm.ai/blog/2026-11-23-skip-the-dram-tier
- archived_at: 2026-11-24
- reported_at: 2026-11-24
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: 11 月 23 日 AMD／Embedded LLM 在 vLLM 发布工程分析。在 16 张 MI355X、1P1D 各 TP8、Kimi-K3 和 AgentX 会话回放中，同为 1.8TB 的 NVMe 池与 DRAM 池在 48／70／96 会话下吞吐差在 1% 内，另一组机器复测也接近。这个对照支持指定负载上的服务吞吐相当，不说明 SSD 的单次访问比 DRAM 快。；NVMe 池仍用 64GB DRAM 写缓冲和 16GiB 读 staging；它取消的是持久保留的 DRAM tier，并非无主机内存。ext4 文件通过 direct I/O、io_uring 读取，避免把页缓存命中误算为 SSD 性能。两池使用相同淘汰规则，命中率差最多 0.08 个百分点；vLLM 的异步 lookup／load 又让加载藏在 prefill 排队中。低负载没有排队遮掩时，128K 前缀的独立 MoRI 示例里 SSD hit 仍额外增加约 0.4 秒。；这里的 throughput 按 16 GPU 平均计算输入与输出 token，包含缓存 prompt token，不能当成生成 token/s。Kimi 测试还使用 DSpark 和 3.36 的合成接受长度，不能直接推广为完整真实采样质量／成本。长 prompt 的 kvlab 对照多为单次运行，集群本身约有 ±2.5% 波动；两池接近 1% 不能据此判哪一种更快。；最可迁移的实现问题是淘汰粒度：SSD 只追加 segment，删除单 block 并不释放磁盘空间。默认 4GiB segment 会连带淘汰活跃 KV，改到 256MiB 后命中率从 94.45% 到 95.65%，该配置吞吐从落后 DRAM 12.8% 到高 0.8%。GPU 中仍热门的前缀也要向池报告 touch，否则池看不到读取，会把未来仍需要的副本当冷数据。；混合模型还必须保留足以恢复的状态，而不只是 attention KV。KDA 的 checkpoint 密度会影响部分前缀命中与写入量；增加 checkpoint、丢弃被替代状态和 bounded replay 的收益来自不同实验，不能相加。DeepSeek-V4.1-Flash 的 bounded replay 数据是在 DRAM 池得到，文章明确它尚未跑 NVMe；不要把它的 2.2 倍结果宣传成 SSD 加速。；容量预算应从实际写速率推导。作者在一个负载下约写 83TB／日，测试的两块 3.84TB、约 1DWPD SSD 会消耗到约 11DWPD，额定寿命折算只有约五个半月。一天保留、83TB 池和约 5.9 万美元五年成本是按挂牌价格与耐久度计算，未实测该规模，也未计电、机架和服务器；最大实测池仅 4.6TB。；版本前提尤其重要：MoRI #967 于 11 月 17 日合入，修复 policy SSD backend 忽略环境配置的问题；旧版本可能悄悄仍用 4GiB segment、CRC 与 strict durability。本文基准关闭 CRC、采用 re
- reconsider_if: 版本/配置/强基线或独立验证有实质变化再复入，不因重现重复。

## llvm-options-20261124

- type: technical-report
- title: LLVM 库选项迁往 TableGen 与 LLVMContext：隔离配置值，仍要串行解析
- url: https://maskray.me/blog/moving-llvm-cl-options-to-tablegen
- archived_at: 2026-11-24
- reported_at: 2026-11-24
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: MaskRay 于 11 月 22 日复盘迁移，本期补报。release/23.x 的约 2,860 个 llvm/lib 全局 llvm::cl 选项，在 main 剩约 1,070 个；大部分改为 TableGen 声明、每库一个配置 struct、值归属 LLVMContext，其余删除。核心价值是让同一进程里的 JIT／多编译会话拥有不同设置，同时减少进程启动时的动态初始化与注册开销。；按库的 .td 生成选项表、默认成员值和 apply 方法；目标库在已有初始化函数中注册。读者沿已经持有的 context、TargetMachine 或 MC options 绑定配置引用，而不是每读一次都全局查找。不同库不应直接 extern 引用彼此的选项，确需共享的含义应经 API 参数传入。当前 X86Options.td 与 CommandLine.h 均有真实接口可核。；C++ embedder 不能只改配置存储、不改解析路径。新 cl::parseCommandLineOptions(Context.getLibraryOptions(), ...) 认识库选项；旧大写 ParseCommandLineOptions 明确不认识，可能报 unknown。#242689 在 11 月 14 日已合入，因此文章不是这项修复当天才落地。TargetOptions 的 MCOptions.LibraryOptions 也要指向正确 store，否则某条编译分支仍可能无声丢失设置。新旧入口的兼容边界。；“per-context”不表示可以任意并行解析：作者明确 parser 仍有全局状态，须先初始化 targets、解析选项，再启动编译线程。C API 暂保留全局 store 的兼容路径，也应在创建 context 前解析；不能把 C++ 两 context 的行为直接套给稳定 C API。库选项不写入 bitcode，需要穿越 LTO 的语义应使用 IR attribute／module flag，开发调节项则在链接阶段重新传入。；一个有价值的失败证据是早期 ThinLTO backend 创建 TargetMachine 时没有关联 context options，导致 -mllvm 设置丢失。仅比较函数签名很容易漏掉这类行为链。另一个测量陷阱是减少 .bss 后静态地址变化，影响以指针哈希的 AnalysisManager，曾表现为约 +0.15% instructions；固定地址后消失。因此启动成本收益、编译热路径及地址布局扰动应分别测量。；作者的四库绑定测量约在 ±0.02% instructions:u 内，部分库还减少对象体积／启动工作，但不是完整编译器统一提速承诺。迁移仍在 main，文章以 LLVM 24 为首个发行边界，MLIR／Polly／BOLT 等后续处理
- reconsider_if: 版本/配置/强基线或独立验证有实质变化再复入，不因重现重复。

## agent-evals-20261124

- type: technical-report
- title: Agentic evaluation：先检查验收究竟证明了什么，再比较分数
- url: https://huggingface.co/blog/agentic-evals
- archived_at: 2026-11-24
- reported_at: 2026-11-24
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: HF 官方团队 11 月 23 日的教程以八个合成 Raman 光谱任务说明评测维护。只核缺陷比例的 grader 可以被不拟合光谱的捷径骗过，后来补入拟合输出检查；这说明最终数值正确未必证明目标技能得到执行。其环境、参考解、验证器与轨迹均有公开资产，适合学习验收设计，而不是据八题给模型作广泛排名。；作者 24 次试验中一次成功意义的 pass@3 为 7/8，但每次都成功的 pass^3 仅 1/8；复跑为 10/24，与初次 11/24 不同。模型过早宣布完成、缺依赖与拟合失败也要从轨迹区分。固定 provider 后同一模型还出现不同计数，比较时应记录服务实现与版本。；建议投入 Appendix A 的原任务基线、错误解负例和结果汇总三处：先确保 oracle 在环境中通过，再验证无操作、捷径和合法替代解。学完能把“结果像正确答案”与“证据足以支撑声明”分开。公开代码与任务不等于原论文引用的全部历史 benchmark 问题已独立核验；当前例子是合成、开发集且很小，真实实验数据的适用性仍需另测。
- reconsider_if: 版本/配置/强基线或独立验证有实质变化再复入，不因重现重复。

## ship-20261125

- type: technical-report
- title: Claude Ship：把修复、批准与合并权限分开管理
- url: https://claude.com/resources/articles/introducing-claude-ship
- archived_at: 2026-11-25
- reported_at: 2026-11-25
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: CodeReview GA、PRSteward与Approvals beta角色分离，Steward不批准/合并，仓库规则仍决定merge；observe可能计费，ZDR/HIPAA/CMK暂不可用，内部翻倍/rollback数据非单产品因果。
- reconsider_if: 正式版本/核心契约、同配置强基线或独立验证有实质变化再复入，不因列表重现重复。

## efs-20261125

- type: technical-report
- title: EFS 与零保留 beta：数据由客户保管，不等于不做跨请求监控
- url: https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards
- archived_at: 2026-11-25
- reported_at: 2026-11-25
- quality: B
- maturity: M1
- personal_value: medium
- key_conclusion: 客户保管I/O与key，自动监控生成SafetyCase；供应商ZDR不等全链无留存，beta及平台/费用边界明确，不能推其他产品同样支持。
- reconsider_if: 正式版本/核心契约、同配置强基线或独立验证有实质变化再复入，不因列表重现重复。

## cudss-20261125

- type: technical-report
- title: cuDSS 1.0：稀疏求解的稳定性、内存与阶段成本应一起评估
- url: https://developer.nvidia.com/blog/accelerating-direct-sparse-solvers-for-computational-engineering-with-nvidia-cudss-1-0/
- archived_at: 2026-11-25
- reported_at: 2026-11-25
- quality: A
- maturity: M1
- personal_value: extremely-high
- key_conclusion: 23日新技术复盘非软件首发；matching+scaling/BunchKaufman 2x2改善限定矩阵backward error，代价fill/analysis；阶段2.5/5.9/151x不当E2E，symbolic替换1.18/1.14为估计；hybrid storage/execute区分，allocator/prefault例与迁移NVRTC/API核，无独立GPU运行。
- reconsider_if: 正式版本/核心契约、同配置强基线或独立验证有实质变化再复入，不因列表重现重复。

## gr-20261125

- type: technical-report
- title: vLLM-GR：把共享历史的多候选搜索留在同一次请求内
- url: https://vllm.ai/blog/2026-11-24-vllm-gr-announcement
- archived_at: 2026-11-25
- reported_at: 2026-11-25
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: beam session共享用户历史与parent suffix；BF16OneRec1.7B相同合成输入生成3token，48批/3warmup的整batchP99含host结果不含HTTP；K=W与2W不同，Ascend约束和后端revision不齐，不跨图泛化。
- reconsider_if: 正式版本/核心契约、同配置强基线或独立验证有实质变化再复入，不因列表重现重复。

## ernie-plugin-20261125

- type: technical-report
- title: ERNIE 5.5 Flash Preview 的 vLLM plugin：模型扩展与框架复用分开交付
- url: https://vllm.ai/blog/2026-11-24-ernie-5-5-flash-preview
- archived_at: 2026-11-25
- reported_at: 2026-11-25
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: vllm0.32正式wheel+plugin注册模型/config/parser延迟导入并applypatches；单kernel1.55–6.53x及1M indexer1.4x非E2E；MXFP4 routed/FP8其他与KV缓存精度分别对待，128K示例非1M资源保证，未独立复跑。
- reconsider_if: 正式版本/核心契约、同配置强基线或独立验证有实质变化再复入，不因列表重现重复。

## shirudo-20261125

- type: technical-report
- title: Shirudo：签名缓解补丁与可核验状态，不能代替补丁效果验证
- url: https://github.com/shirudo-dev/shirudo
- archived_at: 2026-11-25
- reported_at: 2026-11-25
- quality: B
- maturity: M1
- personal_value: extremely-high
- key_conclusion: OpenAI/Cisco23日pre-release，signedloaderABI+内核补丁+TPM2.0，受控Java4Shell不当任意生产保障；core upatch/attest入口静态核；官方threatmodel U1未pinAK/expectedstate不完成认证，U11 init失败可继续boot，签名/测量不代替缓解语义，未加载/全审计。
- reconsider_if: 正式版本/核心契约、同配置强基线或独立验证有实质变化再复入，不因列表重现重复。

## sirius-20261125

- type: technical-report
- title: Sirius 进入 DuckDB core extension：接口方便，基准边界仍需对齐
- url: https://github.com/sirius-db/sirius
- archived_at: 2026-11-25
- reported_at: 2026-11-25
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: DuckDB2.0 coreextension保留CPU优化与不支持回退；tuned双GPU3.25–5.5x/79%querytimecost需保留GPU不含fetch/export而CPU含CSV、默认10TB未完成，成本排除startup/storage/S3idle；pinneddevbench资产非独立同边界复现。
- reconsider_if: 正式版本/核心契约、同配置强基线或独立验证有实质变化再复入，不因列表重现重复。

## quantum-20261125

- type: technical-report
- title: Gemini＋Lean 的量子程序搜索：形式正确性与实际硬件资源仍是两层证据
- url: https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/
- archived_at: 2026-11-25
- reported_at: 2026-11-25
- quality: B
- maturity: M1
- personal_value: medium
- key_conclusion: 23日官方blog，论文Nov6v1/Nov16v3；agent搜索+Lean verifier，main框架/specs与discoveries分支分开；classicalcompute/controlflow成本仍future，资源度量不当实量子硬件收益，未独立Leanbuild/规格语义全审。
- reconsider_if: 正式版本/核心契约、同配置强基线或独立验证有实质变化再复入，不因列表重现重复。

# Low-value / Deferred

> 低价值或当前证据不足的条目只保留最小状态，避免重复扫描和重复深评。

<!--
- id:
  reason:
  reconsider_after:
-->

---

- id: conference-awards-initial-backfill
  reason: 11-25复评：CGO25原programme、CGO26/MLSys26官方主页当前可得；只复核可见名单与初筛范围，尚未完成所有要求会议最近两届逐篇回补，不建立成功会议cursor。下一批优先CGO25三篇作者正文/资产。 既有结论/复入条件：11-19增量复评：CGO25/26官方主会与programme恢复，25 Distinguished session明确SortingKernels/Tensorize/DeploymentRobustness三题，26旧身份承接；MLSys25/26官网和papers入口可得但当前可见页无可靠完整奖项标识。两试探awards/News入口404不当未获奖。初始回补其他会议/届次及逐篇资产深核仍未完成，不初始化成功会议cursor；下批优先CXLfork/H-Houdini与CGO25三题。 既有结论：11-14 PLDI2025/26官方主会论文页恢复；2025 Distinguished可见TreeBorrows、DestabilizingIris、PrincipalTypeInference、RCU RelaxedMemory、PracticalTypeInference、AWDIT，2026含Prism已报。名单/分类补核，不声称其他奖项或整届深评完成；优先TreeBorrows/RCU后续资产初筛。CGO前次两届名单及ASPLOS旧待办继续，其他会议首轮范围未闭合，无成功cursor预填。
  reconsider_after: 2026-11-28

- id: 2610.23328 / Peak-Memory Schedules You Can Trust
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30核arXiv仍v1并重读固定生成程序重排、所有权/分配契约与GPU限制；未定位可核验作者完整复现包，不把CPU编译重生失败比例或理想live-byte峰值当通用GPU节省。继续观察。
  reconsider_after: 2026-11-27
- id: 2610.23044 / Where Does Performance Go? C-to-Rust
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1，复核profile/LLVM IR/remark与行为—性能双门控；正文GitHub多为第三方基线，未定位作者工具/完整工作负载包，测试一致不等语义证明。继续观察。
  reconsider_after: 2026-11-27
- id: 2610.23787 / DLite
  reason: 11-19增量复评：原作者abs当前v1（Fri, 16 Oct 2026 17:18:54 UTC (795 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-16v1，作者当前README/核心tree与原训练资产入口复核；history-free draft KV不消除target历史，轻顺序head/两阶段训练成本需计入。完整vLLM适配仍不能由模型页示例替代，未核到独立服务吞吐/质量新证据，M1继续观察。
  reconsider_after: 2026-11-26
- id: xiaomi/mimo-v2.6-pro-ultraspeed
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：10-30阿里云原10-19条目仍可读，今日Ling上架非MiMo更新；未确认新的同口径benchmark/公开权重或复跑配方，不据速度宣传推荐。
  reconsider_after: 2026-11-27

- id: 2610.26632 / When the harness decides success
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Mon, 19 Oct 2026 15:59:13 UTC (634 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-16增量/优先级复评：arXiv仍10-19 v1；本轮版本增量没有补齐raw transcripts、冻结ARC和独立复跑，原四游戏/单配置外推边界保持。 既有判断：11-09 arXiv仍10-19 v1，HTML未恢复。保持冻结ARC、原始轨迹不可得和四游戏外推边界。 既有判断：11-02仍10-19v1；HTML404后原abs与作者当前README恢复，预注册/冻结ARC/成本账本可得，raw transcripts仍不公开且两项分析依赖它，四游戏单次配置局限未解除；M1，未确认独立完整复跑，不重复推荐。
  reconsider_after: 2026-11-30
- id: 2610.26693 / Parallel Language Models via Variational Decoding
  reason: 11-19增量复评：原作者abs当前v1（Mon, 19 Oct 2026 16:34:54 UTC (322 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-19v1，HTML方法/资产链接复核，mandt-lab/plm内容API404，无法确认可检查作者核心；并行联合建模与额外latent计算成本仍需完整端到端验证，保留M0观察，不把404判为永久无代码。
  reconsider_after: 2026-11-26
- id: 2610.22791 / Harness-Policy Optimization
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1，核Self-HPO README中base/HPO/Self-HPO policy与harness链接、8B200/Orchard及评估入口。作者资产M1成立；独立同预算交叉组合、训练与harness搜索总成本尚未核齐，不只按均值提升推荐。
  reconsider_after: 2026-11-27
- id: FairStress / https://huggingface.co/blog/allenai/fairstress
  reason: 11-16增量/优先级复评：原Ai2 10-20文章当前可得，300情景与扩展13M用例分开；对称公平定义与独立域泛化/当前采用需求仍待，不重复推荐。 既有判断：11-02复核作者10-20正文及主仓；仍为对称公平特定定义，300情景与扩展数据/拒答指标需分开；raw main README404不等仓库无资产。未确认独立泛化/当前直接采用需求，原M1资产结论保留，低频观察。
  reconsider_after: 2026-11-30
- id: ALTK-Evolve customer-service / https://huggingface.co/blog/ibm-research/altk-evolve-bc
  reason: 11-16增量/优先级复评：IBM原10-20文可得，Pass^4四次全过与mean、训练指南与额外token成本仍需区分；本轮无新独立同预算证据，M1保留。 既有判断：11-09 原IBM正文可得，仍是10-20研究。保留Pass^4、平均和模拟角色的独立口径，未见完整同预算复跑。 既有判断：11-02作者正文与当前README核验，latest仍10-20；sup3/全部guidelines、Pass^4与mean、GPT4.1/5.5模拟及token额外成本分开。AppWorld为不同实验，不能叠成统一提升；未确认新独立同预算复跑，M1观察。
  reconsider_after: 2026-11-30
- id: AnyLanguageModel 1.0 / https://huggingface.co/blog/anylanguagemodel-1-0
  reason: 11-17增量/投入复评：原10-20 HF文章与作者当前README可读；统一Swift接口、工具/结构化输出与provider reasoning replay边界为既有能力；无当前Swift采用需求或新增独立跨provider对照，不重复精选。 既有判断：11-03作者HF原文可得，仍为既有Swift统一模型访问路径；本轮未确认新独立采用、核心机制或对当前任务更高价值的实质变化，低频观察，不按聚合日期重复推荐。
  reconsider_after: 2026-12-01

- id: 2610.28595 / RTLRepairBench
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29核当前论文与作者核心README，reset/首周期oracle与spec-only基线结论未变；5784/5775差异及单draw限制保留。作者资产M1，未独立运行形式验证，不重复推荐。
  reconsider_after: 2026-11-27
- id: 2610.28576 / Token-Energy Law
  reason: 11-19增量复评：原作者abs当前v1（Tue, 20 Oct 2026 17:32:08 UTC (765 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-20v1，HTMLDiscussion/Limitations复核：GPU-board/full-history denseBF16、观察到的decode时间与model/hardware/runtime专用系数，不含CPU，MoE/multinode/不同graph policy需另验证；未定位作者完整测量核心或独立外推，不当免测量能耗预测器。
  reconsider_after: 2026-11-26
- id: 2610.28369 / Dont Skip the Baseline
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1，正文继续称will release code；K_eff匹配是expert activation代理，不能替代真实端到端成本与路由/通信对照。未确认研究核心复跑包，不据此断言ACE已被证伪。
  reconsider_after: 2026-11-27
- id: 2610.28577 / AKV
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29核当前论文/作者主仓与操作入口；KV操作与版本/引用/恢复契约仍需实际system核验，token费率成本不当GPU账单。未独立逐出/恢复/并发复跑，维持M1观察。
  reconsider_after: 2026-11-27
- id: 2610.28441 / Stratified Sparse Attention
  reason: 11-19增量复评：原作者abs当前v1（Tue, 20 Oct 2026 16:02:12 UTC (2,105 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-20v1，作者SSA-Paper-Code当前PQIS最小核心/benchmark说明可得，M1；优化GPU版本heavy fraction固定，adaptive仍未来。1MH200 batch1注意力层1.79倍、batch16 2.96倍非全模型吞吐；完整训练/serving质量和独立复跑待，不重复早期数字。
  reconsider_after: 2026-11-26
- id: 2610.28619 / Adaptive Multi-Token Prediction
  reason: 11-19增量复评：原作者abs当前v1（Tue, 20 Oct 2026 17:56:32 UTC (655 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-20v1，全文局限明确单序列且无KV-cache，batched缓存成本未来；4.1倍相对plain decode而相对固定window最多10%、8/10设置。未定位作者完整核心及独立真实缓存服务复跑，维持观察。
  reconsider_after: 2026-11-26
- id: RFD4-Proteina / https://developer.nvidia.com/blog/design-proteins-with-rfd4-proteina-using-reward-guided-inference-time-search/
  reason: 11-16增量/优先级复评：原10-21教程当前可得，reward-guided inference搜索和湿实验成功率仍不同；本轮未运行安装/GPU、未核新增独立全链成本，当前无蛋白采用需求。 既有判断：11-02原10-21教程与作者当前README复核，训练/采样/reward、PyPI/Diffusers与默认compile/可选BioIR有实际入口；不执行安装及主机改动。指定生成效率非湿实验设计成功率，独立全链成本与当前个人采用需求未补，低频观察。
  reconsider_after: 2026-11-30
- id: SynthID-Bio / https://deepmind.google/blog/introducing-synthid-bio/
  reason: 11-16增量/优先级复评：原DeepMind正文可得，旧三靶点作者实验不补齐独立篡改鲁棒性；仅增量复评，不推进整个DeepMind历史源游标。 既有判断：11-09 原DeepMind正文仍为09-30。三靶点作者实验与水印提取路径分开，未获得可复现独立篡改鲁棒性测试。 既有判断：11-02官方09-30正文复核：三靶点作者湿实验、序列水印与AF3坐标路径分开；专家引语不是独立完整篡改鲁棒性复现，正文后续论文/全资产仍未闭合，不推进DeepMind全源，继续观察。
  reconsider_after: 2026-11-30
- id: Raschka-classifier-history-and-jev / https://magazine.sebastianraschka.com/p/classifier-history-and-jev
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：09-29教程已核原始日期及正文，主要为分类与校准解释，非新独立benchmark；当前投入优先级较低。
  reconsider_after: 2026-11-27

- id: granite-speech-5 / https://huggingface.co/blog/ibm-granite/granite-speech-5
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-21 IBM Enterprise正文已核，2B ASR/翻译及470M CTC、4.1 Plus更新真实；现阶段语音工程投入优先级低，WER/RTFx作者测量，暂不推荐。
  reconsider_after: 2026-11-27
- id: kumo-forecast / https://huggingface.co/blog/nvidia/kumo-forecast
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-21 NVIDIA Enterprise正文已核，340M MOMENT编码器+检索增强预测头及代码/权重；当前用户价值较低，未核实完整量化强baseline，暂不推荐。
  reconsider_after: 2026-11-27
- id: hf-train-agents-curriculum / https://huggingface.co/blog/huggingface/train-agents
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-20 HF团队作者课程整合，虽为Community模板但作者官方；主要归纳既有学习材料，未识别足以改变当前判断的新技术，暂缓。
  reconsider_after: 2026-11-27

- id: 2610.29932 / FrontierCS 2
  reason: 11-19增量复评：原作者abs当前v1（Wed, 21 Oct 2026 16:04:27 UTC (638 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-21v1，全文方法补核48任务13域、保留依赖而删除论文核心实现的reference构造及held-out workload；100+private仍未来。原作者源码/论文污染、oracle隔离和公平预算未独立审计；既有M1不因本轮未恢复全部核心链接降级，不重复推荐。
  reconsider_after: 2026-11-26
- id: 2610.29767 / ALIAS
  reason: 11-19增量复评：原作者abs当前v1（Wed, 21 Oct 2026 14:02:02 UTC (88 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-21v1，HTML行为判分、改名暴露控制与局限复核；已知任务/训练集未知时不能把所有下降归记忆。作者链接LUC-AI4FM/ALIAS本轮默认main读取404，未闭合仓库可得性，不断言永久无代码；核心可运行与独立审计仍待。
  reconsider_after: 2026-11-26
- id: 2610.29545 / PACE
  reason: 11-19增量复评：原作者abs当前v1（Wed, 21 Oct 2026 10:31:52 UTC (411 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-21v1，HTML方法/局限补核四类Qwen hybrid GDN及decode buffer/scale内存、作者重实现baseline；不能推广所有sequence mixer或忽略长序列质量。作者完整核心/独立端到端质量成本未确认，M0继续观察。
  reconsider_after: 2026-11-26
- id: 2610.29822 / UserSWE
  reason: 11-19增量复评：原作者abs当前v1（Wed, 21 Oct 2026 14:46:22 UTC (2,163 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-21v1，HTML补核EqualPass需实际重写测试通过而baseline失败、72个维护任务与20859内部用户会话；raw会话不公开，跨模型Reviewer不等独立gold。harness/泄漏隔离、预算稳定性与外部真实用户证据仍待。
  reconsider_after: 2026-11-26
- id: kumo-relational / https://huggingface.co/blog/nvidia/kumo-relational
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-21 NVIDIA Enterprise文章，非HF团队自动Tier1；定向读原文，合成关系预训练与时间截止上下文有代码入口，当前用户数据库预测投入价值较低，不因标题领先推荐。
  reconsider_after: 2026-11-27
- id: vocabx / https://huggingface.co/blog/Dharma-AI/vocabx-vocabulary-specialization
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30核原作者10-21正文，仍为待发论文预览；葡语评分Qwen3-4B/5090特定负载与计费结果不能外推通用节约77%。未确认完整复现资产，继续观察。
  reconsider_after: 2026-11-27
- id: claude-fold-subagents-20261022
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：正确官方Fold正文恢复可读，harness上下文/子agent折入的取舍尚未形成独立同预算复跑；旧10-22文不按本日新发布，当前不优先。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23已报B/高；按需上下文与共享主循环的工程建议，客户约2倍个案非普遍对照；有迁移资产触发再评。
  reconsider_after: 2026-12-25
- id: claude-duet-20261021
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：原Claude Duet正文可得；产品采用/权限与实际编码机制、独立成本证据分开，未形成比当前RL/IR/控制面更高投入价值。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核正确官方claude-duet与10-23安全正文，仍为美国Pro/Max候补研究预览、共享套餐额度，已报内容不重发。原始introducing-claude-duet猜测路径失败后由官方列表/搜索定位；未确认独立长时成功率/消耗和权限隔离测量。
  reconsider_after: 2026-12-25
- id: minimax-miniapp-20261022
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：恢复MiniMax中文真实MiniApp正文，非猜测英文404；仍10-22开发工作流公告，未核齐核心方法/公开完整复跑，当前暂不投入。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23已报B/中；中文原文与MiniMax-Code-MiniApps源码仓库，前端/Node/宿主分层；部分统一授权工具入口仍计划，非代码沙箱证明。
  reconsider_after: 2026-12-25
- id: claude-security-continuous-20261021
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：正确官方continuous security正文可得，持续扫描/修复追踪属于产品工作流，独立检出/误报/修复归因与总成本未补齐，低频观察。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23补报B/中；Enterprise public beta，持续扫描/修复验证与API/MCP闭环，缺独立误报漏报评估。
  reconsider_after: 2026-12-25
- id: openai-fde-20261022
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：本轮原入口访问受限，未取得可替代原正文的完整新增技术说明；不以搜索摘要判定FDE新能力或无更新。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23已报B/中；EDA案例harness到公共skills/plugins，内部案例数字无公开完整工作负载，当前学习看验证路径。
  reconsider_after: 2026-12-25
- id: openai-google-cloud-20261021
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：当前固定源有限列表不能补全此旧合作公告，未取得新的原始技术增量，维持低频观察，不虚填内容已复核。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23正文核验：Model Garden/Marketplace与云承诺额度渠道，GA计划未来几周；无新模型技术增量，暂不推荐。
  reconsider_after: 2026-12-25
- id: openai-uber-work-20261022
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：旧Uber采用案例的独立技术/成本证据未补齐；本次有限原源不支持新结论，当前暂不投入。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23核原文为员工采用与合作扩展，缺新技术/可复跑方法，低重要性不纳入。
  reconsider_after: 2026-12-25

- id: helion-compileiq-20261019 / https://pytorch.org/blog/one-search-two-layers-compiler-controls-inside-pytorch-helion-using-nvidia-compileiq/
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：原Helion CompileIQ正文可读；与昨天已报新启发式不是同一事件，原两层搜索/ACF条件和构建成本保持，无新独立复跑不重报。 既有结论：11-07：原PyTorch Helion/CompileIQ正文可得；两层搜索/编译控制与总搜索成本需分开，未完成新增核心/独立同预算复跑，保留观察。 既有结论/复入条件：Archive容量轮换，保留已报去重；有配置接口与预调优 kernel；GB200/CUDA13.3/Triton3.8 作者重测的 kernel 收益约 4.8%/6.9%，非端到端或独立结果；保留无 ACF 基线并逐环境校验。
  reconsider_after: 2026-11-30

- id: mlir-static-memory-planner-20261019 / https://blog.llvm.org/posts/2026-08-24-gsoc-2026-static-memory-planner/
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：原LLVM静态内存规划正文可读，仍旧工作；本轮只入口增量核，别名/生命周期/执行次序完整核心证明未补。 既有结论：11-07：原LLVM GSoC静态内存规划正文可得；分配/所有权与执行次序假设仍需具体pass验证，未当通用GPU节省或完成核心审计。 既有结论/复入条件：Archive容量轮换，保留已报去重；10-19 技术复盘，基础/控制流修正代码此前已合并；别名、嵌套释放与保守生命周期是主要学习价值，未证实通用性能收益。
  reconsider_after: 2026-11-30

- id: anthropic-scion / https://www.anthropic.com/engineering/redesigning-source-control
  reason: 11-16增量/优先级复评：恢复正确官方/research/redesigning-source-control正文；首发10-13、更新10-15未变。此前changeset/派生缓存/在线客户端取舍和内部自报保持，无新开源或独立性能证据；原308不再记正文不可得。 既有判断：11-07：原Anthropic地址返回308，正文获取未闭合；不由重定向判无文章，后续核正确目标与现有主路径取舍。 既有结论/复入条件：Archive容量轮换，保留已报去重；正文 10-13 发布、10-15 更新，列表 10-19 不作首发日；changeset/派生数据/在线客户端/不可变缓存值得学习，200 倍基础设施缩减为内部自报，未开源。
  reconsider_after: 2026-11-30

- id: sglang-v0.5.22 / https://github.com/sgl-project/sglang/releases/tag/v0.5.22
  reason: 11-07：v0.5.22 release原文可得，已被0.5.23 supersede；旧版不重复深评，新正式版已有独立归档，复入需新机制/负例证据。 既有结论/复入条件：Archive容量轮换，保留已报去重；10-19 正式版；prefill_complete KV 分配为 opt-in，early 仍默认；特定压力负载 26.8% 吞吐/48.9% p95 TTFT 为作者结果，后续 rebase 验证仍需补齐。另修正混合模型推测解码与结构化输出的 Mamba 状态追踪边界。
  reconsider_after: 2026-11-28

- id: torchtpu-20261020 / https://github.com/google-pytorch/torch_tpu
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：作者仓库入口可得；torch_tpu既有后端/代际实验条件保留，无新独立硬件构建与稳定性证明。 既有结论：11-07：torch_tpu当前公开入口可得；公开代码不代表全硬件/依赖独立构建验证，未运行设备或完成新内核审计。 既有结论/复入条件：Archive容量轮换，保留已报去重；10-20 新原生后端；公开 0.2.0 安装与文档，eager/StableHLO/PjRT 与插件路径可审查；无崩溃与数值容差检查不等价，vLLM 插件 Python3.12/v7x 与其他代际实验支持有边界。
  reconsider_after: 2026-11-30

- id: spyre-dataflow-scheduler / https://github.com/torch-spyre/dataflow-scheduler
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-14增量复评：作者dataflow scheduler仓库可得，局部heuristic/LLVM固定依赖与matmul边界保持，未新增真实设备独立公平对照。 既有结论：11-07：dataflow-scheduler当前作者入口可得；原队列/设备栈条件保留，未追加真实设备独立性能与公平调度验证。 既有结论/复入条件：Archive容量轮换，保留已报去重；10-20 技术文和 Apache-2.0 核心/测试/CLI；固定 LLVM22.1.3，KTIR→ScheduleIR→DFIR，以架构图合法化数据搬运，V1 局部启发式，matmul 尚待完善。
  reconsider_after: 2026-11-30

- id: 2610.31633 / BeNice!
  reason: 11-19增量复评：原作者abs当前v1（Thu, 22 Oct 2026 17:49:44 UTC (2,533 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-22v1，首次恢复作者sandyresearch项目页→parcae主仓README，BeNice finetune/eval configs、训练命令与HF权重入口可得；完整核心/吞吐驱动未审计，不自动视M3。随机深度收缩不保证同固定点，须basis-shift修复；tokenizer与ClimbMix路径需匹配。23.6%/83.6%仍作者内存受限条件，真实serving独立验证待。
  reconsider_after: 2026-11-26
- id: 2610.31646 / Low-Bit N-Gram Embeddings
  reason: 11-19增量复评：原作者abs当前v1（Thu, 22 Oct 2026 17:56:13 UTC (246 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-22v1，论文直链dualverse-ai/lowbit-ngram当前README可得，31M等五小模型、三seed/低bit微调及大模型评估命令有入口；不包含数据/checkpoint，主核心未全审计/运行。表索引与16bit scale、表内存非全LLM内存、真实吞吐/外部验证仍待；不把首次读到repo当今日新发布。
  reconsider_after: 2026-11-26
- id: 2610.31522 / Beyond Causal Masks
  reason: 11-19增量复评：原作者abs当前v1（Thu, 22 Oct 2026 16:34:32 UTC (117 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-22v1，全文局限确认prefix invariance是必要实践检验非形式因果证明，失败需定位具体实现路径；此前24层泄漏与12层重训不混作checkpoint修复。未核作者完整核心，外部教学重构不当独立原模型复现，继续观察。
  reconsider_after: 2026-11-26
- id: decisions-api-ga-20261022 / https://openai.com/index/decisions-api/
  reason: 11-16增量/优先级复评：原OpenAI Decisions全文经web恢复，仍10-22GA；native JSON/Live三类答案和既有400问题范围不变，用户引语不替代独立校准与延迟，不重复推荐。 既有判断：11-07：原OpenAI Decisions页面403，未取得当前完整正文；保留原证据缺口，不按可检索摘要宣称GA的新性能。 既有结论/复入条件：10-31官方10-22GA正文复核，400问题/native JSON/Live集成/缓存与驻留为已知能力；Box30例与Datadog引语不是完整独立校准/延迟测量，未确认新交付或同口径外部复跑，不重复入选。
  reconsider_after: 2026-11-30
- id: claude-google-cloud-anthropic-managed-20261022
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：旧托管云服务公告当前未取得可验证的新系统增量；与Claude有限列表历史缺口分开，低频观察。 既有结论/复入条件：官方正文已核Anthropic managed完整平台/US与Global/IAM账单及data processor区别，质量B中但无当前采用需求，未入选；并非所有Google managed功能一致。
  reconsider_after: 2026-12-25
- id: agent-skills-aaif-20261022
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：标准治理/AAIF事项仍缺能改变当前技术学习决策的实现或独立验证；本轮未宣称完成标准全量历史核查。 既有结论/复入条件：官方捐赠名称/域名/GitHub与治理变化已核，未确认新的格式或执行语义变更；版本治理/安全指南仍计划，当前无实施增量不推荐。
  reconsider_after: 2026-12-25
- id: litpivot-20261023 / https://huggingface.co/blog/allenai/litpivot
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-07：Ai2 LitPivot原作者文章可得；文献检索工作流与引用/来源覆盖仍需独立评估，当前优先级低于已入选项。 既有结论/复入条件：10-31作者正文复核：problem/contribution/evaluation分面检索与证据修订、17人研究/5人形成性研究区分，文献片段和用户选择是主路径。未确认新独立长周期研究收益或当前采用需求，不将主观新颖性等同客观突破，不重复入选。
  reconsider_after: 2026-11-30
- id: granite-timeseries-ensemble-r1-20261022
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：旧Granite时序组合条目当前未补齐完整作者核心/独立预测任务对照，保留证据不足，不据同品牌Switch更新替代本条。 既有结论/复入条件：IBM Enterprise定向评估，97配置MASE0.683对单模型0.685增益有限，CRPS不全面领先，IQR过置信风险已核；无当前用户应用价值不入选。
  reconsider_after: 2026-12-25

- id: vllm-elastic-ep-20261019
  reason: 11-08 已报0.30弹性EP，未定位足以触发再入选的独立扩缩容证据；继续按恢复与控制面条件观察。 既有判断：Archive容量轮换；既有结论：10-19 漏报已补；异步准备+NIXL EP 保持 CUDA Graph 地址/布局，指定 DeepSeekV4Pro/GB200 的扩容暂停0.82s、总耗时92.34s；v0.30.0 有四 GPU 扩缩容/准确率测试，非独立复现。 再进入条件：独立跨拓扑复跑、失败恢复与控制面集成。
  reconsider_after: 2026-12-08

- id: mps-2.15-20261020
  reason: 11-08 已报MPS路径，本次可见PyTorch列表无相应新技术文章；未完成指定Mac配置的独立复测。 既有判断：Archive容量轮换；既有结论：10-20 HF 团队复盘，相关 grouped_mm/padding PR 9 月已合入；当前为候选版试用，2.16 另算。正文 MoE 5～6.5倍与小节1.3倍口径不同，日报不复述统一模型加速承诺；重点 GPU 偏移、driver memory 与 stream 生命周期。 再进入条件：正式版、独立硬件/模型复跑与2.16交付。
  reconsider_after: 2026-12-08

- id: minilangbench-20261019
  reason: 11-08 已报评测设计，未定位新的污染审计或独立harness对照。 既有判断：Archive容量轮换；既有结论：10-19 公开，10-21 补报；SQLite3.40.1 数据库状态接口，约24k转换测试、标准272子集、隔离/去SQLite约束明确。模型分数作者自报，不能等同完整SQL/并发行为或通用工程成功率。 再进入条件：独立跨 harness 复跑、测试覆盖/污染审计。
  reconsider_after: 2026-12-08

- id: torchneuron-native-beta
  reason: 11-08 PyTorch列表无相关新公开正文；旧Beta已报，未确认独立动态形状或精度覆盖增量。 既有判断：Archive容量轮换；既有结论：10-21 核验代码、示例和安装已公开，torch2.14/torch-neuronx2.14.*需配套；旧同名包是XLA路径。静态shape/连续tensor限制、float64降为float32、TorchAO未交付需明确。 再进入条件：独立构建/正确性/性能复现与动态形状或数值支持改变。
  reconsider_after: 2026-12-08

- id: mamba2-cutile-20261019
  reason: 11-08 对应cuTile与TileGym release已轻检，未确认针对旧Mamba2前向条目的独立训练或反向新证据。 既有判断：Archive容量轮换；既有结论：10-19 技术文，10-21 正文恢复可读并补报；三kernel、布局/TensorMemory/自动调优和TileGym测试入口，B300前向1.14～1.82倍为作者自测，无反向/整训练收益。 再进入条件：独立复跑、反向实现与完整训练benchmark。
  reconsider_after: 2026-12-08

- id: humming-20261021
  reason: 11-08 vLLM归档定位原Humming文章，本期ABI迁移不构成其量化质量补证；维持既有再入选条件。 既有判断：Archive容量轮换；既有结论：10-21完整技术发布；此前已存在。量化表示、三类配置与JIT可审查；8H20端到端14%～43%包含BF16→FP8激活变化，不能全归因内核；autotune仍计划。 再进入条件：独立同精度与质量复跑、autotune交付或重要硬件支持变化。
  reconsider_after: 2026-12-08

- id: asplos26-isamore / https://github.com/isamore-group/ISAMORE
  reason: 11-25复评：作者ISAMORE当前仓库正文可得，仅资产/投入优先级复评；完整ISA语义、强baseline/成本及独立验证仍未完成，不因ASPLOS奖项自动精选。 既有结论/复入条件：11-19增量复评：原作者clean分支页面可得；真实egraph/综合路径存在但完整语义、面积延迟强baseline与外部实现核验未完成。仅增量/优先级复评，不把Best奖或readme再次出现当通过。 既有结论：11-04恢复官方仓metadata→默认clean分支完整README，Rust nightly、egraph anti-unification、JLM/profiler/XLS及面积-延迟选择链路可得，M1。main分支404不当代码缺失；作者性能/复用数不是本日新增，PDF直链工具不支持octet-stream，完整强baseline/综合约束和语义边界深核尚未闭合，不凭Best推荐。
  reconsider_after: 2026-11-29
- id: asplos26-lifetime-aware / https://arxiv.org/abs/2509.08193
  reason: 11-15增量/优先级复评：arXiv仍v2（04-10），寿命/碳模型及替代LCA的旧假设保持；本轮仅版本增量，未取得实系统完整生命周期收益。 既有判断：11-01核arXiv仍04-10v2，推进寿命/算法/架构与碳模型；晶片实样与完整系统LCA/真实减废收益分开。正文承认柔性传感器等缺LCA、使用替代估计并扫描有效率，不能把大规模CO2预测当部署实绩；当前系统学习直接价值较低，保留官方Best身份但未升级。
  reconsider_after: 2026-11-29
- id: asplos26-pf-llm / https://fact-lab.hkust.edu.hk/publications/conference-paper/2025/xu-2025-pf-llm/3779212.3790202.pdf
  reason: 11-25复评：作者PF-LLM PDF本轮可得，与11-23同URL资产逐字节相同；这不是一次新全文/core审计。保留prefetch/质量与强baseline缺口，不把下载成功当深评。 既有结论/复入条件：11-19增量复评：作者PF-LLM PDF完整下载可得，原静态汇编hint与loader/JIT适配、SPEC训练留出和policyaccuracy/IPC不同口径保留；本轮未完整逐版diff/独立模拟或核心复跑，短批次继续。 既有结论：11-04作者15页PDF补核：static x86汇编生成hint、PC/ASLR/JIT适配边界，Qwen2.5-Coder两epoch/8H20训练、SPEC06训练与SPEC17/ChampSim留出；95%policy准确率与9.8%IPC不能混同。loader/IR适配仍未来，完整作者训练/模拟artifact和独立强baseline复跑未定位，不凭Best推荐。
  reconsider_after: 2026-11-29
- id: asplos26-vcxlgen / https://dse.in.tum.de/wp-content/uploads/2026/03/vcxlgen_asplos_preprint.pdf
  reason: 11-25复评：作者vCXLgen PDF本轮可得，与11-23同URL资产逐字节相同；仿真/生成系统与真实CXL平台证据继续分开，完整强baseline及核心审计待。 既有结论/复入条件：11-19增量复评：作者vCXLgen PDF完整下载可得，组合验证与gem5性能/真实CXL硬件分开，baseline OOM不当完成运行对照；本轮未全核新版本差异/完整artifact，保留原边界。 既有结论：11-04作者20页PDF补核：排除compile内存缩减92%/98%，包含compile为86%/>96%；原大模型baseline1.8TB OOM，不能当完成运行的精确比例。公开README/tree与Murphi/Rumur、gem5资产M1，模型验证不等物理CXL正确。仓60/100GB与PDF近2TB预算仍需实际配置核；无独立硬件/复跑新增，不凭Best推荐。
  reconsider_after: 2026-11-29
- id: 2610.31479
  reason: 11-19增量复评：原作者abs当前v1（Thu, 22 Oct 2026 16:04:40 UTC (2,021 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-22v1，HTML404后官方PDF恢复36页；补核megakernel只一模型一芯片、KV pruning缺task-quality，Metal grid同步/驻留保证与15微秒dispatch对78微秒fixed-grid开销为限定平台观察，非不可能定理；4090只部分机制对照，缺完整作者资产/多请求服务与独立复跑，继续观察。
  reconsider_after: 2026-11-26
- id: kimi-k31pro-weights-deadline
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：11-06已确认官方K3.1Pro模型卡/自定义LICENSE与11-04vLLM实现，公开权重及93层/DSA/KDA细节可查；此前401不证明延期。权重创建时间不作首次公开日期，M1；已归并今日Kimi精选，后续只看独立真实负载与正式支持变化。
  reconsider_after: 2026-11-27
- id: claude-cowork-enterprise-20261023
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：从当前Claude实际链接补取unified-claude-enterprise，不以猜测路径404断言不可得；治理/部署产品能力与独立技术验证分开，当前不优先。 既有结论/复入条件：官方企业上线正文已核；管控/网络/凭据与效率模式有说明，但现阶段无用户企业接入需求或足够独立测量，未另报。
  reconsider_after: 2026-12-25
- id: microduck-sim-agents-20261023
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：旧MicroDuck模拟机器人内容未补齐作者核心/迁移验证，不用本日ToyBlocks/Cosmos替代原项目证据，继续观察。 既有结论/复入条件：官方仿真教程可读，资产生成/环境与步态训练工作流，缺独立及sim-to-real证据；相对当前系统学习优先级低，未入选。
  reconsider_after: 2026-12-25

- id: flint-vllm-20261021
  reason: 11-09 PR62938已于10-22 UTC合并，PyPI 0.33正式且release notes列Flint。猜测的单文件路径404，未核完整目标wheel和数值，维持后续版本验证。 既有判断：Archive容量轮换；已报结论：10-21专用镜像可用，模型PR仍Open；单Blackwell TP1小batch，NVFP4 GGUF实际W4A16/BF16KV；作者固定tree测试267passed1skip，非独立与非逐位数值验证。 再进入条件：主线合并/稳定release、独立数值或多租户成本复跑。
  reconsider_after: 2026-12-09
- id: asplos26-linear-layouts / 2505.23819
  reason: 11-13增量/优先级复评：当前作者abs最新v5；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29推进v5方法/实验：F2线性映射、右逆转换/warp shuffle/shared-bank优化；论文Triton-Linear对照旧layout编译器，不能当今天3.9相对3.8加速。官方2026 HM保留，未独立重跑artifact/完整强基线审计，不据奖强推。
  reconsider_after: 2026-11-27
- id: asplos26-mscclpp / 2504.09014
  reason: 11-13增量/优先级复评：当前作者abs最新v4；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29推进v4 artifact附录，primitive/DSL/collective三层；功能至少2GPU、论文数值8+数据中心GPU与互联/RDMA，nccl-tests/rccl-tests路径明确。采用仍需独立核验，未实测内存模型/生产收益，保留2026 HM而非Best。
  reconsider_after: 2026-11-27
- id: asplos25-cxlfork / 10.1145/3676641.3715988
  reason: 11-25复评：现有状态仅DOI，未恢复本轮作者CXLfork新正文，不能把旧ACM403等同无资产；11-19已恢复作者PDF线索继续有效，下一批沿作者链接做一致性/基线审读。 既有结论/复入条件：11-19增量复评：作者tianyin.github.io/pub/cxlfork.pdf当前17页资产可得（1149410bytes），完整核心/一致性与强baseline深评尚未完成；原共享CXL+OS重定位方法不据下载或作者2.26x/87%升级，短期继续。 既有结论：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核官方2025 Best与DOI；ACM原文403，定向检索未获得可核验作者全文/资产，不把访问失败写成不存在。硬件模拟、基线/一致性仍未深核，不报旧文为新论文。
  reconsider_after: 2026-11-28
- id: asplos25-smoothe / https://github.com/cornell-zhang/SmoothE
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30推进作者15页PDF优化/采样/结果、原artifact与优化主仓。论文采样只保证完整性，无环依赖目标约束；非线性cost部分为合成MLP，不能当真实运行时证明。原文15min ILP表与新仓60s e-boost自测为不同版本，未混比；>90天缺重大新证据/独立复跑，不凭Best补栏目。
  reconsider_after: 2026-11-27

- id: specter-v2-20261020 / https://arxiv.org/abs/2511.14102
  reason: 11-25复评：原abs仍2026-10-22v3，首次2025-11-18；single-request平均1.50x/最高1.88x保持原口径，无新增批量artifact独立验证。仅版本增量复评，不将v2项目标题混同论文版本。 既有结论/复入条件：11-18增量/投入复评：原abs仍10-22v3；未取得新增独立性能/批量artifact，不重复已报batch1结论。逐版全文差异尚未完成，明确只是版本/优先级复评，转一周续核。 保留既有结论：初版2025-11-18，v2于2026-10-20修订并有artifact；draft路由预测+FP16目标验证，单请求相对SpecMoEOff均值1.50x/最高1.88x为作者A100测量。公开包batch1，与论文额外batch实验分开；依赖锁定/资产哈希/状态边界可审查。 再进入条件：独立A100与其他硬件复现、批量artifact交付或长上下文质量审计。
  reconsider_after: 2026-12-02
- id: minerva-telemetry-20261026
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 10-27已报B/中；10-26新文与相关性配置/MCP/1.0.1说明已核；MissionControl2.5说明为限量beta，MCP认证只读不等全平台认证，backend默认未认证与租户隔离限定类型。无独立收益或核心代码，M0；有交付/独立故障验证再评。
  reconsider_after: 2026-11-26
- id: anthropic-s1-20261026
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 10-26官方S1申报正文已核，属公司融资/上市流程，无当前技术学习增量，不入选。
  reconsider_after: 2026-11-26
- id: asplos26-redfuser / 2603.10026
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1；HTML初始可得、后续方法展开失败，作者alibaba/redfuser入口已访问，不把失败当无代码；融合变换/强编译器同预算与端到端收益仍待补，保留HM而非Best。
  reconsider_after: 2026-11-27
- id: asplos26-m2xfp / 2601.19213
  reason: 11-13增量/优先级复评：当前作者abs最新v2；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍01-28v2，推进硬件映射/metadata量化，并恢复作者SJTU-ReArch-Group/M2XFP_ASPLOS26资产入口。README明确仅伪量化精度评估，含mxq/脚本及固定vLLM0.7依赖；代码存在不证明硬件1.91x加速或实硅，强基线与独立硬件验证仍待。
  reconsider_after: 2026-11-27
- id: asplos26-superoffload / 2509.21271
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1，推进GH200/Grace72核与NVLink-C2C、内存/优化器卸载方法；平台内高带宽条件不外推普通PCIe机器，完整公开资产与同成本强基线/独立结果仍待，不因HM推荐。
  reconsider_after: 2026-11-27
- id: 2610.32919 / SemantEq
  reason: 11-19增量复评：原作者abs当前v1（Fri, 23 Oct 2026 17:20:12 UTC (309 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-23v1，当前作者README/tree及论文role/relevance/antecedent replay复核；Lean4.30rc1、Mathlib、20s与约9GB资源条件保留。M1资产，有限数据0误收不等普遍可靠，未有独立标签裁决/污染与预算审计新增。
  reconsider_after: 2026-11-26
- id: 2610.32881 / NgramRL
  reason: 11-19增量复评：原作者abs当前v1（Fri, 23 Oct 2026 16:47:29 UTC (1,751 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-23v1，HTML补核有界per-prompt cache、CPU:GPU比例、prefetch fanout与fallback；1.38x相对同步实现非整个RL端到端收益。未核到完整作者核心及跨负载独立复跑，保留观察。
  reconsider_after: 2026-11-26
- id: 2610.32951 / Rounding-Location Alignment
  reason: 11-19增量复评：原作者abs当前v1（Fri, 23 Oct 2026 17:45:03 UTC (1,307 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-23v1，HTML仍不可得，官方PDF方法/训练范围补核；FP32 RoPE对齐结果限定作者Qwen模型，0.90–2.04%是训练计算额外开销非整RL成本。核心/多seed大规模独立验证待，不绕既有位一致主路径。
  reconsider_after: 2026-11-26

- id: nemotron-35-retriever-20261021
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-21技术文；8B Embed卡标10-20、Parse标10-17。冻结语言部分保留对应BF16文本嵌入；新视觉能力、重排与结构解析各有独立成本。NVFP4需Blackwell/vLLM，量化不可沿用相同向量假设；Agent token减少不等于总GPU成本下降。Parse单遍72.74/16.1页秒、三遍75.20/10.5为不同H100配置。权重OpenMDW1.1。 再进入条件：独立任务召回—全链成本评估、量化索引兼容验证或重要后端更新。
  reconsider_after: 2026-11-26
- id: torchneuron-profiling-20261021
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-21教程正文有可审查示例；PrivateUse1+Neuron trace对齐框架/运行时/硬件，循环内同步避免空设备计时。BF16[4,512]单active iteration中朴素/融合/compile设备时间2355/403/376us，不能当整模型或生产尾延迟。外链examples本次不可访问，不据此声称独立复跑。 再进入条件：后续设备级分析或独立多负载复跑。
  reconsider_after: 2026-11-26
- id: deepinfer-20261020
  reason: 11-19增量复评：官方DeepInfer README当前全读，retained suffix140、NVIDIA限定batch-invariant/deterministic与SM100/Ascend950仍明确；完整KV服务、VE/PD和跨DP负载均衡仍不含，未新增独立复跑。知乎列表本次浏览器要求登录，不能据此称无新技术正文。 既有结论：10-20官方X发布串与中文知乎部署正文已核，10-23补报；真实核心/离线/eval/sweep可读，完整KV存储、VE/PD服务及跨DP负载均衡未包含。README retained suffix为140；平台SM100/Ascend950，确定性功能有NVIDIA限制，未独立复跑。 再进入条件：完整服务组件开放、跨硬件独立复跑或正确性/缓存契约重大变化。
  reconsider_after: 2026-11-26
- id: torchtitan-update-20261021
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-21总结、10-23补报；TitanRL共享模型/内核及生成契约可检查，并非今天首次交付；FlexShard布局与Muon/量化的关系有代码。作者规模数据非独立，blog与FlexShard README优化器测量口径不同，未合并为统一加速。 再进入条件：独立一致性/规模复跑、稳定API或新并行/后端正式交付。
  reconsider_after: 2026-11-26
- id: pytorch-arm-asr-20261026
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 10-28已报B/中，ET1.3.1 Pixel11同模型单线程24.9s录音1120mschunk，SME2 on/off处理速度2.12/1.61x；host WER与chunk收集等待分开，单次tracing非广泛独立验证。完整adapter/设备复跑资产待核。
  reconsider_after: 2026-11-26
- id: ling-spark-three-optimizations-20261027
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 11-04官方原技术文可完整读取，仍10-27三优化：Humming、FP8LMhead、NEXTN须共享module，合成decode与完整GSM8K口径不同。未核全部cookbook核心/独立质量与总成本新增，不重复旧已报B/中。
  reconsider_after: 2026-11-26
- id: qwen-audio-31-flash-and-tripo-20261027
  reason: 11-18增量/投入复评：百炼当前中文新模型列表相关10-27上架记录未出现新的可核质量/端到端延迟证据；当前不采用音频/3D服务，功能列表不足精选，低频观察。 保留既有结论：11-04百炼固定新模型入口仍Ling10-29→Audio/Tripo10-27→旧范围，未见相关质量/延迟/方法新证据；仅上架与功能列表不足改变当前工程决策，转低频观察。
  reconsider_after: 2026-12-02
- id: nvidia-local-personas-20261027
  reason: 11-18增量/投入复评：原官方教程再次可得；persona按source_uuid划分、frozen prompts与base/tuned比较仍是方案，不是独立地域事实保持/泛化实证；无当前部署需求，保留不入选。 保留既有结论：11-04官方原教程完整可读，既有behavior contract/frozen holdout/LoRA流程未获新的独立保持/泛化证据；不把人口画像当事实知识注入或旧教程当新发布，当前优先级低，低频观察。
  reconsider_after: 2026-12-02
- id: allenai-novelty-bench-20261027
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 11-04HF作者Ai2正文完整读取，community作者与HF团队发布分开；prior-work novelty裁决仍受检索、judge/措辞变化和总成本影响。未核完整核心与独立标签一致性新增，不仅榜单或日期推荐。
  reconsider_after: 2026-11-26
- id: 2610.35868 / DecisionRAG
  reason: 11-19增量复评：原作者abs当前v1（Mon, 26 Oct 2026 17:59:44 UTC (3,006 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-26v1，HTML方法补核多候选hierarchy decision与查询成本边界；PageIndex引用链接不是本工作完整核心。层级构建总成本/强baseline及完整作者资产与独立复跑仍待，继续观察。
  reconsider_after: 2026-11-26
- id: 2610.35866 / Auto-Research Arena
  reason: 11-19增量复评：原作者abs当前v2（Tue, 27 Oct 2026 05:13:13 UTC (1,237 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04纠正版本：官方现v2（10-27），不是先前v1。恢复metadata确认默认master，README含九任务、engine/API/固定reference及预算；v2正文可读，既有M1保留。需区分discovery与冻结heldoutBPB、admissibility以及总搜索成本，未运行或确认独立agent复跑，不因恢复分支重报旧成绩。
  reconsider_after: 2026-11-26
- id: 2610.35767 / RCAtlas
  reason: 11-19增量复评：原作者abs当前v1（Mon, 26 Oct 2026 17:12:02 UTC (303 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04仍10-26v1，HTML方法补核90案例/8数据集、5agent与3简单harness及模型effort；仅参考项目链接不能当自身完整case/verifier资产。预算可比、污染/SLO与独立标签仍未闭合，观察。
  reconsider_after: 2026-11-26
- id: asplos26-rowarmor / https://github.com/scalable-arch/RowArmor
  reason: 11-25复评：当前RowArmor作者README再次可得，security/reliability/performance资产与模拟边界保留；未完成实DRAM攻击/全威胁模型审计，不凭奖项升级。 既有结论/复入条件：11-15增量/优先级复评：作者README当前三组security/reliability/performance入口可得，MonteCarlo与模拟不当DRAM实物攻击验证；完整威胁/强缓解基线仍待。 既有判断：11-08 当前作者README复核三类实验入口，reliability故障注入、performance模拟分别对待。完整威胁模型和硬件复现待核。 既有判断：11-01作者artifact三组security/reliability/performance与原始依赖/实验入口增量复核；可靠性为MonteCarlo故障注入，性能为模拟，不能当实DRAM攻击/硬件复现。完整威胁模型/强缓解baseline与安全验证仍未深核，不凭官方HM升级。
  reconsider_after: 2026-11-29
- id: asplos26-pact / https://github.com/MoatLab/PACT
  reason: 11-25复评：当前PACT作者README再次可得，patched Linux/PACT与Tierce、NUMA模拟CXL和两节点缺口继续分开；未执行root/硬件或新核心深审。 既有结论/复入条件：11-15增量/优先级复评：当前作者README仍明确patched Linux、PACT/Tierce、平台条件与两节点harness边界；本轮未运行root/硬件或完成CXL真实性深核，保持观察。 既有判断：11-08 当前作者README复核补丁Linux、两种运行模式与机器矩阵。单节点资产不能覆盖原两节点对照，未运行依赖。 既有判断：11-01当前仓实际共用patched Linux6.3、PAC/MLP与两种模式PACT/Tierce；慢NUMA仿CXL、PEBS/uncore/CAT及平台表有前提。单节点交付明确不含论文Redis-YCSB两节点harness，不能当论文旧5.15全量复跑；未独立运行/root改动，继续观察。
  reconsider_after: 2026-11-29

- id: flydsl-pytorch-20261021
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-21技术文、10-23补报；显式layout/copy/MFMA+MLIR，Inductor候选测速、eager条件分派、AOTriton三条接入。MI355X kernel稳态数字排除编译调优，非统一模型收益；03-tiledMma核心例已核，未GPU复跑。 再进入条件：独立模型质量/端到端成本复跑、支持架构或正式版本条件变化。
  reconsider_after: 2026-11-26
- id: dgx-spark-eight-20261022
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-22技术文；ROCEnante需交换机any-to-any，八节点Qwen3.8-27B NVFP4/C1/8192→256约4.43倍作者自测，不套用环网/其他模型；助手后续集群支持仍计划项。 再进入条件：独立拓扑复跑、集群工具实际交付或通信正确性/回退变化。
  reconsider_after: 2026-11-26
- id: counterpoint-2601.01265
  reason: 11-19增量复评：原作者abs当前v3（Thu, 26 Feb 2026 22:04:31 UTC (341 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：Archive容量轮换；既有结论：论文01-03/v3 02-26；官方Best事实已核，公告精确日未标；Haswell模型约束与相关计数置信区域、工作负载/微基准消融可读；Zenodo18017051 05-06公开165.8MB数据模型脚本。公开wrapper及子模块配置可见，子仓抓取失败；未本机运行。 再进入条件：现代架构/多核扩展、独立复现或资产安装路径交付变化。
  reconsider_after: 2026-11-26
- id: minimax-m31-flash
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：API10-19已报；10-23vLLM新技术文与官方模型卡下载/draft资产触发重报，权重开放精确日未标不猜。428B/23B、1M、MSA/QAT/DSpark；MSA核心/tests/benchmark已核，AgentX含输入输出且合成接受长度，不是独立业务TPS。 再进入条件：独立同口径质量/吞吐、稳定框架合入、权重许可或部署revision变化。
  reconsider_after: 2026-11-26
- id: asplos26-canon / https://pranavdangi.com/papers/ASPLOS26.pdf
  reason: 11-25复评：作者Canon PDF本轮可得，文件可得性不代表FSM语义/公平强baseline与面积功耗已完成新深评；保留原方法与缺口。 既有结论/复入条件：11-18增量/投入复评：作者19页PDF与11-15逐字节相同；Canon FSM/数据驱动执行的既有方法判断保留。仅增量与优先级复评，面积功耗/强baseline/核心审计未完成；后续一周批次继续，不标深评完成。 保留既有结论：11-06恢复作者19页PDF可解析，确认Canon的可编程FSM与数据驱动动态执行；只完成首段增量核，强baseline/仿真器与面积/功耗深评未完成，不凭Best升级。
  reconsider_after: 2026-11-29
- id: asplos26-spoq2 / https://www.cs.columbia.edu/~nieh/pubs/asplos2026_spoq2.pdf
  reason: 11-25复评：作者Spoq2 PDF本轮可得，仍需transition不变量假设/COI/指针抽象及artifact整体核验；本次优先级复评不当独立证明复跑。 既有结论/复入条件：11-18增量/投入复评：作者17页PDF与11-15逐字节相同；transition不变量/COI/pointer abstraction已有可读正文，但安全性质假设和Zenodo artifact全审计仍待。HM不等Best，不把文件不变视作新验证；一周批次继续。 保留既有结论：11-06恢复作者17页PDF可解析，Spoq2把安全性质归到transition不变量、路径级COI和pointer abstraction减SMT复杂度；只完成方法首段增量核，性质/假设/完整核心与独立证明复跑待，不凭Best升级。
  reconsider_after: 2026-11-29
- id: asplos26-graphiti / https://github.com/VCA-EPFL/graphiti
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29官方HM与作者Lean4/core/benchmarks/CLI初筛，有M1；--fast为未验证改写，不能把可运行快速路径等同证明覆盖。完整论文语义/综合对照与独立build待。
  reconsider_after: 2026-11-27
- id: hf-cli-hub-20261026
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 10-29核HF团队官方文，Xet共享缓存/prune、Jobs retry、Buckets直传及datasets5.1兼容有真实增量；宣称agent99–100%未提高准确率。当前无工具迁移需求，B中未入选，后续具体采用再评。
  reconsider_after: 2026-11-26
- id: anthropic-drug-dev-20261027
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 10-29核官方六合作组原文：Generate/BigHat等湿实验案例，但任务对照、Claude因果贡献和全资产尚未深核，临床效果不可推出；当前系统学习优先级低，不据10倍受体表达等单值强推。
  reconsider_after: 2026-11-26
- id: claude-legal-financial-roi-20261027-28
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 10-29三篇官方新文已候选评估：法律artifacts/顾问connectors是垂直工作流；GCP gateway cap为per-user继承并非group共享池，429/OTel教程有细节但当前无GCP采用需求。未确认新的系统方法/可比性能，不入选。
  reconsider_after: 2026-11-26
- id: nvidia-transcribe-granary2-20261028
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 11-07：猜测HF Transcribe文章地址404，不能据此说官方材料不存在；后续应从作者实际列表定位Granary2/Transcribe卡与recipe，不重复错误路径。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-29定向核NVIDIA作者HF正文，40语ASR/31翻译/13说话人、最长1h与8说话人，量化仍coming soon；leaderboard独立性、数据/微调脚本完整性尚未核齐，当前个人语音学习价值不够优先，观察。
  reconsider_after: 2026-11-26
- id: nvidia-rtx-spark-games-20261027
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 10-29核官方神经渲染/游戏角色文章，演示与平台宣传尚不能建立用户当前系统学习的独立增量/公平负载收益，不入选。
  reconsider_after: 2026-11-26
- id: 2610.37657 / Heads of Security
  reason: 11-13增量/优先级复评：当前作者abs最新v2；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-09 仍v2，HTML可读。适应攻击与可信/非可信头门控分开，未确认全部资产或外部攻防复跑。 既有判断：11-06官方abs纠正为v2（10-30 UTC），注意力head gating的trusted/untrusted分离与两模型适应攻击框架可读；未完成v1→v2差异、作者完整资产与独立攻击深评，不能宣告安全保证，继续观察。
  reconsider_after: 2026-11-27
- id: 2610.37461 / Concordat
  reason: 11-13增量/优先级复评：当前作者abs最新v2；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-09 仍v2，仓库README可得，结构化工作流与违规调用拦截可读。待核参数级确认、外部工具副作用和完整测试。 既有判断：11-06官方abs纠正为v2（10-30 UTC），当前HTML确认按会话有限状态限制工具且非法调用先于副作用拒绝；tool参数/自然语言确认与外部接口逃逸仍待深核，未完成完整核心及独立验证，不升级。
  reconsider_after: 2026-11-27
- id: 2610.37645 / Multi-State Linear Attention
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02仍10-27v1，推进Merlin均值+二阶矩独立softmax门控、16K/256段、GDN1.3B50B预训练后2B+60M续训；不是无训练替换。状态随段数增长，64对512段长内存约8倍，未定位可核完整作者核心/真实serving成本，继续观察。
  reconsider_after: 2026-11-27

- id: habitat-part-ii-20261023
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：Archive容量轮换；既有结论：10-23内部工程复盘；热key/分区RU/隔离与重连控制面故障、CDC缓存/Rust组合读p50 120→10ms，不归因单因素；下一代RocksDBCloud/Raft仍开发中。 再进入条件：源码或可复现负载、尾延迟/故障恢复定量新证据。
  reconsider_after: 2026-11-27
- id: kvikio-gds-path-20261022
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：Archive容量轮换；既有结论：10-22教程补报；KvikIO/cuFile两层路径选择，用nvfs/posix计数区分加速与staging；H100/CUDA13.3/cuFile1.18特定拓扑；调度piece不是DMA transfer size。未本机GPU运行。 再进入条件：版本/平台支持或独立存储吞吐验证变化。
  reconsider_after: 2026-11-27
- id: torchneuron-model-support-20261023
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：Archive容量轮换；既有结论：10-23 HF官方：公开脚本/版本/内存/错误/NEFF cache；最多4Trn2设备16cores、32token，多核流畅度judge不等于CPU数值对齐或吞吐/长上下文验证。 再进入条件：长输出正确性、完整任务质量或服务吞吐资产。
  reconsider_after: 2026-11-27
- id: thinkingbox-training-20261022
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：Archive容量轮换；既有结论：10-22联合技术文章；终态reward/187任务离线筛选/24H100参考栈与VeRL补丁公开；原187任务私有。作者pass@1 51.70→60.78、20/20任务38→107但pass@20下降；非生产零故障或完整独立复现。 再进入条件：训练池开放、独立507×20复跑及总训练/仿真成本披露。
  reconsider_after: 2026-11-27
- id: aliyun-ling31flash-20261029
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：阿里云新模型页最新仍Ling3.1Flash10-29，旧上架不当本日新发布；未取得独立同质量速度成本或作者完整权重/recipe新证据。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核官方中文10-29上架，560B-A25B/1M/文本思考模型；只有服务描述不足支持速度/质量比较，未确认权重与复现资产，不据参数上架推荐。
  reconsider_after: 2026-12-25
- id: granite-switch-411-20261029
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。11-07：恢复官方IBM HF Switch4.1.1原文：旧base不重算、ASR与Decision adapter更新；模块化交付值得观察，完整SDK/独立公平速度质量仍未核齐，旧10-29不重报。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核IBM作者HF文，ASR/Decision adapter补丁与base不重训为明确增量；非HF团队文章不混作者身份。完整同预算校准/延迟与独立结果未核，当前无采用需求不入选。
  reconsider_after: 2026-11-28
- id: hf-protostar-20261029
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 11-08 Space与猜测的config路径本轮401，未完成实际排名或评分状态复核，保留原已知版本和待核范围。 既有判断：11-04从官方blog推进实际Space仓README/config/content：训练数据截止2018-12-31，预测2019–25的210城市×7年×4指标5880行；禁用事后天气/含答案预训练模型作预测输入。公开dataset提交固定commit，规则要求code/data但Space只检查forecast/README；注册/提交需登录。config开始11-02、截止11-10ET且LEADERBOARD_OPEN=False，README部分限额滞后与config不一致，不能当完整上线评分或AI增益证据。继续核模板checker/数据card与独立结果。
  reconsider_after: 2026-11-26
- id: hf-anyspeech-anydecision-20261029
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。11-07：恢复作者AnySpeechRecognizer/AnyDecisionModel正文，CoreML/说话人分离与概率校准入口可读；作者文章并非HF Team发布，未完成Apple设备核心/独立校准验证，观察。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核Mattt原文，Swift统一Speech/CoreML与typed decision概率、校准及多后端入口；原有Apple主路径默认保留。当前无Swift应用采用任务，独立ASR/decision校准成本未深核，暂不入选。
  reconsider_after: 2026-11-28
- id: claude-enterprise-smart-reports-20261028
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：10-30核新官方文：共享group月预算与member限额双扣、先耗尽者停止，与此前GCP per-user继承cap不同；reports/surveys为企业治理产品。无当前Enterprise部署需求，未据ROI引语推荐。
  reconsider_after: 2026-11-27
- id: industry-partnerships-20261028-29
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：10-30核Anthropic AIforScience20机构、IDCQuanta、OpenAI ServiceNow合作及future-ready firms文章。MHS仅研究预览线索，合作/credits/ROI与宏观判断未建立当前个人系统学习的可复现技术增量，不入选。
  reconsider_after: 2026-11-27
- id: 2610.37230 / TAO
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-03仍10-27v1，推进26页HTML方法/附录：CPU工具返回readiness和GPU admission、lexicographic snapshot规划、缓存credit；natural-live与InferenceX固定trace分开。回放32/64workers下cache-aware TTFT更低，不能只取最大收益；history预测接近oracle是特定配置。引用他人仓库不等作者完整TAO核心，未核完整复现资产，M0继续0–7天观察。
  reconsider_after: 2026-11-27
- id: 2610.22507 / RealCLI
  reason: 11-19增量复评：原作者abs当前v1（Thu, 15 Oct 2026 18:03:13 UTC (1,243 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-03仍10-15v1，HTML补双mode、脚本用户与ledger、6/10小时及600turn预算；GLM5.3模拟非真人。作者RealCLI-Benchmark-v1.0当前README明确Dataset Coming Soon，仅入口不等可复现完整基准；37.6联合分不外推真实协作。继续待核心/数据及oracle与同预算审查。
  reconsider_after: 2026-11-26

- id: trt-global-tuner-20261023
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。Archive容量轮换；既有结论：10-25补报10-23两篇说明；外层route搜索保留builder主路径，accuracy-aware需显式参考/阈值；trtexec源码有Linux/特性条件，路线非位确定，保留engine。官方速度非独立。 再进入条件：跨硬件独立对照、准确率/构建成本与API集成落地。
  reconsider_after: 2026-11-28
- id: glm53-pcp-dcp-20261023
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。Archive容量轮换；既有结论：10-25补报；PCP计算分工+DCP常驻KV分片，临时allgather与通信开销仍在；16H200自测/合成MTP口径，gist与测量commit不同，非独立质量复跑。 再进入条件：版本对齐、真实接受率/任务质量、独立相同硬件测量。
  reconsider_after: 2026-11-28
- id: openai-training-containment-20261023
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。Archive容量轮换；既有结论：10-25补报；分层威胁模型与假设host失陷测试可学，定向提示红队不是自主攻击率；停训为09-20至10-01历史披露。Kata链接02-19公告只确认container到guest，不冒充host逃逸或本次新CVE。 再进入条件：新的公开修复/独立审计与部署边界。
  reconsider_after: 2026-11-28
- id: asplos25-xui / https://cseweb.ucsd.edu/~tullsen/asplos_xui.pdf
  reason: 11-25复评：作者XUI PDF本轮可得；gem5模拟中断/safepoint与现有CPU硬件交付分开，完整公平baseline/artifact尚未深评。 既有结论/复入条件：11-18增量/投入复评：作者PDF与11-15逐字节相同；gem5中断/硬件safepoints方案未变，不推断现有Intel交付。完整公平基线与artifact审计未完成，仅做优先级复评，一周批次继续。 保留既有结论：11-06作者PDF直链web超时；错误UTF8解码不作正文，未完成XUI全评。保留ASPLOS25官方奖项信号和原待证，次日恢复资产/方法/强baseline。
  reconsider_after: 2026-11-29
- id: asplos25-hhoudini / https://cwfletcher.github.io/content/research/2025.asplos.hhoudini.paper.pdf
  reason: 11-25复评：作者H-Houdini PDF本轮可得，与11-23同URL资产逐字节相同；VeloCT核心、强baseline预算与LFS完整性仍待，不据文件不变称验证完成。 既有结论/复入条件：11-18增量/投入复评：作者16页PDF与11-15逐字节相同；层级增量SMT/组合不变量已有方法材料，VeloCT核心、强baseline预算与LFS完整性仍待。未完成深评，不凭奖项入选；先安排本候选11-22续核，其他批次错开。 保留既有结论：11-06恢复作者16页PDF首段，H-Houdini通过层级增量SMT检查组合不变量，VeloCT针对硬件安全；Rocket/BOOM数字为作者限定任务，不当任意验证通用加速。完整artifact/基线预算与性质边界深核未完。
  reconsider_after: 2026-11-28
- id: asplos25-metasapiens / https://horizon-lab.org/pubs/asplos25.pdf
  reason: 11-25复评：作者MetaSapiens PDF本轮可得；pruning/foveation主观用户质量与模拟硬件能耗收益分开，完整研究/基线与核心仍待。 既有结论/复入条件：11-18增量/投入复评：作者14页PDF与11-15逐字节相同；pruning/foveation用户质量与模拟硬件收益继续分开；完整公平基线/主观研究和面积能耗审计尚未完成，不把下载成功写成深评通过，一周批次继续。 保留既有结论：11-06恢复作者14页PDF首段，MetaSapiens结合剪枝、foveation及专用加速器；主观质量/user study与模拟硬件收益分开，未完成核心、全质量/面积能耗及公平baseline深核，不凭奖项升级。
  reconsider_after: 2026-11-29
- id: asplos25-orion / 2311.03470
  reason: 11-13增量/优先级复评：当前作者abs最新v3；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31官方2025Best对照原2023论文摘要与baahl-nyu/orion作者core入口，PyTorch到CKKS的packing/bootstrapping/scale；完整复跑与安全/精度/成本基线待深核，不当2025新论文或私有LLM通用结论。
  reconsider_after: 2026-11-27
- id: 2610.40292 / DolphinRouting
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31摘要初筛，10-29首发；PD集群按prompt/cache-adjusted输入/输出信息聚类，离线binary policy、在线查表。需核输出长度信息可得性、强Dynamo基线/同SLO/配置迁移与核心资产，作者P90收益先观察。
  reconsider_after: 2026-11-27
- id: 2610.39562 / Raincheck
  reason: 11-20增量复评：作者abs再次确认v2（11-03UTC）withdrawn，不因可得旧缓存或v1正文恢复推荐；保持撤稿低频状态，只有作者正式重发及新证据才复入。 既有结论：11-06发现官方abs v2（11-03UTC）已withdrawn，作者注明等待公司披露和发表审批；缓存HTML仍v1不能覆盖撤稿状态。不据此推断技术错误；停止作为有效新推荐，仅重新发布/审批完成或明确新证据时复入。
  reconsider_after: 2026-12-20
- id: 2610.40589 / Collaborative AI agents quantum spins
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31摘要初筛，10-29首发；实验漂移后拒绝初始结论、修订协议但不放宽验收，作者GitHub链接可见未核core。多研究/物理实验控制与完整轨迹、人工干预成本待核，先观察。
  reconsider_after: 2026-11-27
- id: 2610.40637 / world2vec
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31摘要初筛，10-29首发；无reward的latent dynamics、像素控制与71 attractors系统辨识，项目链接可见。参数量优势非训练/控制总成本，机制可辨识性、强world-model基线和核心资产待深核，先观察。
  reconsider_after: 2026-11-27
- id: 2610.29927 / Benchmark empirical measure over difficulty
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31发现HF10-30上榜而arXiv首发10-21；摘要中的难度经验测度/覆盖与BenchFill有评测价值，完整基线、重写是否改变分布及作者核心未深核，不按榜单日算新论文。
  reconsider_after: 2026-11-27
- id: 2610.37161 / WorkFactory
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v3] Mon, 9 Nov 2026 02:52:15 UTC (848 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-16增量/优先级复评：官方abs仍11-09 v3；此前text-only、SFT与未来RL边界不变。本轮版本增量，未完成逐版全文/独立oracle审计，不重复精选。 既有判断：11-13增量/优先级复评：版本确认为v3（11-09），取全文核限制：当前text-only、GLM5.3教师/SFT路线，RL属未来；作者可执行验收不等独立oracle审计，成本/跨域独立验证待。 既有结论：11-09 仍v2，作者仓库README可读，workflow graph和修复仍以SFT公开证据为限，未确认视觉或独立oracle验证。 既有判断：11-06官方abs最新v2（11-03UTC），当前HTML补核semantic workflow graph与execution repair；teacher只接受text，未验证视觉专业任务，当前训练研究为SFT而非已交付RL。版本差异/完整资产与独立oracle审计待，继续观察。
  reconsider_after: 2026-11-30
- id: nvidia-nemoclaw-blueprints-20261030
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-07：旧NeMoClaw blueprint与本期DSX独立组件分别处理；当前未取得改变其复用/授权/总成本判断的新证据，保留低频观察。 既有结论/复入条件：10-31原技术正文及NemoClaw/DeepAgents/quickstart入口复核，主要是现有harness、Nemotron、Relay/OpenShell的受控组合，不是新执行引擎。10x成本口径未核齐同任务预算，当前无部署需求不入选。
  reconsider_after: 2026-12-25
- id: openai-training-preferences-20261030
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。10-31官方正文明确aim to implement coming months，网站训练偏好信号属计划；现有crawler控制保留，不能报已生效新默认或正式RFC。等待实际实施及协议交付。
  reconsider_after: 2026-11-28
- id: openai-community-safety-20261030
  reason: 10-31官方正文核：首份报告计划2027年初覆盖2026下半年；自动结束聊天/暂停账户等部分能力仍working on，不混已实施限制。当前无独立误判/效果技术材料，不入选。
  reconsider_after: 2027-01-15
- id: linux-stable-731-7214-20261030
  reason: 11-25复评：当前kernel.org入口已扫，stable/RC/EOL分开；主页不能闭合旧7.2.6等完整changelog历史范围，未据版本号判断无重要改动或建议本机升级。 既有结论/复入条件：11-07：kernel.org当前7.4-rc1/7.3.1/7.2.15等与旧7.2.6范围未闭合；稳定/RC/EOL分开，不能仅凭首页推进历史cursor。 既有结论/复入条件：11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：11-03官方kernel.org可读，新主线7.4-rc1日期11-01，stable7.3.1与7.2.15EOL保留；公告lore查询可得范围未闭合完整changelog/旧7.2.6范围，不推进source，不凭版本号判无重要改动或要求本机升级。
  reconsider_after: 2026-12-02

- id: kimi-k31pro-20261024
  reason: 11-08 当前Kimi官方列表无可确认的新条目，vLLM归档仍列已报11-04 Day-0支持。开放资产与独立同harness结果分别追踪。 既有判断：Archive容量轮换；既有结论：10-25已报；中文Code10-23、Blog索引10-24，服务可用/完整权重11-04前计划分开。1M/两速度档及CNY价格已核，混合harness与预算不能排统一榜；两官方页默认effort描述不一致未认定。 再进入条件：11-04前完整权重/架构、独立同harness任务成本与速度证据。
  reconsider_after: 2026-12-08
- id: claude-duet-security-20261023
  reason: 11-08 Claude文章列表未发现旧Duet安全说明的可确认实质更新。完整历史范围仍未闭合。 既有判断：Archive容量轮换；既有结论：10-25报新增安全技术说明；意图/外发检查、凭据proxy、浏览器VM和记忆断连区别；预览分类器误判与完整外部测试报告缺口未消除。 再进入条件：公开评测或外部审计、新边界变化。
  reconsider_after: 2026-12-08
- id: rasbt-reasoning-course-20261024
  reason: 11-08 当前Raschka列表与前次一致，保留课程条目，未新增对教学实现的验证。 既有判断：Archive容量轮换；既有结论：10-25简报；10-24新增视频课程，不当新算法或新仓库；ch03评估/parser与ch06代码目录已核，教学GRPO不代表生产方案。 再进入条件：教学代码重大变化或独立学习复现。
  reconsider_after: 2026-12-08
- id: deepseek-vllm-pd-wide-ep-20261023
  reason: 11-08 vLLM归档仍列已报10-23原文，未确认该实验的独立同配置复跑。ABI更新另处理。 既有判断：Archive容量轮换；既有结论：10-23原文10-26补报；DeepInfer prefill硬件/DEP/replay/输入不同且图读数，非公平引擎加速；GPU/serving分层测量、最慢rank与KV接入突发可学。61339已合并，62009/61725仍Open且nightly叠补丁；组合修复不单因归因，未本机复跑。 再进入条件：稳定版映射、独立同配置质量/吞吐、EPLB或admission正确性变化。
  reconsider_after: 2026-12-08
- id: mission-control-k8s-recovery-20261026
  reason: 11-08 NVIDIA新DSX和Reshard分别归档，旧Mission Control恢复链路未获得独立MTTR或checkpoint正确性补证。 既有判断：Archive容量轮换；既有结论：10-26技术解读，release notes更新10-23；保留K8s调度主路径，job recovery与hardware隔离诊断并行。明确Runai/KAI+Kubeflow PyTorch与NVRx另装，VR NVL72本版不支持Runai/ARE；未核核心源码/独立MTTR或checkpoint状态正确性。 再进入条件：公开恢复核心/故障注入、独立正确性与MTTR对照、平台或框架正式支持变化。
  reconsider_after: 2026-12-08
- id: gpt61-terra-20261026
  reason: 11-08 OpenAI Product有限列表仍见10-26 Terra，未确认同预算GUI评测或计价新证据。 既有判断：Archive容量轮换；既有结论：官方ALE中medium较5.6Terra+15pp/~1/3任务成本与3x速度仅该基准；标准API1/.05/5美元，>272K整请求加价；图像输入/Responses工具已公开，未独立复测。 再进入条件：独立固定预算GUI/代码任务对照、失败恢复/提示注入与API计价实质变化。
  reconsider_after: 2026-12-08
- id: asplos25-tally / 2410.07381
  reason: 11-19增量复评：原作者abs当前v3（Fri, 28 Feb 2025 23:55:18 UTC (650 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-01官方Artifact事实、作者摘要与tally-project/tally入口初筛；非侵入GPU并发性能隔离有当前系统价值，尚未深核抢占/调度安全、强baseline与artifact完整复跑，不能凭奖作独立验证。
  reconsider_after: 2026-11-26
- id: asplos25-velosiraptor / 2608.07966
  reason: 11-19增量复评：原作者abs当前v1（Sat, 8 Aug 2026 07:01:59 UTC (150 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-01官方2025Artifact及原作者摘要初筛；声明式内存映射/OS环境到低层代码合成，arXiv2026是后补，论文已ASPLOS25发表。信任模型、规格覆盖与完整资产尚待，奖项不证明全部OS隔离性质。
  reconsider_after: 2026-11-26
- id: asplos25-podattention / 2410.18038
  reason: 11-19增量复评：原作者abs当前v2（Sun, 16 Feb 2025 18:09:25 UTC (7,357 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-01官方2025Artifact及作者摘要初筛；prefill/decode同SM资源协同的GPU attention核值得读，平均28%/最高59%仅作者算子对照。端到端请求/SLO、当前框架和独立资产复跑待核，不当2026新论文。
  reconsider_after: 2026-11-26
- id: 2610.40541 / Prefill-based decoding length limits
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-01 arXiv10-29v1摘要初筛；将decode随机性与预测器误差分离，固定模型/数据/采样评估，作者代码链接可见未核core。正态/仿射方差适用条件、调度真实SLO与对照待核，先观察。
  reconsider_after: 2026-11-27
- id: 2610.40655 / LM Data Attribution CATT
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-01 arXiv10-29v1摘要初筛；合成虚构事实控制冗余等因子，帮助区分归因失败原因。作者资产/合成到真实语料迁移及独立方法对照未深核，不当覆盖真实污染问题，先观察。
  reconsider_after: 2026-11-27
- id: nvidia-edge-cli-20261030
  reason: 11-15增量/优先级复评：按既有已核材料复评投入优先级，当前低于本期精选；本轮未补齐新增原始资产或完整实现/强baseline，不标技术深评完成，原结论与复入条件继续保留。 既有判断：11-08 EdgeLLM正式release轻检与旧教程分开，仍未确认可改变Spark部署决策的新证据。 既有判断：11-01核原站10-30教程，EdgeLLM0.11.1/trtedge与Lightning/DSpark为此前版本能力的具体Spark64GB演示；依赖TensorRT10.16.1.11/CUDA13，不当新runtime或跨嵌入式性能证明。无当前部署需求，暂不另报。
  reconsider_after: 2026-11-29
- id: nvidia-monsterhouse-20261030
  reason: 11-15增量/优先级复评：按既有已核材料复评投入优先级，当前低于本期精选；本轮未补齐新增原始资产或完整实现/强baseline，不标技术深评完成，原结论与复入条件继续保留。 既有判断：11-01作者HF Enterprise万圣节演示，RSS UTC10-30T17:57；NemotronVoiceAgent/ASR/Bolt/TTS/Audio2Face组合与角色LoRA，不自动HF团队Tier1或新模型首发。当前无投影/语音角色工程需求，不凭演示替代完整延迟/质量评估。
  reconsider_after: 2026-11-29
- id: nvidia-gpunetio-storage-backfill
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-01原文初筛并列待核：10-06 GPUNetIO统一GDA-KI（https://developer.nvidia.com/blog/doca-gpunetio-gda-ki-unified-gpu-networking/）、09-30 cuObject/SCADA（https://developer.nvidia.com/blog/expanding-ai-storage-access-with-nvidia-cuobject-and-the-nvidia-scada-server-sdk/）。CPU控制面与GPU数据面有技术增量，具体核心/硬件支持与独立成本未深核，不把RDMA等同全链零CPU。
  reconsider_after: 2026-11-27
- id: nvidia-cuopt-mpdlp-20261007
  reason: 11-15增量/优先级复评：原MPDLP技术文入口可得；容量规模与同容差收敛/精度及强baseline不互替，本轮未新增独立全成本验证；当前无LP部署任务。 既有判断：11-08 原NVIDIA正文可得，求解器规模与同精度/收敛条件需配对；独立benchmark未补齐。 既有判断：11-01原文初筛，https://developer.nvidia.com/blog/scaling-decision-optimization-to-100-million-variables-and-beyond-with-mpdlp-in-nvidia-cuopt/；多GPU LP分布与内存容量有价值，但同容差/精度/强baseline和核心复跑未核齐，当前无LP求解采用任务，不据10x宣传入选。
  reconsider_after: 2026-11-29
- id: nvidia-cpp-ort-samples-20261001
  reason: 11-15增量/优先级复评：原C++ ORT/TensorRT RTX样例文章可得；导出与C++会话、可选EP分开，缺独立跨EP数值/成本，本轮不新增推荐。 既有判断：11-08 原NVIDIA正文可得，C++接口与TensorRT RTX可选后端的能力分别看，暂无新独立跨EP验证。 既有判断：11-01原文初筛，https://developer.nvidia.com/blog/build-local-ai-apps-with-c-and-nvidia-tensorrt-rtx-samples/；Python导出与C++ORT会话主路径、可选厂商加速分离。当前无本地应用接入任务，样例全量/跨EP正确性未深核，不因C++相关性升质量。
  reconsider_after: 2026-11-29
- id: nvidia-nvcre-nodewright-backfill
  reason: 11-15增量/优先级复评：旧NVCRE/NodeWright原始入口增量可得；真实workload检查不等所有集群可用性证明，节点变更/回滚独立生产证据仍待。 既有判断：11-08 NVCRE与NodeWright两篇原文可得；昨日DSX覆盖新控制链路，旧独立收益和回滚缺口保留。 既有判断：11-01补漏原文初筛：09-23 NVCRE cluster readiness与NodeWright节点配置。前者真实workload诊断、后者node生命周期皆有工程潜力，尚未闭合控制器故障/rollback或生产收益证据，当前无实集群采用需求。https://developer.nvidia.com/blog/validate-gpu-cluster-readiness-before-ai-workloads-land/ ; https://developer.nvidia.com/blog/manage-kubernetes-node-fleets-with-nodewright/
  reconsider_after: 2026-11-29
- id: nvidia-bluefield-security-and-skills-backfill
  reason: 11-15增量/优先级复评：按既有已核材料复评投入优先级，当前低于本期精选；本轮未补齐新增原始资产或完整实现/强baseline，不标技术深评完成，原结论与复入条件继续保留。 既有判断：11-01原文初筛09-28/10-21 OpenShell介绍/Reference、Sentry及10-01DOCA AgentSkills；OpenShell通用部分归并已报项目，额外BlueField/in-silicon参考边界及四开发场景不能作纯软件独立安全保证。尚缺当前硬件采用条件与完整独立对抗证据，暂不另报。
  reconsider_after: 2026-11-29
- id: nvidia-vertical-demos-backfill-20260923-20261021
  reason: 11-15增量/优先级复评：按既有已核材料复评投入优先级，当前低于本期精选；本轮未补齐新增原始资产或完整实现/强baseline，不标技术深评完成，原结论与复入条件继续保留。 既有判断：11-01旧范围原文初筛：WordPress IDs122705 NVReasonCT、122860生物MoE、122986沙特ASR、123017 VSS3.3、123110 HSTU、123177机器人装配、123195数字孪生验证、123309 SparkUDF、123330 cuPhoton、123426 KDD analytics、123534 SimReady、123865 RTXSpark、123879 factory twin、123892 DSXPOD。垂直演示/作者单场景结果尚未建立用户当前采用价值及独立强对照，未当全资产深评；模型/Relay已有事件去重。可从原固定博客公开wp/v2/posts/<id>恢复原URL。
  reconsider_after: 2026-11-29
- id: tierce-author-repo-20261101
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-01在PACT作者仓发现第二模式Tierce，作者标SOSP2026并共用Linux6.3；本次仅核README模式/前提，未核官方会议身份、首次日期/奖项或独立多租户结果，不称获奖论文。https://github.com/MoatLab/PACT
  reconsider_after: 2026-11-27
- id: openai-fair-use-20261030
  reason: 11-16增量/优先级复评：OpenAI原10-30全文经web恢复，内容仍为版权立场与amicus引语，不是新模型/API技术交付；不作法律结论或技术精选。 既有判断：11-01核官方10-30正文为版权立场与政策论述，未确认新的模型/API/实现交付，不作为当前技术学习条目。https://openai.com/index/fair-use-benefits-everyone/
  reconsider_after: 2026-12-16

- id: genie4-20261027
  reason: 11-09 去重核对既有Genie 4条目，10-27发布与预览交付已记录，未确认独立机器人迁移或可用API。 既有判断：Archive容量轮换；既有结论：原生音画与Gemini循环引导；可信测试者research preview，长期物体/空间/物理一致性仍漂移，无独立定量模拟/机器人迁移验证。 再进入条件：公开可用接口、长程可验证状态/物理一致性与真实策略收益。
  reconsider_after: 2026-12-09
- id: oss-verify-20261022
  reason: 11-09 OpenAI当前有限分类未补到新证明交付，原公开覆盖和语义边界保留。 既有判断：Archive容量轮换；既有结论：10-22原文补报；官方123库239入口与公开26库61入口区分；Rocq9.2、LPS核心/证明/构建公开，静态单线程RISC-V及有限输入，未本机复跑。语义/定理/补丁行为为信任边界。 再进入条件：独立构建审计、公开证明覆盖扩展、x86/Arm/线程语义或补丁保真验证。
  reconsider_after: 2026-12-09
- id: 2610.40578 / VeriCUA
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02发现，arXiv10-29v1非本日新批次；摘要动态GUI/code补证与rubric，Work in progress。真实oracle/状态污染、探索总成本与作者核心待核，先观察。
  reconsider_after: 2026-11-27
- id: 2610.40444 / Prefix Executability
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02发现arXiv10-29v1，PEC/FED/TER与任务终态分开有价值；仅作者称NeurIPS26 accepted非获奖。完整协议/资产/公平预算与中间失败恢复审计待，摘要观察。
  reconsider_after: 2026-11-27
- id: 2610.35671 / DeepSeek safety evaluation
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02定向发现10-26v1的87页外部安全报告，仅摘要初筛34bench/5内部套件；原始过程轨迹、评价标准/污染及独立性仍需全文核验，不能把安全结果当原KV压缩/成本复现。
  reconsider_after: 2026-11-27
- id: nanbeige43-33b / https://huggingface.co/Nanbeige/Nanbeige4.3-33B
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02 Hub定向初筛作者卡，33B/512K/Apache权重与多harness配置可见，preserve_thinking影响agent评测；3B蒸馏仍未来。首次日期/完整资产及同预算独立质量—成本待核，不按trending/updated当今天首发，不仅分数推荐。
  reconsider_after: 2026-11-27
- id: unlimited-ocr2 / https://huggingface.co/baidu/Unlimited-OCR-2
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02 Hub定向初筛原作者卡与SR-SWA/有限reference、多页接口；SGLang推荐路径要定制0.5.20.dev13 wheel而非自动生成generic vLLM示例。最初06月原项目与新2区分，独立百页质量/全链显存及具体版本日期/核心待核，当前无OCR部署任务，先观察。
  reconsider_after: 2026-11-27

- id: openai-science-20261026
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：079/378范围与comparator公开，规范编码复杂度界和手稿更强界区分；未构建/核axioms或独立语义审查，物理材料未公开；不宣告ETH等学界确认。 再进入条件：独立构建与命题/axiom审计、合作组公开结论或实质修正。
  reconsider_after: 2026-11-26
- id: triton-390-20261028
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-28 02:56 BJT正式版；block pointer删除、ordered atomic CTA barrier及dtype/平台破坏变化已报，3.9融合仍on而3.10预告off；未本地GPU迁移/并发复跑。 再进入条件：独立迁移/正确性回归、版本修复或真实服务性能新证据。
  reconsider_after: 2026-11-26
- id: grid-protectors-20261102
  reason: 11-17增量/投入复评：原OpenAI 11-02全文恢复，Georgia协议可削减上限1000MW、校园尚未运行，仍缺响应时间/持续时长与实际测量。纠正此前规模未明确的粗略待证，不将协议容量当在线交付，不入选。 既有判断：官方11-02正文已读，未来campus与utilities安排可削减负载/电池等，具体规模/响应时延与生效条件仍待。基础设施合作事实可信，但当前缺学习/工程决策的具体技术增量，不入选；https://openai.com/index/grid-protectors-program/。
  reconsider_after: 2026-12-01
- id: planassist-20261031
  reason: 11-17增量/投入复评：原DeepMind 10-31正文复核，3council试点/平均58%与70%以上草稿无修改仍是作者口径，扩12家/12月beta不是已完成独立质量评测；缺样本与失败成本，维持原判断。 既有判断：11-03cursor补读官方10-31正文：三council试点平均评估时间减58%及70%以上草稿无修改为作者口径，扩12共15、12个月beta；无样本规模/对照质量与失败成本，非审批自动化。未闭合DeepMind整源历史，不推进cursor；https://deepmind.google/blog/speeding-up-planning-decisions-with-ai/。
  reconsider_after: 2026-12-01
- id: 2610.42147 / Latent Sparse Attention
  reason: 11-13增量/优先级复评：当前作者abs最新v2；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-09 仍v2，HTML与层级索引方法可读。构建与更新开销、全训练成本、独立超长文质量仍待。 既有判断：11-06官方abs最新v2（11-03UTC），当前HTML的学习层级聚类/索引与D-LSA/N-LSA、PaperTrail可查；不把kernel/索引节省当全训练收益。逐版差异、索引总成本、完整核心和独立超长文质量待。
  reconsider_after: 2026-11-27
- id: 2610.42148 / Flide
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-03实际列表→abs初筛，原10-30v1；摘要ForkAttention分支状态复用与GDN、exact arithmetic等价不等浮点逐位保证；9.5倍baseline配置与核心/状态隔离/端到端成本待深读，0–7天观察。
  reconsider_after: 2026-11-27
- id: 2610.42112 / ZHA
  reason: 11-13增量/优先级复评：当前作者abs最新v2；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-09 仍v2，HTML可读。保留树摘要路由与端到端系统收益的区别。 既有判断：11-06官方abs最新v2（11-02UTC），树状key摘要/层级路由方法HTML可读；亚二次复杂度不等真实长文服务领先，构建/更新总开销、完整核心和独立质量复跑待。
  reconsider_after: 2026-11-27
- id: 2610.41359 / LEAP
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-03实际列表→abs初筛，原10-30v1；prefill hidden线性readout+CPU异步RLS在线长度排序适应；已完成请求监督的偏差、饥饿/SLO、漂移与总成本和完整核心待核，摘要最大数字不强推。
  reconsider_after: 2026-11-27

- id: cuda134-gpu-fractioning-20261027
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-27原文；scheduler放置与operator/NRI/driver执行分开，request/limit按设备、time-slicing和SM-sharing错误域不同；r615/CUDA13.4前置且非默认驱动。KAI0.18为09-23旧release，非今日新版本。未实机超限/邻居隔离。 再进入条件：可复现超额分配/故障/延迟测试，驱动支持/版本约束变化或独立安全保证。
  reconsider_after: 2026-11-26
- id: lfm3-20261027
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-27模型与10-28正式llama0.8合并；三混合1.73B/256K、LFM Open License、量化/微调资产可核。1GB权重不等256K进程内存，模型卡不建议复杂编程Agent；作者Q4_0单请求速度未独立。 再进入条件：同版本运行时/质量约束的独立端侧/并发复跑，工具或专用化实际收益。
  reconsider_after: 2026-11-26
- id: softmax-fix-2610.31642
  reason: 11-25复评：原abs仍10-29v3，collapse/cancellation及toy/蒸馏结论维持；未核新增主线loss合入、独立多rank/LLM训练收益，非新完整深评。 既有结论/复入条件：11-18增量/投入复评：原abs仍10-29v3；未核新主线loss采用或独立多rank/LLM训练证据，不重复旧toy与单rank替身结果。逐版全文diff尚未完成，保持独立验证边界，一周续核。 保留既有结论：10-22首次/10-27BJT v2；文内JAX实现区分collapse与cancellation，toy grokking/蒸馏不能外推LLM。Megatron issue8476外部单rank替身最小复现仅局部M2，PyTorch201986功能请求不等已合入；本地仅stdlib标量float32舍入示例。 再进入条件：loss实现合入、独立多rank/大词表复现、吞吐开销与LLM训练收益。
  reconsider_after: 2026-12-02
- id: mistral-large4-weights-20261029
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-06 API预览、10-29权重/工程交付；49B核心与52B含IO统计分开，1M标称与recipe仅验256k分开。vLLM需专用镜像、DCP容量非速度免费增益、DSpark不可简单相乘。许可MaaS条件保留；作者性能未独立复跑。 再进入条件：同镜像/负载独立成本与质量复跑、框架正式合入、上下文验证或许可/权重实质revision。
  reconsider_after: 2026-11-26
- id: openai-misalignment-monitoring-20261029
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：分层异步监控与当前API覆盖已报；METR7-8月历史红队不证明当前版本仍有相同缺陷或修复已复验。Responses持久上下文的阻断、其他Responses webhook-only与ChatCompletions未覆盖区分；异步停止不回滚工具动作。M2仅外部历史反馈。 再进入条件：当前版本独立覆盖/修复复验、API阻断契约或可靠性实测变化。
  reconsider_after: 2026-11-26
- id: pytorch-215-20261028
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 Archive容量轮换；既有结论：10-28正式版补报；nccl默认重写/eager/单device、legacy仅一版；FSDP2 None默认跟grad_dtype使常见归约字节翻倍；DCP新metadata不能由2.14读且无旧格式开关。作者十步parity非长时/网络故障独立验证，未本机GPU升级。 再进入条件：真实多节点恢复/精度/通信性能独立对照、兼容修复或默认语义新变化。
  reconsider_after: 2026-11-26
- id: 2611.03634 / WebHarbor
  reason: 11-19增量复评：原作者abs当前v1（Mon, 2 Nov 2026 18:57:36 UTC (10,987 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04 arXiv实际列表→abs初筛，153Docker重建网站/3518任务的可重置环境；不能外推真实Web动态/视觉忠实/人工oracle，完整核心与强baseline待深核，0–7天观察。
  reconsider_after: 2026-11-26
- id: 2611.03577 / Sonar-MoE
  reason: 11-19增量复评：原作者abs当前v2（Thu, 5 Nov 2026 12:37:43 UTC (299 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04实际列表→abs初筛，optimizer-in-backward与expert batching内存/step改善为作者配置；不clip时bitidentical不能外推global norm clipping语义，梯度累积/DP/全资产与独立复跑待，0–7天观察。
  reconsider_after: 2026-11-26
- id: 2611.03344 / FLAMIA
  reason: 11-19增量复评：原作者abs当前v1（Mon, 2 Nov 2026 16:00:12 UTC (63 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04实际列表与HFpapers→abs初筛，Blackwell microscaling注意力的scale因果泄漏与前后向一致性问题有价值；kernel速度不当全训练速度，完整核心/长训练质量/公平baseline待，0–7天观察。
  reconsider_after: 2026-11-26
- id: 2611.03575 / VeriHarm-Bench
  reason: 11-19增量复评：原作者abs当前v1（Mon, 2 Nov 2026 18:27:55 UTC (197 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-04实际列表→abs初筛，task success与unintended side effects分开、programmatic oracle；oracle覆盖/误报、预算和完整资产待核，0–7天观察。
  reconsider_after: 2026-11-26
- id: ibm-palette-20261103
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 11-03HF企业作者community原文完整读取：20B LoRA designer/coder+几何checkrepair，131deck配对harness+3.5分、三域均值59.7对60.8；plan另用frontier、baseline取论文，非同预算独立比较。geometry改善不保证事实无损，未核可复现训练/模型/核心交付，当前优先级较低，非HF团队Tier1。
  reconsider_after: 2026-11-26
- id: pytorch-ray-accelerator-sig-20261102
  reason: 11-18增量/投入复评：原11-02全文恢复，development/CI、hardware-aware调度和transport三路线仍为SIG目标；RDT既有能力与新增计划分开，无当前新增可核交付/强对照，低频观察。 保留既有结论：11-04原11-02官方正文完整读，三路线developmentCI/hardwareawareness/transport；vendor-neutral接口/拓扑与RDT恢复有学习线索，但主要roadmap而非新已交付加速，不把成立SIG当性能/成熟度提升，暂不入选。
  reconsider_after: 2026-12-02
- id: pytorch-kvcache-meetup-recap-20261103
  reason: 11-18增量/投入复评：原11-03复盘全文恢复，09-30活动、CXL/Maru与RNGD调度/LMCache既有路线仍有线索；没有新独立性能或完整核心核验，不将复盘当新突破，低频观察。 保留既有结论：11-03新复盘对应09-30活动，官方全文可读；Furiosa12,370token单请求3测的92vs900ms与LMCacheMP Mode为限定/既有工作，未核原slides/core或独立实测，不据活动发布日宣告新突破，暂缓。
  reconsider_after: 2026-12-02
- id: openai-security-sprint-bounty-20261102
  reason: 11-18增量/投入复评：两篇11-02原文web恢复，Cathedral sprint/bugbounty奖励与激励可核，未新增足以改变当前技术实现判断的机制与实验；不把奖励或访问补贴当个人Codex额度公告，低频观察。 保留既有结论：11-04两篇11-02官方Security正文已读；安全sprint伙伴与bounty范围/奖励可核，但不含足以改变当前学习/实现判断的机制与评测，不强推。https://openai.com/index/preparing-our-next-security-sprint-to-harden-openai/；https://openai.com/index/rewarding-defenders-with-bigger-bug-bounties/。
  reconsider_after: 2026-12-02
- id: openai-lifeval-20261102
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：11-09 官方LifeVal公告及arXiv v1，现阶段仍按WTP价值代理评估。完整任务资产和独立打分待核。 既有判断：11-06从实际arXiv列表恢复LifeVal论文2611.06687v1与HTML，原图片文章不再是唯一证据；3800人美国英文WTP调查/148类别为价值代理非真实经济产出，QC/个性化rubric可查；web cache非冻结、过去对话成功可能另处取得答案，完整资产/独立评分待，0–7天观察。
  reconsider_after: 2026-11-27

- id: nvidia-pet-tensorcore-fp32-20261029
  reason: 11-20增量复评：低频投入优先级复评，当前NVIDIA新文与source窗口未提供该旧算法的新独立数值/整MD成本验证；未重新深核全部原core，既有BF16x9/TF32x3与FP32IO非bitexact边界保留。 既有结论：BF16x9特定Blackwell与TF32x3案例；GEMM2.2–2.5x和整MD步1.7x区分，FP32IO不等逐位一致。导数、平滑性/NVE测试只支持被测物理体系，非通用LLM稳定性或独立复现；CUTLASS例27可读。 再进入条件：独立数值/长轨迹验证、底层实现支持与完整应用成本新证据。
  reconsider_after: 2026-12-04

- id: nvidia-gds-diag-20261030
  reason: 11-20增量复评：低频投入优先级复评，当前未补新的实机GDS平台/判定语义证据；原CLI/skill、runtime视图优先和exit0非全通过边界保留，非本次重新完整GPU验证。 既有结论：CLI/Agent skill分工、host/container早停与JSON实际steps、运行时gdscheck视图优先+文件补缺+环境覆盖、显式config隔离已静态核源码。特定替代直连可豁免部分FAIL但保留WARN，exit0非所有模式通过或性能证明。作者mock/容器报告资产非本机或独立GPU验证。 再进入条件：平台/判定语义、完整实机配置矩阵或独立路径/性能验证新证据。
  reconsider_after: 2026-12-04

- id: openai-model-spec-20261029
  reason: 11-20增量复评：本次sandbox实现与规范分开核：ModelSpec目标不等现有权重全部达标，未重新逐条核全规范修订；旧结论保留，不重复全文。 既有结论：10-29规范新增/明确上下文、监督与副作用指导；已读快照相关条款，可转化成长期任务验收条件。公开规范是目标，现有模型未完全体现，不能当所有线上权重/权限机制已更新。 再进入条件：实际模型训练/部署交付、行为测评或公开规范实质修订。
  reconsider_after: 2026-12-04

- id: codex-0166-20261030
  reason: 11-20增量复评：当前正式0.170和0.172alpha分开，旧0.166权限恢复/usage修正不重复发布；本次新sandbox文章/源码另精选，未改当前模型、权限或安装版本。 既有结论：官方API核北京时间10-30正式版；PR57227恢复所有权明确的权限快照/显式覆盖，57839持久化reasoning用量包含标志避免resume/fork双计。作者回归测试可读，未本机复跑，不推断当前桌面版本/模型设置。 再进入条件：权限/恢复正确性新修复、独立长会话测试或版本映射证据。
  reconsider_after: 2026-12-04

- id: flux3-image-klein-20261015
  reason: 11-20增量复评：低频投入优先级复评，没有新核独立多参考/布局与全链成本，5.6B仅Transformer、外部encoder/expander成本及gated许可保留，不把旧案例当新交付。 既有结论：10-15材料本期补报；5.6B仅图像Transformer，Qwen3VL4B编码器及9B提示扩写另算。16步蒸馏/50步Base与CFG区分，边框非硬mask，模型权重Kommunity/gated条件与代码Apache不同。H100三次预热后1.93/3.87s为作者pipeline测量，未确认包含扩写全链或独立布局/质量比较。 再进入条件：独立同预算多参考/布局质量、量化全链成本或模型/许可/框架实质变化。
  reconsider_after: 2026-12-04

- id: cuda-green-contexts-20261006
  reason: 11-20增量复评：低频投入优先级复评，未补全跨硬件/bulk吞吐独立数据，Driver12.4/Runtime13.1和非完整内存/带宽隔离原边界保留，不据新DAQ文混为同优化。 既有结论：10-06旧文补报；Driver12.4/Runtime13.1并非今天新增。显式context/stream绑定SM+workqueue，保留device级cudaSetDevice；资源寿命跟device非context，非完整安全/带宽隔离。148SM作者8/140划分event计时7us对140us只特定kernel，需同时计bulk吞吐，未独立跑GPU。 再进入条件：独立关键延迟/后台吞吐、资源/版本契约或跨硬件适用变化。
  reconsider_after: 2026-12-04

- id: 2611.06841 / ServerBench
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-09 仍v1，HTML恢复。状态重放与延迟门槛需按任务核验，待补完整执行验收及公平预算。 既有判断：11-06实际arXiv→abs，11模型/3部署/22of33系统verified；latency-qualified token value/GPU cost和stateful replay值得观察，作者4.87x不是通用生产收益。完整harness/verifier隔离、强baseline/总试验成本待，0–7天。
  reconsider_after: 2026-11-27

- id: 2611.06858 / CompressionBench
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v2] Mon, 9 Nov 2026 23:05:30 UTC (497 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-16增量/优先级复评：官方abs仍11-09 v2；29/36通过、按任务挑最低PPL与单agent平均不同，生成质量/峰值显存及强同预算全验证待。本轮版本增量，不升级。 既有判断：11-13增量/优先级复评：版本确认为v2（11-09 UTC23:05），取全文核压缩搜索与生成质量验收；likelihood与generation测试、resident与peak memory分开，完整逐版差异/强同预算独立复跑待，不当天按HF推荐直接精选。 既有结论：11-09 仍v1，HTML恢复。报告所选最佳提交，与固定单agent下的平均表现口径不同，继续查资产。 既有判断：11-06实际arXiv→abs，29/36提交通过，PPL优化与generation能力验证分开；挑每任务最好agent非单agent平均，存储/时间预算、全核心与独立验证待，0–7天。
  reconsider_after: 2026-11-30

- id: 2611.06828 / Systolic Linear Attention
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-09 仍v1，HTML恢复，MaxText、Tokamax为相关上游。未确认完整作者复现实验与等预算模型质量。 既有判断：11-06实际LG→abs，TPU256tile分组decay与fusedsolve，1.6–2.5xlayer/11–24%训练为作者指定配置；exact inversion另口径，完整核心/等预算质量与独立复跑待，0–7天。
  reconsider_after: 2026-11-27

- id: 2611.06147 / SafeStart
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-09 仍v1，HTML恢复。保留前缀全专家与拒答保持边界，服务开销和适应攻击待核。 既有判断：11-06实际AI→abs，expert reduction的refusal损失与MMLU分开，prefill+前8token全专家保留大部offline加速；9模型仅3显著、889heldout2/3非劣边界保留，完整核心/在线SLO和适应攻击待，0–7天。
  reconsider_after: 2026-11-27

- id: 2611.05926 / Split-KV
  reason: 11-13增量/优先级复评：当前作者abs最新v1；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-09 仍v1，HTML恢复，出现作者verl入口。待核核心路径、稀疏drafter之外泛化和公平CP基线。 既有判断：11-06实际AI→abs，diffusiondrafter训练Q远小于KV、query-sized通信与LPT，64CP效率为作者；不是所有attention/context parallelism通用优势，正文/核心和强baseline待，0–7天。
  reconsider_after: 2026-11-27

- id: hf-phonon-integration-20261105
  reason: 11-13增量/优先级复评：原始页面可得；本轮仅增量核验版本/入口及既有复入条件，未完成新的全核心、强baseline或独立复跑审计。依据既有材料暂不提高评级，优先级低于本期精选，原结论和具体缺口继续保留。 既有结论：11-05作者/HF技术文完整读：两周前已开放模型，本次复盘ptts多后端与Transformers5.21实现；31mApache/40mNC区分，decoder-only音频tokenizer+预制voice，TTFA榜非所有质量领先。完整核心/设备能耗、中文覆盖与独立自然度待；当前utility中，暂缓。https://huggingface.co/blog/phonon-tts
  reconsider_after: 2026-11-27

- id: allenai-statebench-20261103
  reason: 11-16增量/优先级复评：Ai2原11-03文当前可读；四类state更新与matched形式任务结论保持，独立自然长文泛化缺口未补，低频观察。 既有判断：11-09 Ai2原文可得，状态编辑类型仍应分别报告。独立复跑和符号/自然任务迁移待核。 既有判断：11-06RSS补漏Ai2作者全文，immutable/reassign/selfupdate/reference四层，matched形式与训练/推理长度区分。direct训练小模型泛化不等pretrained自然任务能力；固定变量与算术precision边界，完整代码/独立实验待。https://huggingface.co/blog/allenai/statebench
  reconsider_after: 2026-11-30

- id: dharma-field-extractor-20261104
  reason: 11-16增量/优先级复评：作者HF 11-04文入口可得，训练集/独立多域质量成本仍未闭合；页面夹带样式/脚本片段仅当不可信文本，不执行、渲染或引用为指令，不新增推荐。 既有判断：11-09 作者HF正文可得，LoRA+OCR证据可读。内部训练集、文档分布及独立质量成本仍不完整。 既有判断：作者正文读到训练/评测范围，43,384例LoRA+OCR基座、schema/null为作者声明；未完成核心/不可得内部训练集与独立多域质量成本验证，不凭自报超过frontier推荐。https://huggingface.co/blog/Dharma-AI/dharma-field-extractor
  reconsider_after: 2026-11-30

- id: cwe-bench-v2-20261103
  reason: 11-16增量/优先级复评：原11-03文核100public/91CWE与需联系获取heldout、gated数据的区别；程序oracle并不证明完备，当前缺完整任务公平预算深核，不升级。 既有判断：11-09 原HF文章可得，公开集、登录条款与联系获取的heldout分开，未独立核程序oracle覆盖。 既有判断：11-06RSS补漏作者全文：100public91CWE、deterministic程序oracle经人工+LLM面板检查，gated条款/登录非匿名数据全可得；heldout联系获取，程序性不证明oracle完备，完整任务深核/独立公平预算待。https://huggingface.co/blog/cwe-bench
  reconsider_after: 2026-11-30

- id: nvidia-auto-ontology-20261106
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-16增量/优先级复评：当前NVIDIA原仓README可读，NL-to-SQL、ontology和独立auto-ontology-eval不同入口；未完成SQL验证/权限核心和强BIRD对照，按既有证据维持候选。 既有判断：11-09 仓库README可得，ontology/MCP和独立SQL评估资产分开，当前仍缺完整验证和权限检查证据。 既有判断：11-06Trending→官方README：元数据ontology/MCP与SQLeval另仓、NIM+PGV/认证可读，Apache2但当前不接外部贡献；README承诺certification不当已核正确性保证，完整SQL验证/权限核心与独立BIRD强基线待，不按星数推荐。https://github.com/NVIDIA/auto-ontology
  reconsider_after: 2026-11-30

- id: vercel-agent-desktop-20261106
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-16增量/优先级复评：当前作者仓README可读，OSAX窗口/ref与歧义错误路径仍有入口；本轮未完整审计动态UI/跨平台核心或独立错误率，不安装替代既有CUA。 既有判断：11-09 作者README与CLI工作流可得，OSAX引用失效与歧义处理可读。未独立核动态UI及平台覆盖。 既有判断：11-06Trending→官方README：OSAX tree/CLI+C库、snapshot限定ref与STALE/AMBIGUOUS，非自带模型；源码/平台覆盖和独立动态UI错误率未深核，现有CUA不替换或安装。https://github.com/vercel-labs/agent-desktop
  reconsider_after: 2026-11-30

- id: openai-misc-news-20261103-05
  reason: 11-20增量复评：当前OpenAI新chip设计另形成B/high实体分析，旧Pierre/GovCloud等不重报；BenchCADinternal非API仍保留，未对旧合作做全新验证。 既有结论：11-06官方原文核Pierre待监管收购、GovCloud既有模型渠道、社区infra政策与物理工程案例；后者制造公差仍需人审、BenchCAD新internal模型非API开放。未具备本期精选所需方法/可复现增量，保留低频观察，不当已交付通用能力。
  reconsider_after: 2026-12-04

- id: claude-marketplace-20261104
  reason: 11-20增量复评：原Marketplace正文可得，产品合作范围不能替代公开core与独立效果；无当前采纳需求，不重复普通商业扩展。 既有结论：官方11-04全文：25伙伴产品/承诺支出可采购，主要商用渠道，缺当前学习所需独立实现/评测，暂缓；历史cursor尚未接上不推进。https://claude.com/resources/articles/new-agents-and-products-claude-marketplace
  reconsider_after: 2026-12-04

- id: pytorch-cfp-china-20261104
  reason: 11-20增量复评：CFP原页可得、Nov10截止已过；12-12活动本身不是技术交付，本轮停止短周期跟踪，等实际技术内容/会议新事实再复入。 既有结论：11-06官方全文核征稿截至11-10、活动12-12；活动日与技术交付分开，低技术增量不推荐。https://pytorch.org/blog/call-for-proposals-pytorch-day-china-2026/
  reconsider_after: 2026-12-13

- id: nvidia-factory-byte-sre-20261104-05
  reason: 11-13增量/优先级复评：依据既有已核材料作投入优先级复评，本轮未恢复足够的新原始资产，不声称技术深评完成；原结论及复入条件保留，继续待核。 既有结论：11-06官方原文范围核：每字节五优化主要既有co-design汇总，不把30x/MW归因单项HBM；SREagent读权限/独立sandbox与recommendation分开，FOXearlyaccess与示范非已验证通用工厂收益。完整公开核心/独立结果未闭合，不重复先前归因/恢复精选。
  reconsider_after: 2026-11-27



- id: aicr-dynamo-20261030
  reason: Archive容量轮换，既有质量A/M1：UTC10-30 21:35原站10-30、本期新增。既有AICR1.0下Dynamo1.4.2固定recipe；native Frontend选路转发与GAIE/EPP选端点/Gateway代理分开，TCP请求/ZMQ事件、NATS opt-in。离线行为skipped、部署/一致性与独立性能阶段区分，代码/验收示例可读但未实集群。1.5RustEPP不计入1.4.2验证。 复入条件：指定recipe版本的新验证矩阵、独立集群故障/吞吐复跑或路由/状态一致性新证据。
  reconsider_after: 2026-12-07
- id: mcore-determinism-20261006
  reason: Archive容量轮换，既有质量A/M1：10-06原文补报、PR7262在10-30合并实际仅三份debug skill文档。固定环境独立/恢复两类bitwise契约；per-rank离线指纹、候选因果与chunk/hash碰撞边界可学，hash匹配非逐字节证明。确定性mode有拒绝项；保留MoE融合主路径再局部修复，作者低税案例非独立或任意配置保证。 复入条件：可复现独立trace/位一致训练、性能税与配置覆盖、默认实现或检查点契约实质变化。
  reconsider_after: 2026-12-07
- id: cuda-oxide-030-20261031
  reason: Archive容量轮换，既有质量A/M1：10-31 BJT16:07正式版；静态核99e571f实际toolchain、SIMT/Pliron与CuTe独立路径、shared DeviceOp资源保留/launch契约、CuTe仅100a/120a与动态unsafe义务。Qwen36层脚本默认合成权重/hidden输入，checkpoint另选；3.56x层footprint/warp映射对照不作完整语言质量/全VRAM或Rust优越证明。未build/GPU复跑。 复入条件：独立编译/同步正确性、真实checkpoint任务质量与端到端服务性能、支持矩阵或API兼容实质变化。
  reconsider_after: 2026-12-07
- id: 2601.18140-rteaal-sim
  reason: Archive容量轮换，既有质量B/M1：ASPLOS26 BestPaperHonorableMention官方核验，01-26v1旧文补读。FIRRTL/稀疏张量/C++核，七种展开配置+跨CPU作者三次均值；主表按设计/机器取最佳而非通用默认。实际PSU8算子/24回写及YAML→JSON管线可读，通用核编译复用非零设计转换成本。多数输入待生成，未独立语义/现代强基线复跑，B简述。 复入条件：完整语义/输入资产、独立现代Verilator/活动感知强baseline或自动选核/总转换成本证据。
  reconsider_after: 2026-12-07
- id: vllm-deepseek-eplb-62009
  reason: Archive容量轮换，既有质量A/M1：UTC10-29T19:20合并，11-02补报。默认后端保留、NVLink/MNNVL显式symm_mem；CPU barrier/buffer消费同步/worker错误传播与graph replay映射测试静态可核。GB300+12–26.2%为作者patched nightly叠61395、decode-only已缓存前缀，非单因/独立复现；61395/61725仍Open、stable0.32早于合并。 复入条件：完整stable映射、独立同配置质量/吞吐/故障复跑或elastic/sleep语义变化。
  reconsider_after: 2026-12-07

- id: vllm-rubin-preview-20261009
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-14增量复评：10-09置顶旧文与11-12 DeepSeek专文分开；本期新文真实日期/共享池/PR66552条件已单独精选，不以旧preview当新发布。 既有结论：当前列表置顶的Rubin文章JSONLD发布/修改均10-09，并非11-07发布；全文核7.84xGB200与3.7xGB300不同baseline、locality层收益排通信，多项集成未来。当前缺独立硬件/配方验证，观察。
  reconsider_after: 2026-12-25
- id: hf-lerobot-070-20261105
  reason: 11-19增量复评：承接已核0.7正式与remote inference contract，当前未新补独立机器人延迟/质量和完整核心；增量/投入优先级复评，不重复已知chunk协商或把文档当全验证。 既有结论：11-12正式0.7.0（UTC11-05T17:13）发行及版本固定remote_inference文档已核，远程chunk协商/过期动作处理与旧append路径分别看；FSDP2/HSDP及streaming为交付线索，未核核心全路径或独立机器人延迟/质量，B/M1继续观察。
  reconsider_after: 2026-11-26
- id: hf-cosmos3-recipes-20261105
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。NVIDIA Enterprise原11-05UTC19:35；本次完整文章核四模型、SimTransfer与直接action模型不同、T+1/T对齐、分阶段蒸馏与self-forcing，已报Transfer/SimAuto不重复。卡更新早于文章，不当所有权重今日首发；未全核核心/独立物理一致性。
  reconsider_after: 2026-11-28
- id: hf-mopd-20261103
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。作者社区文非HF Team；AsyncDistillationTrainer teacher_id/多expert与单token/fullvocab反馈区分，sync支持仍PR，非参数平均；本次未完成实现/总预算核验，观察。
  reconsider_after: 2026-11-28
- id: hf-asr-liva-20261106
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：原11-06作者私有约2.9h ASR测试，主要两个英语口音，不能推普遍覆盖/无污染；全文可读但当前系统学习价值不足，不按排名推荐。
  reconsider_after: 2026-12-25
- id: hf-toyblocks-20261106
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。Ai2 Enterprise原11-06UTC14，IsaacLab特权状态技能RL/TAMP演示与传感器policy分开，up24x实时时间非实机器人效果；尚未全核方法/资产/独立迁移，观察。
  reconsider_after: 2026-11-28
- id: claude-finance-20261105
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：官方11-05正文完整可得，Plaid只读、美国付费用户beta不等能转账/投资；主要产品使用更新，当前技术学习价值低，暂不投入。
  reconsider_after: 2026-12-25
- id: claude-enterprise-security-20261105
  reason: 11-14优先级复评：依据既有已核证据，投入价值低于本期精选；本轮未补齐新原始资产/完整核心/强baseline，不宣称新技术深评完成，原判断与复入条件保留。当前官方列表新11-05安全控制说明实际路径claude-enterprise-security-updates，需按原文区分日志/控制与强制策略；不由猜测404否定。当前未完成新增独立安全/成本验证。
  reconsider_after: 2026-11-28
- id: 2611.08452 / ReproBridge
  reason: 11-19增量复评：原作者abs当前v1（Thu, 5 Nov 2026 18:45:36 UTC (3,856 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-05v1摘要：标准化artifact/独立新session/Auditor复现，92.6%自报；需全文核reference/泄漏/人工成本和资产审计，M0不按摘要直接推荐。
  reconsider_after: 2026-11-26
- id: 2611.08175 / PCBRouteAgent
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v2] Mon, 9 Nov 2026 16:23:03 UTC (2,479 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：11-15增量/优先级复评：官方abs仍v2（11-09），差分对未显式、电气质量与基本DRC/连通性区别继续保留；未新增完整核心及外部PCB复跑。 既有判断：11-12增量复评：版本更新v2（11-09），读全文局限：USB D+/D-可全连接却各自布线，未显式差分对；保留电气验证与基本DRC/连通性区别。 既有判断：11-05v1摘要：global拓扑/局部KiCad执行与结构化反馈，247板不同split差异大；尚未核全文DRC/设计质量与核心，不将clean-pass当全部布线质量。
  reconsider_after: 2026-11-30
- id: 2611.08472 / XStack
  reason: 11-19增量复评：原作者abs当前v1（Thu, 5 Nov 2026 18:55:54 UTC (367 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-05v1摘要：PyTorch/NVIDIA→JAX/TPU整仓迁移评测，需核任务选择/原结果校准/成本和实际执行oracle，未全文与核心审计，M0。
  reconsider_after: 2026-11-26
- id: 2611.08363 / StrataFlux
  reason: 11-19增量复评：原作者abs当前v1（Thu, 5 Nov 2026 17:42:06 UTC (683 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-05v1摘要：低比特精度按层级选择传输/复用，需核host/SSD总容量、CPU开销与同口径质量吞吐；34页全文/核心尚待，未据RTX5090峰值推荐。
  reconsider_after: 2026-11-26
- id: 2611.07552 / SPARE
  reason: 11-19增量复评：原作者abs当前v1（Thu, 5 Nov 2026 07:00:23 UTC (173 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-05v1摘要，原提交早于本25h窗口；固定低秩子空间/异构rank/write补偿，2.55x自报需核状态近似与检索/端到端基线；新发现观察非今日首发，M0。
  reconsider_after: 2026-11-26
- id: 2611.08362 / SpecCTMC
  reason: 11-19增量复评：原作者abs当前v1（Thu, 5 Nov 2026 17:41:20 UTC (120 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：11-05v1摘要：保持CTMC事件时间/次序/token联合分布的推测模拟，1.73-4.38x少顺序调用不等相同wall-clock加速；待证明条件/并行成本/实际核心，M0。
  reconsider_after: 2026-11-26

- id: colibri-210-20261031
  reason: Archive轮换。官方API10-31BJT20:50正式版，本期补充。native GGUF link/copy不重量化、CUDA/GPU专家路径和park恢复有实体；缓存身份/形状/写入范围不满足时原重读。作者tiny测试非全模型保证，最佳两次性能与1bitDSpark降速负例保留；无独立同条件质量/吞吐，项目B。 复入：独立量化质量/端到端并发复跑、跨后端状态正确性或后端/发行兼容重大变化。
  reconsider_after: 2026-12-08

- id: workload-map-technical-20261102
  reason: Archive轮换。11-02UTC16新文，本期深析；项目09月迁移/改名、v0.3正式10-21非今日首次开源。JobSet目录/SDK/校验/jq有界执行与生命周期测试静态可核；KAI native优先通用fallback不改主路径。Nova自有文档明确用Karta抽资源，支持外部采用而非调度利用率收益。 复入：独立接入工时/真实多租户收益、CRD版本语义/状态与mutation正确性，或新稳定兼容变化。
  reconsider_after: 2026-12-08

- id: cosmos-simulation-framework-20261102
  reason: Archive轮换。UTC11-02T17新文在25h内。Transfer-Auto离线双向与Sim-Auto四步滚动KV分开；当前作者guide参考rig/30FPS-camera10HzLiDAR/条件RGB对齐、checkpoint滚动字段缺失拒绝可核。预渲染WSM回放不等真正闭环或物理准确；NIM吞吐多卡并发、H2002–3倍作者条件，不外推真实策略/成本。 复入：独立同步/物理与策略有效性、真实闭环质量/全链成本或自定义传感器可复现适配。
  reconsider_after: 2026-12-08

- id: pando-scaling-git-20261102
  reason: Archive轮换。11-02原文游标补读，per-ref serializable/cross-ref causal、不可变pack与有界metadata事务/依赖、packfile-uri及代理迁移。默认只advertise trunk有重复带宽代价，内部push中位数约80%改善非通用benchmark；Pando服务端未开放，客户端补丁公开。 复入：公开服务端/独立容量与故障复现，或跨ref一致性与pack规划关键变化。
  reconsider_after: 2026-12-08

- id: claude-message-threads-20261102
  reason: Archive轮换。11-02公告/API文档核：只传增量减少上传，完整模型token不变，缓存另配。5min过期≤1h删除、app历史source-of-truth、404重放，fixed fingerprint/append-only/stream结束约束；SDK历史仅RAM。50万–100万token35%TTFT作者条件非全负载。 复入：独立多轮尾延迟/失效成本、持久/兼容语义或GA支持范围实质变化。
  reconsider_after: 2026-12-08

- id: sglang-v0523-20261103
  reason: Archive轮换。正式release UTC11-02T22:14:10；43363修已有CUTLASS MoE启动调优prefill范围，非新增通用kernel；paged专家默认OFF/单GPU，host pinned全权重GPU K槽与KV竞争，版本doc确定性/量化边界分开；mega/mono是实验可选，特定单用户数据不当吞吐。旧PR合并日期与stable分开，未运行。 复入：独立负载质量/冷启动-稳态收益、分页多GPU/推测支持与正式plugin兼容变化。
  reconsider_after: 2026-12-08

- id: openai-hacktron-20261106
  reason: 官方正文核完，Daybreak Red合作权限扩大、优先检查第三方服务交界。无新公开技术实现、测量或普遍访问变更。
  reconsider_after: 2026-12-08

- id: deepmind-antigravity-cheminformatics-20261103
  reason: 11-15增量/优先级复评：按既有已核材料复评投入优先级，当前低于本期精选；本轮未补齐新增原始资产或完整实现/强baseline，不标技术深评完成，原结论与复入条件继续保留。 既有判断：官方11-03文章，分子搜索、matched molecular pair分析与候选生成案例。单案例耗时与独立湿实验结果分开，复用资产待核。
  reconsider_after: 2026-11-29

- id: metr-anthropic-rd-20261105
  reason: 11-12优先级复评：依据既有已核材料，当前投入收益仍低于本期精选；本轮未取得足够的新独立证据或完整原始资产，不提高质量/成熟度。继续保留原结论及具体复入条件。 METR原始外部报告，AECI进展速率估计与AI因果贡献判断分开；关键证据大量删节。本窗口外发现，待核全文与统计设计。
  reconsider_after: 2026-11-26

- id: 2611.08483 / SwarmEvolve
  reason: 11-19增量复评：原作者abs当前v1（Thu, 5 Nov 2026 18:59:29 UTC (1,952 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：作者摘要初筛，潜空间群体搜索与KV交换，待核同预算搜索和公开实现。
  reconsider_after: 2026-11-26

- id: 2611.04386 / StepX-OPD
  reason: 11-19增量复评：原作者abs当前v1（Tue, 3 Nov 2026 06:16:16 UTC (7,550 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：作者摘要初筛，多教师与少步蒸馏并行，待核公平质量与成本基线。
  reconsider_after: 2026-11-26

- id: 2610.37739 / OpenFrontiers
  reason: 11-19增量复评：原作者abs当前v1（Tue, 27 Oct 2026 16:49:33 UTC (137 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：作者摘要初筛，开放研究题集与回溯评测，待核污染、Lean oracle与数据资产。
  reconsider_after: 2026-11-26

- id: 2611.06500 / Coca-Cola
  reason: 11-19增量复评：原作者abs当前v1（Wed, 4 Nov 2026 13:32:36 UTC (1,232 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：作者摘要初筛，工具输出连续潜表示压缩，待核训练依赖、泛化和真实系统开销。
  reconsider_after: 2026-11-26

- id: 2611.06498 / Signed but Steerable
  reason: 11-19增量复评：原作者abs当前v1（Wed, 4 Nov 2026 13:32:04 UTC (75 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：作者摘要初筛，离线RAG签名与文本向量一致性分离，待核攻击条件、语料与阈值校准。
  reconsider_after: 2026-11-26

- id: aicr-rubin-preview-20261102
  reason: Archive轮换。11-02UTC18新文：rke2/Ubuntu26.04arm64/64K、K8s≥1.34.1/containerd2.1与driver/operator/DRA配套；Preview实际testedtuple不当官方最低版本。NVLink跨节点NCCL通过不等ConnectX9RDMA数据面/MIG/训练质量均验证；只学习范围与归属，不改本机。 复入：正式支持矩阵/独立新硬件复跑、RDMA/MIG资格或真实端到端负载证据。
  reconsider_after: 2026-12-09

- id: nvidia-attribution-recovery-20261102
  reason: Archive轮换。11-02UTC22:43/23:39原文与两仓核；attempt证据与complete/partial/none、诊断/持久Advice/调度动作分层。Recovery默认observe/ackfalse、single replica、eagerrequeuefalse，appcheckpoint路径保留；experimental非prod，Slurm/Slinky而非K8snative。Attribution仓公开而Recovery仍称provider受限、pin7d6dff/生成V2客户端需核，OFF不qualify闭环；94s到动作末非训练恢复产出，采用引述不当M3。 复入：配套provider pin可构建/原生qualification、独立故障误报与恢复后进度验证，或稳定支持边界。
  reconsider_after: 2026-12-09

- id: hf-transformers-mic-20261103
  reason: Archive轮换。11-03官方blog/README/标准/evidence/runner静态核：固定缩小fixture+真实usage+平台人工baseline，文件hash与缺失输出错误，record新进程稳定检查只candidate不改approved。初始5月1catch4miss1falsealarm，补调用回溯5/5非未来召回率；Whisper仍有miss。CIreportonly、6control180prototype非全审核coverage，完整集成测试保留，未运行。 复入：独立回归召回/误报与维护成本、blockingCI/审核fleet范围或完整checkpoint替代的可量化证据。
  reconsider_after: 2026-12-09

- id: nvke-v0.23.1-20261104
  reason: 11-16增量/优先级复评：按既有已核0.23.1租户kubeconfig allowlist安全回移复评优先级，本轮无新增采用需求/原始实现核验；不冒充完成安全审计，保留原条件低频观察。 既有判断：官方release为租户kubeconfig allowlist安全回移，已有依赖与配置清单；不是新平台能力，未作独立安全评估。
  reconsider_after: 2026-11-30

- id: kimi-k31pro-vllm-weights-20261104
  reason: Archive轮换。官方card/LICENSE与vLLM11-04正文已核；2.8T/104B、69KDA24DSA，索引缓存非免费，packed state/TP→token prefill与DCP容量延迟权衡；8GB300340K15.89→9.42s为作者单请求。topk溢出补传保原精确，DSpark实测AL与合成AgentX分开；权重自定义许可，创建时间非开放日。 复入：独立真实Agent接受率/质量-延迟-容量复跑，关键正式支持或索引/状态布局变化。
  reconsider_after: 2026-12-11

- id: cuda135-cutile050-20261105
  reason: Archive轮换。正式CUDA/RubinGA与cuTile0.5，tilelibinterop仍13.5预览需配套assembler/link→cubin非driverJIT。固定tag声明/ordering测试/unsafecomms示例静态核：foreign unsafe义务、token不等跨GPU同步、VMM/lifetime/两次握手；compile-only不当全硬件验证。MPSv3optin旧v2默认；未运行。 复入：预览转正式/版本互操作、独立硬件多GPU正确性与性能，异步生命周期或支持矩阵实变。
  reconsider_after: 2026-12-11

- id: openai-kernel-root-verification-20261104
  reason: Archive轮换。官方研究正文：948独立问题patch为内部模型/受控kernel管线，不等发布模型或全部上游接受；200抽样20走其他漏洞，最终状态要与指定根因路径双验。缓解设置与API-only成本边界保留，完整管线未开源。 复入：公开可复现pipeline/独立指定路径核验、上游接受与完整成本证据。
  reconsider_after: 2026-12-11

- id: images26-20261104
  reason: Archive轮换。官方11-04新Flare/Sunburst与complexity/quality不同预算、标注/SVG/sprite工作流；最快秒数/整体加速为作者非自身SLO，GIF示例不当原生视频。 复入：独立多轮编辑保持、中文文字与尾延迟/成本，接口控制语义变化。
  reconsider_after: 2026-12-11

- id: kinference-20261104
  reason: Archive轮换。11-04作者文/README与policy engine/driver/tests静态核，KV/queue/history路由与vLLM执行分离。默认requested model，unknown/notlisted pool回普通picker，known空目的地或Reject拒绝；分类PII不当强隐私。早期v1alpha1，性能对K8sService且限定负载，未独立复跑。 复入：独立强KVaware基线/尾延迟，failopen/failclosed与policy revision语义、稳定API变化。
  reconsider_after: 2026-12-11

- id: nemo-trace-eval-harness-20261104
  reason: Archive轮换。作者新文及checked-in walkthrough可读：42虚构企业轨迹→4eval、2dev2heldout×3runs，3/6与4/6→6/6；样本小且提示确认不替工具授权，冻结留出/回归/总成本关键。未安装执行。 复入：更多独立任务/冻结留出及权限端执行验证，跨模型收益与评测生成总成本。
  reconsider_after: 2026-12-11

- id: gpt6-cyber-20261105
  reason: Archive轮换。11-05专项后训练/API+Codex限部分DaybreakRed；ExploitGym+16.4pp，Irregular CyScenario较强但FrontierCyber90/288低于Astra96。948内核结果是已报身份补充，外部M2仅局部。范围/最终报告分开，非全面安全保证，无公开完整效率对照。 复入：新增可调用范围、独立同协议能力/范围/成本评测或可复现模型资产。
  reconsider_after: 2026-12-11


- id: nvidia-agent-substrate-20261110
  reason: 11-25复评：本轮原固定源入口与已有记录进行投入优先级复评；此候选缺稳定原始URL/新增可核核心，不声称完成新正文证据复评。保留先前具体适用范围和缺证；目前无改变工程/学习决策的证据，改为低频事件触发观察。 既有结论/复入条件：11-14增量复评：原11-10正文已读：worker池+actor快照复用、requestparking已交付与DRA GPU设备支持仍进行中分开；未完整核核心/独立隔离，保留观察，非正式GPU沙箱全栈交付。 既有结论：NVIDIA公开文章，待核隔离与调度能力的可运行组件和版本。
  reconsider_after: 2026-12-25

- id: nvidia-av-reasoning-20261110
  reason: 11-18增量/投入复评：11-10原文恢复，Alpamayo2Edge 2B/Thor、adaptive reasoning、AlpaJudge与闭环RL的自报和伙伴模拟结果仍绑定任务/硬件；无独立跨域与真实安全验证，暂不投入，不按128.5%或60x直接推荐。 保留既有结论：官方文章聚焦车载预算；硬件、模型与任务口径绑定，待独立数据再评。
  reconsider_after: 2026-12-02

- id: nvidia-holoscan5-20261110
  reason: 11-18增量/投入复评：11-09原教程恢复，Holoscan5三operator重力补偿、partition/NVTX、Pinocchio和motorbridge路径可读；完整核心与独立jitter/控制稳定性全核未完成且当前无机械臂采用需求。保留技术线索，不入选。 保留既有结论：官方机械臂案例，相关性较窄；待核控制环与实时验证资产。
  reconsider_after: 2026-12-02

- id: clang-gsoc-float80-128-20261102
  reason: 11-18增量/投入复评：11-02原LLVM正文与tracking206895/API核：211593仅float128转整数UB修复，07-31已合，不代表整个emulated80/128支持新交付；主跟踪仍Open。CORE-MATH native ABI与内部emulated类型分离有价值，但没有本轮新实现或当前采用需求，不重复精选。 保留既有结论：LLVM原文与PR211593核验；x86扩展精度和quad支持有价值，待目标ABI与测试覆盖新证据。
  reconsider_after: 2026-12-02


- id: reinforce-zero-20261106
  reason: Archive轮换。同权重kernel偏差与权重lag分开；1.5B20k步、名义8实测均10.5尾36-38，16GPU12k排eval68.55/164.77h对同步已对齐基线。大模型/AMD为短程，反向非bitwise。Molt main仅测量，对齐在jianh分支vLLM0.28有限架构，Flashquickstart仍有KLgate。 复入：独立长程/跨硬件复现、最快非对齐基线的完整成本、主线支持矩阵和公开recipe交付变化。
  reconsider_after: 2026-12-12

- id: dsx-os-validation-20261106
  reason: Archive轮换。BJT11-06T01官方新文；AICR渲染而既有deployer继续，CRE不修节点、阈值默认无，NVSentinel主动隔离/验证opt-in。原地driver变更不自动重验；删除所有失败ValidationRequest可解gate，清记录非通过测试。代码/状态机可读、未实集群/独立MTTR。 复入：独立故障/配置漂移重验、阈值缺失处理和gate所有权实测或默认行为实质变化。
  reconsider_after: 2026-12-12

- id: pldi26-undef-20261107
  reason: Archive轮换。PLDI26 Distinguished非Best，6月旧文回补；raw byte逐位poison/provenance与freezing load解决位域/复制。20bench6MLOC/LLVM21公平基线，1.6→.8→.2%平均回退非零保证。当前主线Type有byte，§7已改bitcast/去bytecast，非undef全部移除。作者prototype/验证局限保留。 复入：主线上游具体语义/迁移落地、相关pass/Alive2验证或独立性能/正确性结果。
  reconsider_after: 2026-12-12

- id: maxkernel-v2-20261102
  reason: Archive轮换。11-02v2与v1逐词比：JAXBench1.58→1.62，人工8项基线2.02→2.43，胜人工7/8变half，parallel/beam2.69/1.73，不能保留旧专家比较。作者证据非独立总成本验证。 复入：同预算独立TPU复跑、修订基线或可核验端到端集成。
  reconsider_after: 2026-12-12

- id: vllm-libtorch-abi-20261106
  reason: Archive轮换。11-06复盘；PyPI 11-02。迁移保留算子名，C shim/box/dispatcher与整wheel依赖审计。审计示例min torch2.13，发行2.14/CUDA13.0，CPU/ROCm后续。 复入：独立跨版本兼容、eager开销与其他后端交付。
  reconsider_after: 2026-12-12

- id: nemo-nccl-m2n-20261106
  reason: Archive轮换。11-06复盘，PR2971 7月合入；分片相交、NVLink域复制、bulk FFN和misc packed broadcast并行分工。两卡测试走Python fallback，不覆盖原生跨网速度。作者refit 2.7–5.7倍不外推总训练。 复入：独立原生多节点复跑、量化尺度与恢复验证。
  reconsider_after: 2026-12-12

- id: flux3-visualgen-20261106
  reason: Archive轮换。BJT11-07。去噪分阶段计时，组合峰值相对未编译BF16，固定NVFP4对照另看；分支示例可读。 复入：独立固定质量及真实提示集复跑。
  reconsider_after: 2026-12-12

- id: biobasicsbench-20261106
  reason: Archive轮换。100项真实实验数据，细则平均分、整任务bootstrap；PCR组别识别与正确归因分开。完整资产可复跑性未确认。 复入：公开资产、独立跨模型及对照错误分析。
  reconsider_after: 2026-12-12

- id: claude-fable-teams-20261109
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-16增量/优先级复评：当前Claude作者全文仍1000agent/60milestone约29h案例，SQL协调/动作过滤可读；未补齐完整可核产物、冻结规格、总token和公平预算，仍B候选，不以作者规模升级。 既有判断：官方1000agent/60定理/约29h Lean案例与原Prove2Me不同预算；已读SQL协调/安全/结果，未核完整产物/冻结规格和总token，B候选待证。https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/
  reconsider_after: 2026-11-30

- id: verl-omni-030-20261106
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：11-16增量/优先级复评：原11-06文及固定v0.3.0 README/release核，V1默认扩散、offlineDPO仍v0与异步reward/rollout范围分开；当前个人任务无多模态RL采用需求，完整稳定性/同预算强基线未补，不入选。 既有判断：vLLM官方11-06原文已读，异步训练/V1默认和多模态recipe；未核完整代码/公平稳定性，不强推。https://vllm.ai/blog/2026-11-06-verl-omni-v0-3-0
  reconsider_after: 2026-11-30

- id: openai-businesses-20261110
  reason: 官方beta业务认领/信息与BusinessAgent产品说明核验，缺当前个人系统学习的方法/独立收益，不入选。https://openai.com/index/introducing-businesses-chatgpt/
  reconsider_after: 2026-12-12

- id: openai-adoption-20261109-11
  reason: 官方退役军人/照护培训、教育、AWS采购与freelance研究已检；采用/经济观察不提供当前系统实现增量，暂不投入。
  reconsider_after: 2026-12-12

- id: cgo26-three-distinguished
  reason: 11-25复评：CGO26官方首页可得，PIP/T2T/ThinkingFast三Distinguished旧身份承接，未完成三篇核心/强baseline新深评；与initial跨会议回补分开。 既有结论/复入条件：11-18增量/投入复评：CGO26官方主会页可读；PIP/T2T/ThinkingFast三Distinguished身份与初筛承接，未取得新的独立实现证据，三篇完整核心/强baseline仍未深评。本轮为优先级复评，保持与11-19初始会议回补分开，一周批次继续。 保留既有结论：CGO官方wiki核PIP/T2T/ThinkingFast三项Distinguished，最近两届2026/25名单可得；PIP作者摘要读到incomplete C外部可达指针约束，尚未全文/核心强baseline深评，非本日新论文。
  reconsider_after: 2026-11-29

- id: cgo25-three-distinguished
  reason: 11-25复评：CGO25官方原programme再次可得Distinguished session，SortingKernels/Tensorize/DeploymentRobustness名单与作者完整论文/实现分开；后两层仍待，下一批优先作者正文。 既有结论/复入条件：11-19增量复评：CGO25官方主会页的Distinguished session三题及顺序再次核实，链接多为页内#，不当已恢复三篇核心。SortingKernels/Tensorize/DeploymentRobustness的全文/实现和强baseline仍待，按短批次继续，不据身份精选。 既有结论：CGO官方wiki核SortingKernels/Tensorize/DeploymentPredictiveRobustness三Distinguished，名单完成，作者正文与资产初筛待续，不凭奖升级。
  reconsider_after: 2026-11-28

- id: 2611.14285
  reason: 11-19增量复评：原作者abs当前v1（Tue, 10 Nov 2026 16:26:19 UTC (9,218 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：LM-SimBench摘要：23设置/10模型族、348配置Ascend数据，待完整rank/event/kernel数据和跨GPU/NPU校准。 https://arxiv.org/abs/2611.14285
  reconsider_after: 2026-11-26

- id: 2611.13713
  reason: 11-19增量复评：原作者abs当前v1（Tue, 10 Nov 2026 08:07:31 UTC (7,748 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：RTL与synthesis摘要：20设计WNS/TNS/面积自报，需真实商业工具/形式等价约束与基线、core核验。 https://arxiv.org/abs/2611.13713
  reconsider_after: 2026-11-26

- id: 2611.14320
  reason: 11-19增量复评：原作者abs当前v1（Tue, 10 Nov 2026 16:46:59 UTC (1,519 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：WikiTrace摘要：insight→summary→raw轨迹关联，待五基准冻结预算、错误纠正/失败信息与完整资产。 https://arxiv.org/abs/2611.14320
  reconsider_after: 2026-11-26

- id: 2611.14492
  reason: 11-19增量复评：原作者abs当前v1（Tue, 10 Nov 2026 18:49:47 UTC (544 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：ReTrace摘要：固定SOP编译workflow，93.8对96.8完成率与24%成本降分别看，tau2/训练repair不混测试。 https://arxiv.org/abs/2611.14492
  reconsider_after: 2026-11-26

- id: 2611.14033
  reason: 11-19增量复评：原作者abs当前v1（Tue, 10 Nov 2026 13:01:20 UTC (19,213 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：APEX摘要：共用生成器的条件shift估fake score，保留teacher/正则；三步+refiner与运动质量反例待全核。 https://arxiv.org/abs/2611.14033
  reconsider_after: 2026-11-26

- id: 2611.12885
  reason: 11-19增量复评：原作者abs当前v1（Mon, 9 Nov 2026 18:59:45 UTC (5,810 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：RoboScript摘要：单demo/world rehearsal冻结TaskMemory，仿真到真实输入隔离与全部训练/反馈成本待。 https://arxiv.org/abs/2611.12885
  reconsider_after: 2026-11-26

- id: 2611.14246
  reason: 11-19增量复评：原作者abs当前v1（Tue, 10 Nov 2026 15:57:35 UTC (1,191 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：SinkState摘要：低秩recurrent state/缓冲SVD+CPU异步，状态内存非总内存、误差/通信总成本待。 https://arxiv.org/abs/2611.14246
  reconsider_after: 2026-11-26

- id: 2611.14399
  reason: 11-19增量复评：原作者abs当前v1（Tue, 10 Nov 2026 17:45:12 UTC (503 KB)）；版本/摘要增量与投入优先级复评，未完成新的完整核心/强baseline或独立复跑，不提升质量/成熟度。保留具体边界：REAL Loss摘要：EAL路径权重与RaoBlackwell，无需换runtime；公平损失级对比不等真实吞吐，0–7天观察。 https://arxiv.org/abs/2611.14399
  reconsider_after: 2026-11-26

- id: gemini-carbon-20261028
  reason: Archive轮换。10-28补报。Fairwind受控，三项安全基准为未加guardrail口径。AA外测Terminal-Bench对Argon增量，Medium的同测试成本与时长；正式普遍准入/工具条件待确认。 复入：公开API、同权限与同预算独立复评、系统卡。
  reconsider_after: 2026-12-13

- id: gemini-omni12-20261105
  reason: Archive轮换。11-05原发布，本期补报。15秒生成、3–15秒按秒选择、720p $0.07/秒，API GA。示例不当通用速度/参考遵循验证。 复入：同预算、同提示、跨轮编辑独立对照。
  reconsider_after: 2026-12-13

- id: maskray-slide-20261107
  reason: Archive轮换。11-07。可逆操作，槽外空位判冻结层，53位状态及双向逐层BFS。对拍是单次作者案例。 复入：独立验证、泛化状态或实物约束变化。
  reconsider_after: 2026-12-13

- id: mujoco-4-20261106
  reason: Archive轮换。11-06正式，11-07维护者复盘。预测接触经保守推进、遮挡过滤、合成距离进入原solver。步前速度忽略加速度；塑性状态和sidesite迁移，Python发行拆分。 复入：独立碰撞与恢复复现、后端覆盖和性能。
  reconsider_after: 2026-12-13

- id: 2610.24648
  reason: Archive轮换。10-17 v1，本期到期核验。作者任务和LEKA核心、AB/BA计时可读；69实例同底模预算，超TVM比例26.1→43.5%；不含部分驱动、调优库和历史输出。 复入：独立同设备/编译器复跑、完整资产或新后端。
  reconsider_after: 2026-12-13

- id: fable-mythos52-20261109
  reason: Archive轮换。同底模不同访问和防护，Fable API默认high与应用medium分开，记录标准与Fast价格及作者评测口径。 复入：独立固定预算任务对比或交付变化。
  reconsider_after: 2026-12-13

- id: gemini-carbon-ga-20261110
  reason: Archive轮换。对应10-28受限版条目的实质交付更新，11-10扩展付费公开渠道，介绍价到11-30。 复入：独立固定工具和预算的成本、质量或公开可用范围变化。
  reconsider_after: 2026-12-13

- id: 2611.13410 / SteerDistill
  reason: 11-20增量复评：作者abs当前v1（Tue, 10 Nov 2026 00:45:58 UTC (920 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：作者摘要初筛：closed-loop教师纠偏+QAT蒸馏，需等预算强基线与额外教师总成本，0–7天先观察。
  reconsider_after: 2026-11-27

- id: 2611.12304 / Evolving Inference Infra
  reason: 11-20增量复评：作者abs当前v2（Thu, 12 Nov 2026 08:20:30 UTC (867 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：作者摘要初筛：compute/KV独立调度、PD切换与agent planner，up256GB300仍需完整资产及同SLO对照。
  reconsider_after: 2026-11-27

- id: 2611.13766 / FAME-QP
  reason: 11-20增量复评：作者abs当前v1（Tue, 10 Nov 2026 09:06:55 UTC (725 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：作者摘要初筛：融合denseQP/CUDAGraph/自动校准，需精度、病态问题与强CPU/GPU基线完整证据。
  reconsider_after: 2026-11-27

- id: 2611.10193 / Ensemble Routing
  reason: 11-20增量复评：作者abs当前v1（Fri, 6 Nov 2026 20:12:09 UTC (732 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：作者摘要初筛：PISA成本路由与surrogate ensemble，需实际judge额外调用、预算与独立校准。
  reconsider_after: 2026-11-27

- id: 2610.40394 / TOME-Math
  reason: 11-20增量复评：作者abs当前v1（Thu, 29 Oct 2026 16:32:59 UTC (28,078 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：HF发现作者摘要：2118教材/380k证明记录，需来源、污染/重叠、验收及训练资产完整核，不因dailylist当新首发。
  reconsider_after: 2026-11-27

- id: 2611.13028 / GTA Gym
  reason: 11-20增量复评：作者abs当前v2（Wed, 11 Nov 2026 11:55:08 UTC (3,331 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：作者摘要初筛：103online+47图像engine/oracle，需任务分布、执行验收与开放任务泛化。
  reconsider_after: 2026-11-27

- id: hf-pooling-20261111
  reason: 11-20增量复评：原HFteam池化全文再读，Ward/首token/仅document与训练适配不变；97.8%为原nDCG保留比，非绝对准确率。本轮无新完整成本/长文独立泛化，低频观察。 既有结论：官方token-pooling文：Ward分组/保护首token/仅document pooling、训练适配与NanoBEIR，LearnToPool既有工作非新发现；97.8%保留是相对原nDCG非绝对准确率。当前无多向量部署需求，完整成本和长文泛化待。https://huggingface.co/blog/token-pooling
  reconsider_after: 2026-12-04

- id: hf-trellis2-lora-20261112
  reason: 官方3D LoRA教程：sparse structure/geometry/material分阶段，PEFT+Docker本地或Jobs；DINOv3 gated/数据预处理成本须计，当前优先级低于系统精选，无广泛质量证明。https://huggingface.co/blog/3d-lora-finetuning
  reconsider_after: 2026-11-27

- id: hf-decision-models-20261110
  reason: 官方解释State+Questions+AllowedAnswers动态决策接口，Transformers/llamaGGUF/Hub资产；与既有Decisions去重，训练标签/校准和总成本未完整核，暂不重复推荐。https://huggingface.co/blog/decision
  reconsider_after: 2026-11-27

- id: openai-children-first-20261112
  reason: 官方儿童安全声明/研究支持和未来工具，非当前系统技术交付，缺当前学习投入价值不入选。
  reconsider_after: 2026-12-13

- id: claude-adoption-20261112
  reason: 制造业/Tag startups案例正文可得，J.Crew列表线索为采用案例，未作完整案例深评；无当前独立通用机制增量，不挤占系统精选。
  reconsider_after: 2026-11-27

- id: minimax-h3-image-20261110
  reason: Archive轮换。模型卡和公开权重，六步无CFG，约1600万原生像素，生成与编辑共用模型，自定义许可。 复入：独立显存、参考图一致性、文字质量和推理成本数据。
  reconsider_after: 2026-12-14

- id: muse-spark-tpuv7-20261110
  reason: Archive轮换。作者同机对比跨层Pallas与逐层基线；低并发TPOT减半，高并发收益收窄，合成负载与跨硬件口径分开。 复入：可复现代码路径、独立同质量跨硬件比较。
  reconsider_after: 2026-12-14

- id: clang-csa-lifetime-20261108
  reason: Archive轮换。11-08文章补录，建模和诊断分离；调用返回SVal、CFG寿命与栈退出，值类型、堆与析构抑制仍有边界。 复入：新checker状态、值类型或堆建模、独立诊断数据。
  reconsider_after: 2026-12-14

- id: nvke-nvkr-integration-20261110
  reason: Archive轮换。已有组件的交付链路，seed及管理集群经NICo/CAPI供应节点，NVKR固定节点软件版本。 复入：升级回滚、HA和外部部署证据。
  reconsider_after: 2026-12-14

- id: 2609.18916
  reason: Archive轮换。9月v2，11-09 Amazon技术解读；估计共激活交互项并求解专家子集，重剪枝区间增益较明显。 复入：独立同后端吞吐、跨校准分布和低剪枝复测。
  reconsider_after: 2026-12-14

- id: alphagenome2-20261111
  reason: Archive轮换。11-11新，conditional cell-state/1Mb，107M细胞；90%precision eQTL recall翻倍为作者。非商业API/商业私有预览，完整独立生物验证待。 复入：独立数据划分与因果/干预验证、完整模型/成本资产。
  reconsider_after: 2026-12-14

- id: robotics25-20261110
  reason: Archive轮换。11-10新，200任务与奔驰Apollo2配料96%作者/伙伴试点；ER与action控制分别解释，真实连续运行/接管成本未给齐。 复入：公开模型/完整逐任务评测、独立节拍/人工接管和长期部署。
  reconsider_after: 2026-12-14

- id: claude-interactive-fulltools-20261110
  reason: Archive轮换。11-10新，完整app界面+app tools，Web/Desktop各plan随新Claude滚动；MCP Apps开发公开预览，连接器/组织工具许可约束。 复入：完整执行权限/确认、独立可靠性和可运行集成资产。
  reconsider_after: 2026-12-14

- id: 2611.17294
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 18:54:42 UTC (590 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：MetalSandbox四M4节点command调度，1.68–2.05x控制负载与2.14x trace估计分开；需Mac隔离、权限、远迁移与真实任务成本核心核验。 作者摘要初筛，默认0–7天观察，未深评。
  reconsider_after: 2026-11-30

- id: 2611.16991
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 15:56:13 UTC (7,146 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：AnalogLayoutWorld40专家任务/固定netlist独立物理与postlayout验收，GDS91.1%不等通过23%；需asset/oracle/预算/电气覆盖核。 作者摘要初筛，默认0–7天观察，未深评。
  reconsider_after: 2026-11-30

- id: 2611.16913
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 15:03:50 UTC (704 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：CADET10万合成PCB操作demonstrations，0DRV不等所有电气规格，需真实142板分布/泄漏与FreeRouting预算。 作者摘要初筛，默认0–7天观察，未深评。
  reconsider_after: 2026-11-30

- id: 2611.17108
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v3] Wed, 18 Nov 2026 21:19:52 UTC (411 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：LazyWeights losslessHuffman codes与自定义DRAM-L2 ASIC/FPGA路径，不能当Jetson原生免费软件提速；需硬件/质量全成本。 作者摘要初筛，默认0–7天观察，未深评。
  reconsider_after: 2026-11-30

- id: 2611.16426
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 07:36:46 UTC (69 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：SoScale Hessian-aware scale-code与GPTQ恢复，需校准/层输出/端到端硬件成本及强基线。 作者摘要初筛，默认0–7天观察，未深评。
  reconsider_after: 2026-11-30

- id: 2611.16905
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 14:59:01 UTC (414 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：FOAM输入侧预条件与因子化Adam二阶矩，KFAC/对角输出假设与独立长训收敛成本待。 作者摘要初筛，默认0–7天观察，未深评。
  reconsider_after: 2026-11-30

- id: 2611.17316
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 18:58:22 UTC (842 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：CoReMem未来任务价值/anchor-gated credit，需原仓库继承状态、标签泄漏和计入memory调用预算。 作者摘要初筛，默认0–7天观察，未深评。
  reconsider_after: 2026-11-30

- id: 2611.15777
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Wed, 11 Nov 2026 17:53:45 UTC (2,899 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：SO-Arena11domains/21models，option-set稳定与missing-answer识别有价值；需labels/完整assets与独立校准。 作者摘要初筛，默认0–7天观察，未深评。
  reconsider_after: 2026-11-30

- id: openai-wallet-20261113
  reason: 官方原文已读：每次生物/安全核准与networktoken、US Pro18+首发；未来全委托非已交付。当前无支付采用任务/独立安全结果，低于系统精选，不入选。https://openai.com/index/introducing-chatgpt-wallet/
  reconsider_after: 2026-12-14

- id: claude-meetings-20261112
  reason: 官方betaGoogleMeet/TeamEnterprise、外部与会默认退出/管理员可放开，连接工具需本人权限、逐次说话人确认；ZDR/HIPAA/CMEK部分组织未支持。采用功能非当前系统优先；daily-driver为既有Opus5.5知识工作建议，内部少量实验不据此新模型再报。
  reconsider_after: 2026-11-28

- id: modular-llvm-devmeeting-20261104
  reason: 11-16增量/优先级复评：补读官方11-04全文，内容是LLVM维护、共享tooling与DSL生态会议复盘，缺当前可比较技术交付/实验，不占精选。最新11-04到旧10-22之间列表检查闭合，Modular源允许推进。 既有判断：列表最新11-04耐久基础设施社区会议复盘，旧cursor10-22 pinned不等实际latest；尚未全文核，不推进源。
  reconsider_after: 2026-12-16

- id: vllm-epd-20261111
  reason: Archive轮换。11-11复盘；metadata与EC数据面分开，shape/identity与失败隔离。主线62802已11-03合并；8PD对12EPD全部GPU计费，并发16负例/64-128收益分开，作者未独立。 复入：独立同质量混合负载/故障复跑、正式支持与E-first冗余调度变化。
  reconsider_after: 2026-12-15

- id: executorch-webgpu-20261110
  reason: Archive轮换。11-10技术文；Vulkan序列化复用+WGSL/动态maxshape，实际partitioner有arange/layernorm/FP32 overrides。README称无独立校验有滞后，不照抄；M1Pro wallclock与M4Pro timestamp分开、W4激活精度不同。 复入：独立跨浏览器质量/峰值内存/冷启动、完整op覆盖或正式发行。
  reconsider_after: 2026-12-15

- id: control-room-20261109
  reason: Archive轮换。11-09原文补报；jobid推理层授权与35s缓存停止上限，frontier failclosed已全/其余滚动；进程和已发生工具副作用另处理，未开放核心。 复入：实现/独立故障测量、覆盖与停止/缓存契约变化。
  reconsider_after: 2026-12-15

- id: openshell-018-20261111
  reason: Archive轮换。UTC11-10T18:14正式；REST upgrade audit/enforce403、WebSocket显式策略，文件path逐段fd与Landlock复用，writable symlink拒启。作者回归覆盖非独立审计。 复入：独立协议/路径对抗与升级兼容验证、关键策略语义变化。
  reconsider_after: 2026-12-15

- id: alphaproof-code-20261110
  reason: Archive轮换。11-10新例外：论文HTML/README/固定binary主定理、comparator静态核。libsignal0.105.4/spqr1.6 CLI init/send/recv，hooks及规格/语义信任；符号与计算模型分别限，非整App保证；未本机build。 复入：独立comparator/二进制与信任定义审计、长会话界改进或新环境覆盖。
  reconsider_after: 2026-12-15

- id: 2611.10439
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Sat, 7 Nov 2026 03:35:51 UTC (2,009 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：MixUA多user/agent记忆scope，五user七agents隐私探针；标签范围/泄漏/共享收益外部核待。 作者摘要初筛，0–7天默认观察，不据HF热度精选。
  reconsider_after: 2026-11-30

- id: 2611.09567
  reason: 11-25复评：原abs仍11-06v1，14TB/400条×400步/3–11M点是规模；长期稳定性、能谱与划分泛化尚未完成全核，继续观察。 既有结论/复入条件：TurtLES14TB/400×400 turbulent wake irregularmesh，规模非真实新流泛化；长期能量/稳定性与数据划分待。 作者摘要初筛，0–7天默认观察，不据HF热度精选。
  reconsider_after: 2026-12-02

- id: 2611.17336
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 18:59:55 UTC (10,768 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：PixVid从Wan2.1 latent到pixelhead，1.3M clips/分辨率与token/噪声目标代价需完整质量与消融。 作者摘要初筛，0–7天默认观察，不据HF热度精选。
  reconsider_after: 2026-11-30

- id: 2611.17190
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 17:55:06 UTC (7,019 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：UAV consensuscapture：移动前景一致性不能证静态几何，site-disjoint与pseudoGT审计/预算待。 作者摘要初筛，0–7天默认观察，不据HF热度精选。
  reconsider_after: 2026-11-30

- id: 2611.16961
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Thu, 12 Nov 2026 15:32:47 UTC (5,575 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：hybriddecision零或T思考/utilityprice路由，CDPO校准与约束集合、总预算/拒答可靠性待。 作者摘要初筛，0–7天默认观察，不据HF热度精选。
  reconsider_after: 2026-11-30

- id: 2611.16728
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v2] Tue, 17 Nov 2026 15:15:27 UTC (28,146 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：EgoX跨embodiment共有trunk+modalitytokenizer/actionexperts，trainingonlydreaming，13pair/5task外部泛化待。 作者摘要初筛，0–7天默认观察，不据HF热度精选。
  reconsider_after: 2026-11-30

- id: cuphoton-interferometry-20261114
  reason: 11-13UTC正文已读，FX correlation/sidecar/GDScompat，10TB64Rubin70s vsCPU31992s为作者异硬件规模；输出visibilities非图像重建，replay缺frame仍可能fullweights，不能当恢复缺数据或物理正确。当前无射电数据任务，缺独立同预算结果不入选。https://developer.nvidia.com/blog/run-gpu-powered-black-hole-interferometry-with-nvidia-cuphoton/
  reconsider_after: 2026-11-29

- id: soma-retargeter-20261114
  reason: 原11-13UTC文已读：SOMABVH→IK/后处理→CSV关节轨迹，五robot v0.2示例、几何目标不等动态稳定/真实policy；当前无机器人采用需求、独立迁移证据不足，不占精选。https://developer.nvidia.com/blog/adapt-human-motion-for-robots-with-nvidia-soma-retargeter/
  reconsider_after: 2026-11-29

- id: xybench-20261114
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：Ai2 Enterprise文章，8115含6272WikiHow合成；Sonnet4.5 judge、500人审，emphasis一致74–80%，单turn/Englishprocedural。隐含goal不应替代用户显式选择，完整paper/assets待核，非HFteamTier1。https://huggingface.co/blog/allenai/xybench
  reconsider_after: 2026-11-30

- id: simready-pickplace-20261114
  reason: NVIDIA Enterprise示例文：physicsassetprofile与IsaacSim控制demo，agent生成控制脚本需人工验行为；非真实机器人或generalpolicy新能力，当前优先级低。https://huggingface.co/blog/nvidia/simready-assets-robot-pick-and-place
  reconsider_after: 2026-11-29

- id: helion-heuristics-20261112
  reason: Archive轮换；IR/dataflow到资源估计与配置排序；无tuning默认与tuning seeds分开，H100/B200 Triton；vLLM153点旧0.58x/启发1.27x/全调1.31x，搜索候选数非墙钟，jagged有回退。 复入：独立跨kernel/硬件同条件与完整调优成本。
  reconsider_after: 2026-12-16

- id: europa1t-torchtitan-20261112
  reason: Archive轮换；951.9B/32.8B active GH200；FlexShard Muon/Grace offload/stream allocator分开。reserved88.1→74.6GiB及996→1210作者同段；90→1300综合配置非单因果。 复入：独立收敛/全成本、非C2C硬件复跑与正式API。
  reconsider_after: 2026-12-16

- id: sglang-spyre-20261112
  reason: Archive轮换；一周1500loc基于torch-spyre/vLLM既有资产及4SGLang补丁；3.6x参考PyTorch非vLLM，后者onpar；动态shape/Triton未来。 复入：新插件完整核心、独立硬件复跑与动态支持。
  reconsider_after: 2026-12-16

- id: nvidia-skillevaluator-20261116
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：GitHub Trending发现作者README：3tier静态/去重/live分开，rubric阈值默认70不等agent效果、scanner缺失INCOMPLETE；核心/公平with-without与独立稳定性待，不据星数推荐。https://github.com/NVIDIA/SkillEvaluator
  reconsider_after: 2026-11-30

- id: tencent-loopforge-20261116
  reason: 11-23增量/优先级复评：原入口当前可得，做资产可得性/投入优先级复评；本轮未完整审计新core或独立运行，不将入口可读视为结论已验证。 既有边界：GitHub Trending/Explore作者README：固定SOP/审批/执行与Local两路径，现工具流程不替换；runtime/权限/交付核心未全核，固定审批或调度声明非可靠性证据，不占精选。https://github.com/Tencent/LoopForge
  reconsider_after: 2026-11-30

- id: h3-rubin-20261112
  reason: Archive轮换；SP4/C1暖短提示median0.866s与SP1DP4/C8 6115h median4.411s不同；MXFP8只DiT，GB300BF16Graph/streams VAE2.635→.213/端到端4→1.6。 复入：独立同质量广提示/并发SLO与完整资源成本。
  reconsider_after: 2026-12-17

- id: managed-selfhost-20261112
  reason: Archive轮换；private beta；server API/loop、worker工具、PG16持久化；worker自身不隔离shell，推理外部，trustlevel拆deployment，非本地模型。 复入：正式可得性、独立隔离对抗和运维成本。
  reconsider_after: 2026-12-17

- id: aicr-inventory-20261112
  reason: Archive轮换；1.2.0 pin1.6.2；CycloneDX证据等级，Ready不等运行，namespace optin不限制informer读；1.6.1 CPUonlyPending性能非GPU1.6.2，默认unsigned/provenanceoff。 复入：独立真实GPU开销/漏报、权限与来源验证。
  reconsider_after: 2026-12-17

- id: prism-pldi26-20261113
  reason: Archive轮换；2025-11-14v1/PLDI2026Distinguished官方核；Zenodo135328B MD5核对且静态读core/tests/codegen。perspective/Bundl保证compute资源契约，不保证race/越界/deadlock。scan距CUB7%/H100square距cuBLAS15%作者，artifact4090非论文4070Ti。 复入：独立构建/性能、形式与实现对应、完整race/alias及多GPU/新架构。
  reconsider_after: 2026-12-17

- id: deepseek-app-apis-20261113
  reason: Archive轮换；三协议服务端工具循环/文件URL/安全及独立语音；块/加密字段原样回传，demo本地存储不等不传服务端，非底模更新。 复入：独立检索/延迟/总成本与协议失败恢复。
  reconsider_after: 2026-12-17

- id: qwen4-preview-20261111
  reason: Archive轮换；11-11T10→11-25T24 BJT TokenPlan-only预览；1M/393216思考+回答共享预算、preserve_thinking/专用endpoint。没有完整能力速度独立证据，不能推领先/GA。 复入：正式可得性、完整能力质量成本与迁移验收。
  reconsider_after: 2026-12-17

- id: inkling2small-20261112
  reason: Archive轮换；594B17B/1M文本图像无音频，Apache2权重NVFP4500GB/MXFP8800GB；GQA6packing decode15.1→4.8ms作者。630TP4与TP8长前缀高命中区分，HLE默认自判/NIAH UUID范围。 复入：独立同harness能力/总成本、完整低bit服务与长上下文泛化。
  reconsider_after: 2026-12-17

- id: 2610.09093
  reason: 11-20增量复评：作者abs当前v1（Tue, 6 Oct 2026 20:47:54 UTC (2,213 KB)），摘要/修订增量与投入优先级复评，未进行新的完整核心/强baseline或独立复跑，不提级。保留边界：OpenAI News11-15客座文→原abs核10-06v1候选lattice StandardModel，63页伴随/Lean及补充资产入口；有限格点、admissibility、reflectionpositivity/continuum边界未完成专家级深核，不凭重大科学声明入选或称独立验证。
  reconsider_after: 2026-11-27

- id: hf-cli-20261026
  reason: 11-20增量复评：原HFteam10-26CLI全文可得，共享Xetcache按文件去重、Jobs/Buckets/Sandbox界限保留；具体固定版本core/cache迁移与独立隔离未完整核。当前新模型/隔离主路径优先，不作仅凭汇总的新推荐。 既有结论：HFteam作者原10-26全文本轮列表补漏：共享Xetcache跨repo去重、Jobs重试/UV与Bucket/Sandbox；摘要/API例子核，具体固定版本核心/旧cache迁移和安全隔离未深核，先候选，不扩Community全量源，不推进HF旧cursor。https://huggingface.co/blog/huggingface/whats-new-in-the-hf-cli-and-huggingface-hub-librar
  reconsider_after: 2026-12-04

- id: nemotron-science-20261117
  reason: 11-25复评：旧NVIDIA原URL本轮再次404，未补齐当前可核同一原文；访问失败不等无更新。已有CSV/Tanimoto reward与SFT/RL token/split边界保留，需恢复旧文或作者仓数据入口后续核。 既有结论/复入条件：NVIDIA BJT17T00文初筛：NeMoGym实验CSV/firstsubmit Tanimoto reward与RL配方可读；SMILES相似非真实代谢有效性、SFT/RL百分比与token预算口径待，完整数据split/污染/独立外推未补，本轮无采用需求不占精选。https://developer.nvidia.com/blog/post-training-nvidia-nemotron-to-increase-accuracy-in-your-scientific-domain/
  reconsider_after: 2026-11-28

- id: 2611.18482
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Fri, 13 Nov 2026 17:54:28 UTC (563 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。 既有边界：MMFlash作者摘要初筛：视觉依赖与接受率分组、加权draft训练/sparseattention；lossless分布与多模态端到端成本/公平强baseline及代码待核，0–7天观察。
  reconsider_after: 2026-11-30

- id: 2611.06866
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Wed, 4 Nov 2026 18:20:41 UTC (93 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。 既有边界：GH-AWTrace摘要：25k workflow/4.1M run/563k非空日志，retention与partialobservations限制；资产许可/覆盖和run成功vs业务终态待核，不凭规模推荐。
  reconsider_after: 2026-11-30

- id: 2611.13509
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Tue, 10 Nov 2026 03:29:29 UTC (283 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。 既有边界：MobileAI Factory摘要：10task4Android/真实手机测量/27模型搜索，选模与unseen划分/成本/隐私核心待核，初筛不升级。
  reconsider_after: 2026-11-30

- id: 2611.17955
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Fri, 13 Nov 2026 09:44:48 UTC (782 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。 既有边界：WebArenaPro摘要：300task20selfhostapp，多模态/可复现环境；62.3%含harness/不同模型条件，完整oracle与冻结数据/预算待核，0–7天观察。
  reconsider_after: 2026-11-30

- id: 2611.12068
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Mon, 9 Nov 2026 08:43:21 UTC (1,348 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。 既有边界：MIRIX2作者摘要：六类memory和provenancehypergraph、explicitretrievalbudget/AutoDream；训练和评测预算/完整复现核待，不因QA分数/下载升级。
  reconsider_after: 2026-11-30

- id: 2611.07226
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Wed, 4 Nov 2026 23:30:41 UTC (1,142 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。 既有边界：LoopbackTransformer摘要：深度memory/readupdate分离、191M–3B/等tokens和executeddepth；attentionmemory/time/强loopedbaseline和独立结果待，初筛。
  reconsider_after: 2026-11-30

- id: deepseek-rubin-20261112
  reason: Archive轮换；11-12T09UTC补报；1.7M含cachedinput不是新生成、固定DSpark/局部DEP模拟分开。MooncakeKV DRAM/HBM实验池与NVLink Engram分片/leastuncached路由。PR66552 TP1PP1IMEX/noreload/group重启边界。 复入：独立真实机柜质量/SLO/成本、池故障与正式支持。
  reconsider_after: 2026-12-18

- id: nvidia-snapshot-20261110-reviewed
  reason: Archive轮换；11-10原文补核；单节点多GPU/同GPU驱动兼容，3.6–42.7s排image/provision；MUST quiesce/restore order与SHOULD warm/park分开，非活跃KV会话自动恢复。 复入：独立跨存储/真实故障与多节点实际交付。
  reconsider_after: 2026-12-18

- id: cuda-oxide04-20261111
  reason: Archive轮换；正式11-11，fixedtile LTOIR/Tile13.5与parametricprovider libNVVM；ReLU示例/guide支持状态有滞后，unsafe/ABI/同步义务不消失，未运行。 复入：独立跨caller/hardware、完整ABI与同步验证。
  reconsider_after: 2026-12-18

- id: miles020-20261112
  reason: Archive轮换；原0.1top-p/scorecentering/FT不冒充新增；token-space同processor/actorargs、Future失败传播，nativeMultiLoRA/typedconfig/outputstore；Muse4层CI/M3十步/M3.1四层/Trainiumsoon分别限。 复入：独立长训/恢复、全模型与跨后端验收；checkpoint/指标/默认值迁移。
  reconsider_after: 2026-12-18

- id: llama100-20261113
  reason: Archive轮换；UTC11-13T10:20正式、团队14:05文；API/ABI major边界，deprecated35/NextNheader迁移；新增KV/MoEcache不等统一速度或全后端成熟。 复入：下游ABI/模型回归、正式包与独立性能。
  reconsider_after: 2026-12-18

- id: 2611.09825
  reason: 11-25复评：作者abs仍11-06v1，BitDecoding-FP4错误来源与B300限定peak口径保留，完整SLO/准确率/强低比特baseline及核心未全核，继续观察。 既有结论/复入条件：BitDecodingFP4作者摘要：dual-residual Q/probability underflow/K outlier与B300两模型2.4–3x peak；完整并发SLO/accuracy与RL rollout长期语义、代码核心/公平低比特基线待核，观察不凭摘要升级。
  reconsider_after: 2026-12-02

- id: 2611.20882
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Mon, 16 Nov 2026 10:52:59 UTC (1,758 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：AccelerateBench摘要32CPU任务/16model+harness/独立终态verifier，编译运行设置可大幅改变相同源码速度；对C++系统价值高，完整任务预算/verifier/保留计算与强基线及实现待核。
  reconsider_after: 2026-11-30

- id: 2611.20404
  reason: 11-25复评：作者abs仍11-16v1，latentfeedback需同compute/unique-data/调参比较；有限grid不能外推大模型，未取得新独立核心和训练证据。 既有结论/复入条件：LatentFeedback摘要：60–271M缩放/778M留出预测，等compute和unique-data多epoch对照；48%/47%为限定grid，完整调参预算/代码与大模型外推待核。
  reconsider_after: 2026-12-02

- id: 2611.21003
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Mon, 16 Nov 2026 12:28:03 UTC (3,453 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：K2Horizon摘要称0.9B至375B-A23B六模型、22T语料/阶段checkpoint/infra全开放，MoVA/softplusgate/Uno；原始资产可运行性、数据许可/来源、等预算强基线与独立证据尚未核。作为major release detector优先候选，不能凭fullyopen声明精选。
  reconsider_after: 2026-11-30

- id: 2611.21072
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v2] Tue, 17 Nov 2026 15:05:02 UTC (21,386 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：SageS2.1Flash题名但当前abs正文自称S1.5Flash320B；科学编码器/工具学习资产、版本身份和评测预算待核，先解决原始版本不一致，不据代理分数推荐。
  reconsider_after: 2026-11-30

- id: 2611.21584
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Mon, 16 Nov 2026 18:54:07 UTC (710 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：CertiSum摘要MXFP4证书/uncertified精确重算/布局无关累加；200stepQwen3-8B和跨vendor bitwise声明需核完整精确范围、fallback比例/开销与实现和独立证据，0–7天观察。
  reconsider_after: 2026-11-30

- id: 2611.21273
  reason: 11-23增量/优先级复评：原作者abs修订/摘要与投入优先级增量复评：[v1] Mon, 16 Nov 2026 15:40:43 UTC (5,060 KB)；未重新完成核心/强baseline/独立实验全评，不提升质量成熟度。 既有边界：CAEBench摘要80solver任务/12模型、少量公开case→heldout边界几何材料；当前系统/科学学习价值高，完整oracle、PDE数值误差/终态泛化和强baseline/预算待核。
  reconsider_after: 2026-11-30

- id: 2611.21541
  reason: 11-25复评：作者abs仍11-16v1，93task9model2511episode与95%区间的声明保留；未完成flawed simulator真值/oracle、预算划分与独立代码核验。 既有结论/复入条件：SciResearchEval摘要flawed simulator与95%interval proper scoring，93task9model2511episode；真值/错误物理类型、划分污染和预算/core尚待，不能把声明校准当独立实证。
  reconsider_after: 2026-12-02

- id: 2611.20935
  reason: 11-25复评：作者abs仍11-16v1，50公开Razavi题/73模型/LLM rubric评审；参考答案污染和judge可靠性未全核，不能替代模拟器终态正确性。 既有结论/复入条件：RazaviBench摘要50题73模型、GPT6Luna rubric judge；公开参考污染、judge可靠性与真正电路仿真终态不同，EDA相关不提质量，完整oracle与资产待核。
  reconsider_after: 2026-12-02

- id: 2611.21216
  reason: 11-25复评：作者abs仍11-16v1，trellis存储+MX低精度计算需同时核质量、dequant/attention真实成本；未完整审查核心与强baseline，不凭KV压缩升级。 既有结论/复入条件：MiSTiQ摘要trellis-coded storage/MX低精度计算，KV容量与真实decode dequant/attention成本需分开，公平基线、代码/长上下文精度与独立证据待核。
  reconsider_after: 2026-12-02

- id: openai-science-survey-20261116
  reason: 原11-16页：1819科学家580k+messages、251自愿问卷，1.9x是自估非因果生产率，98%预期非已完成发现。当前缺直接系统实现/可迁移验证，暂不投入；扩学者Plus项目不作个人Codex额度公告。
  reconsider_after: 2026-12-02

- id: openai-csam-classifier-20261116
  reason: 原公告与modelcard可读：CLIP+3层MLP、PDQ去重仍同人系列leak风险，离线/线上分布及条件精确度不同；APIscore仅风险信号，48%少flag非recall普增。无当前内容安全系统采用需求，不为官方身份占精选；未访问敏感图像。
  reconsider_after: 2026-12-02

- id: alwayson-guide-20261113
  reason: Archive轮换；作者五primitive架构建议，有限run+持久inbox/timer/memory/permission/outbox；单worker去重与deferred保存，不等exactlyonce或提供完整runtime，事务/副作用恢复为实现责任。 复入：公开核心/故障注入与独立可靠性/通知噪声。
  reconsider_after: 2026-12-19

- id: cublas-ozaki2-20261114
  reason: Archive轮换；CTK13.4.2 CRT整数GEMM数线性/2M复矩阵；ADP回原生与fixed32不同。DGEMM5.5/3.9x非CCSD2/1.4x。文档workspace/repro/InfNaN，官方dynamic示例offset-8不是默认FP64准确路径；全部作者。 复入：独立误差/强抵消/动态范围/全应用及分配成本，固定精度与回退口径。
  reconsider_after: 2026-12-19

- id: dgx2-glm53-20261114
  reason: Archive轮换；2GB300 TP2/CX8 RDMA/464GB NVFP4，98K FP8KV+MTP4+prefix；C1/16/32总107.4/607.8/385tok/s，输出含思考。清单sizehash非文件内容hash，health非RDMA证明，参数和数据重复范围限定。 复入：独立同质量/SLO/完整权重与网络回退、真实任务并发。
  reconsider_after: 2026-12-19

- id: cudla-python-20261114
  reason: Archive轮换；cuda-bindings13.3 hybrid，TensorRT生成DLAloadable后libcudla运行；GPU注册/stream/descriptor/cleanup为核心，runtime standalone未支持与buildDLAStandalone不同；非通用网络节能证据。 复入：独立完整异构pipeline质量/延迟/能耗、扩展mode。
  reconsider_after: 2026-12-19

- id: trtedge012-20261114
  reason: Archive轮换；正式BJT11-14T07:42；IFB mixed按层SM/compact支持，默认逐请求/singleCohort复现，guided隔离；Safety初始非认证，ABI3/extras/cache迁移，FP8KV非OrinFP8算。 复入：独立同模型SLO/数值稳定、QNX具体资格与功能安全证据。
  reconsider_after: 2026-12-19

- id: claude-verification-20261116
  reason: 原官方16日verification全文：basebranch REVIEW规则/按commit核验、39项diff trigger与隔离tuning/test、分层raw/verified/finalrecall；为团队方法复盘，缺公开完整harness/独立效果量。当前两A级/真实core优先，不为90%AI代码自报占精选。https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
  reconsider_after: 2026-11-26

- id: claude-chaos-20261117
  reason: 原17日工程复盘初筛，9月Docs staging chaosloop+telemetrylegibility，2Brequests60errors为团队总体口径，负载/独立审计与归因全核待；成本与运行阶段不能由headline推生产可靠性。https://claude.dev/blog/chaos-loop-claude-docs-launch/
  reconsider_after: 2026-11-26

- id: nvidia-dft-20261118
  reason: 原18日DFT技术文初筛，kpointbatching/mixedprecision/Daviator，22x/75%对CPU/projectedOMat24口径与实现许可/数值精度完整核验未完成；当前无VASP采用需求，不凭GPU数报效益。https://developer.nvidia.com/blog/tackling-gpu-bottlenecks-in-plane-wave-dft-with-k-point-batching-and-mixed-precision/
  reconsider_after: 2026-11-26

- id: cosmos-cdf-20261119
  reason: BJT19T01原文方法初筛：五blueprint/sixskills/orchestration，two prompts含部署/环境前置和数据评估；60x/45x为作者工作流，不等下游模型质量提升。完整版本/core/独立物理质量/全成本待核，未部署或执行外部skill。https://developer.nvidia.com/blog/build-training-ready-physical-ai-datasets-with-two-prompts-in-nvidia-cosmos/
  reconsider_after: 2026-11-26

- id: rumble2flash-20261118
  reason: 原18日ASR发布初筛0.5B/GOLD跨tokenizer蒸馏，7000RTFx为充足batch吞吐非任意单音频时延；当前无ASR采用需求，完整质量/资产与独立测试待，不自动把外部团队HF文章当HF Tier1。https://huggingface.co/blog/rumble-2-flash
  reconsider_after: 2026-11-26

- id: 2611.17621
  reason: 11-25复评：完成v1/v2当前可读HTML逐句diff：仅日期/版本头与作者名单有差异，不能据此保证PDF/全部源码无改动。核80候选预算、50方案软目标且无硬token/墙钟上限，结束后五次复测无反馈不算独立搜索；正确性依任务脚本，八轮三warmup、五次msprof设备kernel时间。README当前中文，native/bare分开，STS口径/冻结oracle核心与独立NPU复跑待；不把kernel收益外推整训。 既有结论/复入条件：AscendGYM作者摘要：成本感知Ascend kernel优化、真实workload；正确性oracle/计时隔离/agent预算和完整核心待核，观察。
  reconsider_after: 2026-11-28

- id: 2611.15671
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Wed, 11 Nov 2026 16:15:08 UTC (26 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。 既有边界：量化比较噪声floor作者摘要，engine/restart/batch/kernel与位宽影响分离，两decision模型不能外推所有LLM，预注册/逐样本与完整质量成本待核。
  reconsider_after: 2026-11-30

- id: 2611.21421
  reason: AuXSpec作者摘要：可执行postcondition帮助autoformalize，语义忠实和形式可证仍分开，完整oracle/资产与强baseline待，观察。
  reconsider_after: 2026-11-26

- id: 2611.23026
  reason: TPHC摘要TP分组hyperconnection更新，通信/精度同预算强基线与核心待核，不凭吞吐峰值精选。
  reconsider_after: 2026-11-26

- id: 2611.22563
  reason: CADMAGEDDON摘要本地CAD重建；几何精度/拓扑和真实工程可编辑性、当前GPU/显存成本与完整资产待核。
  reconsider_after: 2026-11-26

- id: 2611.22565
  reason: MillBill摘要machining几何反馈，仿真与真实刀具/工艺安全分开，完整oracle和工具成本/资产待，观察。
  reconsider_after: 2026-11-26

- id: 2611.22115
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Tue, 17 Nov 2026 02:58:31 UTC (8,023 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。 既有边界：TeleChat→Xing4摘要Ascend训练infra/openartifacts身份需核，不扩中国Tier2全源，完整代码/模型卡/训练数据与强基线预算待，初筛观察。
  reconsider_after: 2026-11-30

- id: vllm-async-kv-perstep-61725
  reason: Archive轮换；11-10合main，默认None、experimental。perstep限制启动速率，inflight限制持有量；分队列防local阻塞，满batch仍需cap。真实CPU单步174.3→5.8ms非GPU收益，16DP尾部为模型，组合无E2E；旧460→516K同时含其他修复。 复入：独立真实同SLO/到达流端到端、内存/等待、正式tag覆盖。
  reconsider_after: 2026-12-20

- id: vllm-draft-eplb-61395
  reason: Archive轮换；11-13合main；permodel专家统计与重排、draftR继承/最小整除/显式拒绝、DSpark多副本权重loading修复。ElasticEP拒绝/单rank条件，target59611依赖；GSM8K0.902非全长上下文，62009组合收益不单归此项。 复入：独立draft/target消融、完整稳定tag与并发质量，CSA2/FP4KV分开。
  reconsider_after: 2026-12-20

- id: pldi25-tree-borrows
  reason: Archive轮换；PLDI2025 Distinguished，2025-06旧文补读。树tag/Reserved/Unique/Frozen/保护与动态范围；29990crate674748tests过滤460182，BorrowUB6568→3023非安全提升，31新增。Rocq/Simuliris证明有激活写/并发边界，Miri实验资产核，未独立构建或复跑，非最终Rust规范。 复入：独立证明/实验复跑、race/noalias完整对应、Rust采用实质变化。
  reconsider_after: 2026-12-20

- id: qwen4-api-20261116
  reason: Archive轮换；11-16中文上架记录正式qwen4-max；北京10/30元每M、新加坡不同，1M上下文/131072非思考262144思考输出；preservethinking密文原样回传、5m/1h缓存；不支持batch/调优/自行部署，不凭文档推预览相比质量速度。 复入：正式对预览独立质量、速度/成本/多轮tool评测。
  reconsider_after: 2026-12-20

- id: health-cua-20261116
  reason: Archive轮换；325safe99%和646helpfulness93%分母不同；HAB94.3/91.8是rubric非任务成功，Luna8.5美分/最大effort；135task/1698subtask/4GUI混合verifier。CVS公开discovery→code runner/evidence可读，非全部生产可靠性。 复入：独立分项/SLO/有害动作全评、冻结数据与公平成本；CVS恢复和终态业务验收。
  reconsider_after: 2026-12-20

- id: embedded-assessments-20261113
  reason: Archive轮换；11-18原页和列表现标11-16，订正11-17日报所写11-13；保留原条目ID和首次报告日期。四机构访问范围/指定RLrun与监控后续协议、独立发表删节和延迟的判断不变；无新已完成认证。 复入：实际公开结果、访问/争议和范围变化。
  reconsider_after: 2026-12-20

- id: mlperf-training61-20261117
  reason: Archive轮换；BJT17T00:00；同1024GPU DS4.14vs8.03min，GRPO10.44vs13.78；原MLCommons系统/日志资产核Hecate256x4GPU/ConnectX8，不把概述CX9套该配置。97%限定负载，2.4x更新软件unverified不替代正式1.4–2x。仅一份原日志静态核非全套重聚合/复跑。 复入：独立聚合复现、正式更正、真实功耗/成本与其他workload。11-18原文新增8GPU三任务软件重跑表，仍unverified；未改变正式提交与后续重跑分开的原判断，不重复精选。
  reconsider_after: 2026-12-20

- id: mlperf-endpoints10-20261117
  reason: Archive轮换；BJT17T00:00；Kimi>10x是最低50t/s/user下不同并发最佳TPS/provisionedKW；32vs48accelerator、1024vs48queries；TTFT与匹配并发3x另一组。Rubinprovisional、GB300verified；不能当同GPU或实测能耗。 复入：MLCommons最终验证、质量/SLO/实际功率/同配置对照。
  reconsider_after: 2026-12-20

- id: daisyrose27b-20261118
  reason: 11-24增量复评：原RadixArk18日全文可得，1200task/18d144H200与TB4.1作者5.6→12.0仍原口径；非HF团队Tier1。完整固定模型卡/checkpoint/core与污染及独立成本尚未补全，不以当前热度升质量。 既有边界：RadixArk原18日HF Community全文：Qwen3.8-27B后训1200tasks/18d144H200，TB4.1作者5.6→12.0，BF16/FP8/NVFP4Apache2资产声称，Miles/AgentENV训练infra。完整card/checkpoint与固定code/heldout/成本未全核，非HFteamTier1；先候选https://huggingface.co/blog/RadixArk/daisyrose-27b-pushing-the-frontier-of-post-trainin
  reconsider_after: 2026-11-27

- id: finetune-time-20261118
  reason: DharmaAI原18日Community全文272H200SFT/7382GPUhours，CatBoost五折R2.98/MAE1.71h对FLOP.31/12.41h；全paper/features/hyperparameters仍comingsoon，单硬件随机split不当跨时间/租户分布迁移。https://huggingface.co/blog/Dharma-AI/predicting-fine-tuning-time
  reconsider_after: 2026-11-27

- id: 2611.14848
  reason: 11-24增量复评：作者当前摘要/修订增量复评：[v1] Tue, 10 Nov 2026 23:58:36 UTC (2,263 KB)。未完成新的完整核心/强baseline/独立复跑，保留原质量与缺证边界。RAM/VRAM统一池与phase/graph paging是作者方法；1.97x端到端/2.40xTTFT/1.61xdecode口径分开，独立内存峰值/SSDIO/质量与核心仍待。 既有边界：Tideway摘要：消费机MoE三级内存、RAM/VRAM统一池、prefill/decode分phase与CUDAgraph，原作者摘要已核；完整core/同预算memory峰值/SSDIO和质量强baseline未全核，不将HF热度或phase设计直接A。
  reconsider_after: 2026-11-30

- id: 2611.23257
  reason: StatePortal摘要61deepstate任务/10apps与state+visual双oracle，read-only源码hook可直接输target动作，与纯pixel比较能力范围不同；作者assets链接待core/独立oracle校准和完整结果深核。
  reconsider_after: 2026-11-27

- id: 2611.23388
  reason: QDA摘要agent PTQ搜索，隐藏推理traceKL代理+长generation检循环，64GPUh/search；library/eval/harness仍willrelease，完整质量/污染/部署kernel与成本待，不以相对accuracy恢复率当绝对。
  reconsider_after: 2026-11-27

- id: 2611.24681
  reason: DrawScore作者摘要三正交工程投影/饱和curve penalty减少小孔位误差被IoU稀释；代码链接需核core，遮挡/拓扑和真实制造验收、强baseline及RLreward投机待；新论文默认观察。
  reconsider_after: 2026-11-27

- id: 2611.24733
  reason: CriticNPU作者摘要Roofline mechanisticcritic在线校准、prefill/decode瓶颈和仿真预算；NeurIPS2026accepted为作者声明非奖项，完整simulator真实性/搜索预算/核心与独立验证待，观察。
  reconsider_after: 2026-11-27

- id: lldb-fortran-20261116
  reason: Archive轮换；页面Nov16非URLSep7；TypeSystem静态DWARFexpr+syntheticchildren运行descriptor形状；作者全分支可读，218269Closed非Merged、109119Open；framevariable非完整表达式，未构建。 复入：真实主线/新替代PR、完整类型和表达式、独立多compiler/DWARF测试。
  reconsider_after: 2026-12-23

- id: llama-ci-buckets-20261116
  reason: Archive轮换；Nov16作者复盘：PR选jobs/master完整，master写PR读ccacheBucket，HFJobs临时runner仍GHA编排；初始27699Aug25合/UnixccacheCUDA不当全矩阵。jobs-actionsBeta，缺统一前后全成本，不承诺speedup。 复入：固定commit全矩阵/权限与cache身份审计、独立全成本和尾延迟。
  reconsider_after: 2026-12-23

- id: hf-openrouter-20261116
  reason: Archive轮换；原11-16发布，语言模型改OpenRouter/同调用fallback，自带providerkey取消统一HF账单；图音视频原路径。稳定UUID会话header/cache核。46/16.9/16.3来自OpenRouter10-28实验非HF迁移独立收益，原实验平均成本+6%。 复入：HF迁移独立延迟/工具正确性/账单与provider数据流变化。
  reconsider_after: 2026-12-23

- id: tpu-small-rl-20261112
  reason: Archive轮换；此前漏报原11-12；107x为未调优6000s→最快56s，616→299受控阶段独立对齐，后期16K→4Kprompt/dataset/image变。最终57.9median/recipe56.94n18；device loop、RPA分块、KV逻辑失效分配分离，默认主路径保留。原PR2231/3102 diff、recipe387 11-13合/read_step_time静态核；当前recipec28166ca7+三pin异于文章v0.2.6，未独立跑。 复入：长期收敛/独立同环境对照、跨模型硬件和固定版本完整成本；不能把107x当纯kernel因果。
  reconsider_after: 2026-12-23

- id: modular-device-graph-20261116
  reason: Archive轮换；原11-16复盘10-26至28活动，26页原slides文本完整；is_device_graph→MGP分区/依赖/缓存create/replay→Mojo builder，多设备稳定slot；40%是构图非steady inference。公开材料与原型/开放路线区分，未完整审计核心/独立构建。 复入：固定核心路径、后端与多模型全评、真实构图/稳态分项独立对照。
  reconsider_after: 2026-12-23

- id: slurm-hres-20261118
  reason: Archive轮换；BJT18T01:00执行中发布；HRES25.05beta与26.11插件分开，原链接release为RC1非稳定。QRMI异步acquire/revoke/epilog/maintenance原Lua关键路径静态读，真实backend测试作者口径；QDMI仅准入不同。原文和配置不等QPU加速或独立生产可靠性。 复入：正式Slurm发布、RC清理/凭证边界修复、独立故障/取消/迟到预留压力验证。
  reconsider_after: 2026-12-23

- id: cupotential-20261116
  reason: Archive轮换；BJT17T06:30；作者2–3+x为整合force/integrator/barostat限定体系，非单kernel。公开sample静电收敛fp64参考与LJ同cutoff参考分开、warmup500/timed3000，静态核。EA experimental CAPI；Apache插件与NVIDIA专有runtime/header分开，不称全核心开源；无独立复跑。 复入：稳定API、许可/实际支持条件变化、独立数值/能量漂移与同模型端到端成本。
  reconsider_after: 2026-12-23

- id: gpt62-20261117
  reason: Archive轮换；原公告17日本轮新露补充，Astra专业任务与token效率、Sol同价；API原md核1.05M总/922k输入/128k输出，文本图像入文本出/工具功能非原生音视频。A8/.4/40与Sol2/.1/10，>272k整请求费率和模式不同；prefix改动可丢reasoning。系统卡Blocker22.28vs11.09且Codex提示不自动给API；High自改进评级非自主递归证明。 复入：独立同harness/effort/预算质量成本与速度、受阻披露干预、实际应用及版本变化。
  reconsider_after: 2026-12-23

- id: flydsl-monokernels-20261118
  reason: Archive轮换；Nov18新复盘，60397原API10-10合；persistentgrid/epochmailbox与GPUscope/systemscope、K1/K2/跨rank数值顺序原diff/固定front静态核。TP2同节点C1 P90 318.1→429.1但全吞吐1.04–1.16x/TTFT不变，历史baseline/合成acceptance另记。默认off、perstep专用失败回原forward/FFN-only恢复allreduce；MI325权重170vs99GiB与宽度边界。未独立跑。 复入：独立同节点/同镜像多并发质量成本，TP8完整accuracy、其他模型/硬件覆盖与正式发行边界。
  reconsider_after: 2026-12-23

- id: sparse-codesign-20261118
  reason: Archive轮换；BJT18T01:30；indexer仍扫N，G=QH/KH与D共享tile，约200row为指定kernel非通用常数。CR减工作不改强度，block改善访存需质量约束；FlashInfer7325原API11-05已合非新代码发布。作者参数扫描不等端到端/跨硬件独立收益。 复入：固定硬件kernel/bench资产与同质量整层/全模型独立验证。
  reconsider_after: 2026-12-24

- id: hf-moe-stream-20261118
  reason: Archive轮换；HFteamNov18原文+README及50717原API/diff静态核，仍OpenPOC；slotpool复用groupedmm不逐expertloop，单设备/一次请求，cachebudget不含全部staging/uncached。Qwen51GBngram另走盘/模型专用Metal包；13.9vs14.8为指定GGUF/M5/greedy等配置，不拼旧量化结果或称稳定Transformers支持。 复入：主线API合入、完整低bit质量、长上下文/多请求与独立峰值RAM/SSD寿命和吞吐成本。
  reconsider_after: 2026-12-24

- id: openshell019-20261118
  reason: Archive轮换；BJT18T03:12正式0.1.9；5522于13日合，planner对private literal要求exact/allowed_ips，DNS合约不以wildcard作隐式授权；四文件负例静态核。GoSDK迁出/PG010索引阻写升级代价另记，无完整独立安全审计。 复入：独立网络契约/映射地址/取消与多租户测试、正式修复后续与迁移行为。
  reconsider_after: 2026-12-24

- id: gemini4-neon-20261118
  reason: Archive轮换；18日发布20日补充；原文/10页modelcard/5页method原PDF完整提取核。high任务价较Carbon-32%与xhighAA61分分开；SWE-sweep12.8→39是harness/subtaskweighted非全pass。1M总/64K默认同步/后台1M不叠加；3/.15/15对Sol单价+50%不代表成功成本。cyberFairwind后续推出，安全全报告待。 复入：独立同harness/effort/预算完成率、全成本/延迟，模型card/安全报告和API契约修订。
  reconsider_after: 2026-12-24

- id: 2611.27196
  reason: EDAGoat作者摘要：五GPUEDA工程/55电路，OE更快不必正确，MV全公开隐藏输入硬门槛使DeepSeek合格7/15或6/15到13/15；完整core/hidden隔离/同预算与独立验收待，新论文观察。
  reconsider_after: 2026-11-30

- id: 2611.27233
  reason: LRSA摘要：时间bucket增量索引/分组pagedretrieval/固定候选共享；完整构建成本/质量与强DSA基线/核心待，不凭少搜索等同端到端收益。
  reconsider_after: 2026-11-30

- id: 2611.27973
  reason: MemOnce摘要：末层压缩memory动态解码KV/跨层一次sparse索引；1313x为作者指定cache口径，质量/全成本与强基线/core未全核，新论文观察。
  reconsider_after: 2026-11-30

- id: 2611.27559
  reason: RFIC pixelated passives摘要：八GA+五random布局及七debugcase，16%频移与五次EM预算；完整资产/隐含约束/泛化和强基线待，非已能取代EM。
  reconsider_after: 2026-11-30

- id: qwen-captioner-20261123
  reason: 百炼中文更新23日新增音频captioner，原列表描述全要素转写分离；当前独立质量/延迟及具体技术正文未全核，暂无采用需求，非仅上架即精选。
  reconsider_after: 2026-12-01

- id: openai-chip-20261118
  reason: Archive轮换；18日原文补充：Jalapeño标准cell向量13%/矩阵10% siliconbringup与AMDGPUIP最高14%PPA分开，不是整卡吞吐。公开RISC-V仿真/Yosys几何IPC×freq、面积16x门槛/归一best，spec省功能影响，不能冒充production签核。 复入：生产原始设计/独立验证、同功能紧面积与物理综合后时序、完整搜索成本。
  reconsider_after: 2026-12-25

- id: genie4-20261118
  reason: Archive轮换；18日原文补充Ultra逐步开放，nativeaudio/中途prompt编辑；3min/panorama/worldchaining明确Genie3，Pro候补非同可用，未交付通用API/权重；相机latency/physics/audio/statepersistence仍研究局限。 复入：开放API/权重或可复现控制/物理基准与独立长时状态验证。
  reconsider_after: 2026-12-25

- id: openai-consistent-standards-20261021
  reason: Archive轮换；原10-21公告+现行正文Effective11-20核；模型访问中介事先批准与仅应用集成功能例外区分，替代模型训练材料/奖励/筛选限制及Agreement例外、benchmark许可边界。生效日不当新公告/SafetyIDs接口交付。 复入：正式实现/伙伴执行范围或政策条款实质变更。
  reconsider_after: 2026-12-25

- id: codex-sandbox-20261118
  reason: Archive轮换；18日技术文与固定ac784eb源码bwrap/seccomp/proxy_routing/seatbelt静态核，命令宿主OS约束非容器主路径；mountorder/readvisibility、proxyonly网络namespace与hostbridge、seccomp/nonewprivs时机分层，macSeatbelt不同。公开main不当桌面托管同revision；未运行/完整安全审计。 复入：正式版本映射、权限/路径/FD/网络契约新修复或独立完整测试。
  reconsider_after: 2026-12-25

- id: daqiri-20261120
  reason: Archive轮换；BJT20T01技术文，v2026.11.00正式UTC11-10T16:04旧发行。ibverbs默认；hw reorderConnectX7+与directpoll均可选/默认仍软件和indirect。IGX单host200GbEcabledloopback三轮GPU64Bp99direct3.12vs4.95us/8000B198.4Gbps；500Gbps不同microscopycase，非统一加速。 复入：独立跨平台/真实分析回路全成本、缺包/timeout/动态队列正确性及正式重大变化。
  reconsider_after: 2026-12-25

- id: dynamo-parser-20261120
  reason: Archive轮换；BJT20T00:30新教程非repo新开源；66cb0ae固定unifiedmod/hermes/sharedinput/GOLDEN静态核。finish vs confirmedgrammarEOS、reset索引、provisional不授权、rawJSON保真与quote-policy；0.10.3文章vsREADME0.8.4需固定版本。跨chunk/linear tests作者资产，未本机运行/完整速度内存或serving资格。 复入：版本对应/CPU独立回归与线性资源、backpressure/取消、实际模型servingadapters完整资格。
  reconsider_after: 2026-12-25

- id: jagged-frontier-20261118
  reason: Archive轮换；18日内部观察：2–4h任务23→46/4–8h13→35估计无人工成功，监控79/serving代码25，类别与任务选择变化非RCT。5.7agent8hworkdays为并行时间，自报资源交换非实际效率实验/自主科研证明。 复入：独立因果评估、同任务分布success/cost和真实研究产出验证。
  reconsider_after: 2026-12-25

- id: inkling-mini-20261123
  reason: Archive轮换；Thinking Machines 于 11 月 20 日发布开放权重模型，本期补报。原始模型卡给出 26.4B 物理参数、3.4B active；中间层重复计算后，有效 active 计算口径为每 token 5.4B。HF 博客约 3B、vLLM 约 3.5B 是概述，判断部署预算宜以原卡和实际执行路径为准。模型接受文字和图像、输出文字，上下文上限 1M；权重为 Apache 2.0，另列模型使用政策。原始模型卡。；24 层中前六层、后六层各执行一次，中间 12 层执行三次，共 48 次 layer visits。每次循环从前六层的同一输出开始，通过前一循环的消息和 rank-64 控制器调节 Q、K、V 与 MLP 输入，并非简单把上一轮最终输出再次喂入同一网络。它压缩的是独立权重数量，不是把 48 次计算消掉。；循环层的各次访问有自己的 KV 与短卷积状态。vLLM 把额外 pass 注册成独立缓存层，复用原有 cache manager；同时融合消息读取、控制器投影与 RMSNorm，减少细粒度 launch。FP32 gated merge 保留参考数值规则，不能为了算子融合随意改变数据类型或 FMA 约定。vLLM 架构、融合与对照。；可调循环次数属于另发的 TML-d24-varloop-research 研究 checkpoint，固定 Mini 不接受这些覆盖参数。该研究版本在单 GB200、TP1、4K context、仅 forward 的作者测量中，batch1 的一／二／三 pass 为 1.51／2.67／3.85ms；三 pass 共用 KV 后为 3.86ms。共享 KV 释放的内存少于减少 pass，因为卷积状态仍分开。DSpark 又依赖固定访问点，要求默认循环配置。不能把这张表当作完整请求延迟、任意硬件性能或固定 Mini 的可选档位。；能力上原卡 AA v5 为 20.1，与 Qwen3.8-27B 持平；Terminal-Bench 4.0 同为 5.6%，AutomationBench 则低于 Qwen。不同榜单使用不同 harness，不能把“同级领先多项”当作全面领先。HF 的视觉和编码演示有具体检查，但仍是有限样例；公开支持与作者数值对照属于 M1，尚非完整独立复现。；本地成本需要区分约 20GB 的混合 NVFP4／MXFP8 checkpoint 与运行内存。原卡支持 32GB 及以上 Apple silicon，并建议其他 GPU 约 32GB 以上显存；1M 上下文不意味着这些设备能满长运行。GGUF、 复入：关键实现/正式发行、评测口径或独立完整验证有实质变化；已报内容不因重现重复。
  reconsider_after: 2026-12-25

- id: minimax-h3family-20261124
  reason: 中文原24日H3 Family全文可得，1472衍生/148M下载及Fast/Highspeed/第三方Turbo等具体选项不等同配置质量与端到端速度证明；当前系统学习无采用需求，未核所有衍生完整资产，不按生态规模推荐。
  reconsider_after: 2026-12-02

- id: llvm-advisor-gsoc2026
  reason: LLVM Blog当前重现GSoC llvm-advisor/remarks，实际发布8月23日，不当今日新增；完整新技术正文/核心尚未深核，作为旧cursor范围候选待，不推进源。
  reconsider_after: 2026-11-28

- id: nvidia-science-per-joule-20261118
  reason: NVIDIA列表新可见18日旧文，原文可得但系统级science-per-joule需要科学质量/全成本与独立同任务证据；当前不据供应商汇总升级，旧日期保留，未闭合NVIDIA全部旧cursor范围。
  reconsider_after: 2026-12-02

# Maintenance Notes

- 2026-11-25（2026-11-25T01:11:01+08:00）：ai-2触发BJT00:58:43，25h11-23T23:58:43→11-25T00:58:43与逐源cursor并行。完整读取PROMPT20422字、ReviewState279694字并与24日快照一致，当日日报不存在；沿用现聊天用户手选模型/推理，无新聊天/任务/子agent，不改PROMPT。
- 2026-11-25 来源：46固定入口全尝试，知乎403保留未初始化，不据失败判断登录要求或无新增；动态页面不足和长期历史缺口继续保留。OpenAI Security新Shirudo→旧Hacktron范围闭合，vLLM新GR/ERNIE原正文→旧NVMe闭合，MiniMax置顶H3Image10日与24日Family/20日已报密码分析按真实日期处理；另MaskRay/Engineering/Modular/DeepSeekUpdates旧最新与本轮一致，共7闭合源刷新，其余39三字段不动。NVIDIA/Claude/DeepMind等只完成当前可见原文与局部候选，未伪称旧cursor全部闭合。HF当前新增NVIDIA/AllenAI为community非HF团队Tier1；LLVM旧GSoC按8月日期保留候选。
- 2026-11-25 核验：8入选按质量/重要性/效用分配篇幅，cuDSS深入，7B分档。cuDSS原长文/1.0 release notes/allocator例静态核，matching/pivot/NRBE与阶段成本、估计E2E和内存预算/依赖分开；GR生成3token而非输入3token，48批3warmup/K池/约束核；ERNIE单kernel/1Mindexer非端到端。Shirudo README/systemrequirements/threatmodel及upatch/attest入口静态核，新增U1/U11与官方confirmed/codepath标注分开，不给默认成功背书；未执行外部代码/内核/签名权限变更。Sirius pinneddevbench目录与计时/CSV/默认10TBDNF/成本排除项核。Quantum官方blog与论文版本/作者README分支/经典成本future核，未独立Leanbuild。
- 2026-11-25 复评：50到期逐项处理，7Active/Watch版本/当前资产增量与优先级复评，43Deferred按证据分别安排；不是50完整核心深评。PFLLM/vCXLgen/HHoudini PDF与23日同URL逐字节一致，其余PDF可得不当深审通过。AscendGYM v1/v2 HTML逐句diff仅日期与作者名单变化，80预算/无hardtoken、五次无反馈复测、八轮三warmup msprof设备时间、README中文与native/bare核，oracle/metrics核心仍28日续；不由HTMLdiff推PDF/代码无变化。Tokenizers2508原API仍draft/open未合。低效旧业务候选转12-25事件触发，会议初始回补/三篇作者资产仍最小待办且无成功cursor。40GH/Watch轻检均可得但release空不等无commit；OpenShell正式0.1.10触发升级/凭据/路由增量复评28日core续，OCR1.14.3维护不强荐，llama b1267x prerelease分开。arXivAI/LG/CL各前50、HFpapers、OpenReview/ACL、Explore/Trending已获取初筛，不据热度提升。Archive20轮换8保留结论与复入条件。
- 2026-11-25 监控/保存：Tibo当前公开线发现Business限时翻倍；X单帖403但Help两篇官方正文已明确Work/Codex与资格/五小时/旧工作区排除，活动日期未给时区。新事件首次提醒在全部保存后；Oct18以来历史未全闭合，仅更新公告/已提醒字段不推进monitor last_successful_scan，不兑换购买。最终HTML先写→目录/结构本地链接检查→原子状态，历史正文与PROMPT不改。CUA apps/browsers为空且Mac锁定，视觉核验未完成，结构通过不当视觉完成。


- 2026-11-24（2026-11-24T01:01:38+08:00）：ai-2触发BJT00:56:03，25h11-22T23:56:03→11-24T00:56:03；读取PROMPT20422字/ReviewState272170字完整，与23日保存一致，24日报不存在。沿用现聊天及用户手选模型/推理，无新任务/聊天/子agent，不改PROMPT。
- 2026-11-24 来源：46固定入口全尝试，OpenAI八分类原当前可见与旧历史缺口并行；News无新当前，Safety旧列表已到Sep16但全部旧正文/去重范围未闭合，保留。MaskRay22日迁移长文→旧cursor与vLLM23日NVMe长文→Inkling20日已处置，工程/Modular/DeepSeekUpdates原中文13日全家桶已14日报事件无新增可衔接，共5闭合源刷新，其他41三字段保留。Aliyun23日Live/Captioner新，Live原API计费与角色核精选、Captioner只候选；不能因局部已读推进整源。Seed/Qwen/ModelScope/混元等动态不足，智谱EOF；知乎403，当前CUA库存apps/browsers均空且Mac锁定，无法匿名浏览复核，不据403判断无新增/必登录，不绕过。
- 2026-11-24 核心证据：NVMe文章正文/附录全读，MoRIoverview/pureSSD/env及967原API/两文件diff/回归静态核；967UTC17日合，实验charxwu19原API仍Open，基准CRCoff/relaxed与production分开。GPUhit比例、含缓存prompt throughput/合成DSpark接受长、单次波动与容量/寿命推算分别写，Flash未NVMe与最大4.6TB保留。LLVM原22文全读+当前CommandLine.h/X86Options.td/242689原API与files，14日合/旧大写拒库选项及ReleaseNotes核，旧.rst404后files确认实际.md，不当正文。未编译/执行GPU或外部代码。两个A深于两个B。
- 2026-11-24 复评/发现：12到期逐项原摘要/修订与优先级复评，非12完整深评。AscendGYMv2明确11-20修订/48kernels/STS，25日继续完整diff；Nemotron旧URL404不作无新证据，25日续查；Daisy原Community/作者证据与Tideway状态保留缺core/独立复跑。40GH/Watch轻检，6个504入口保留失败，不称无提交；OCR1.14.2本地化/BOM识别不强荐，其他可得正式/alpha/nightly语义区分。arXivAI/LG/CL各前50实际标题、HFpapers与OpenReview/ACL/Explore/Trending可得初筛，四系统EDA重点候选原abs核并最小Deferred，默认观察。会议复评25日到期待办保留，未初始化成功cursor。Archive20轮换4保留旧结论/复入。
- 2026-11-24 监控/保存：Help usage/reset原文与Tibo当前公开线及官方定向检索，12月sharedtoken/既有Pro无5h及banked已提醒，当前app/Space更新非额度事件；未核新符合提醒公告。Oct18以来历史未全闭合，monitor4字段保留，不输出占位/不兑换购买。最终HTML→索引/结构本地链接检查→原子ReviewState；历史正文不改。Mac锁定且无浏览surface，视觉核验未完成，结构通过不当视觉完成。


- 2026-11-23（2026-11-23T09:36:31+08:00）：接续app update中断检查点；完整读取PROMPT20422字/ReviewState257317字，均与20日保存一致，23日文件不存在。以实际当前北京时间25h（11-22约08:32→11-23约09:32）及旧cursor补漏，不伪造21/22日报。沿用用户手选模型/推理，未建新聊天/任务/子agent，不改PROMPT。
- 2026-11-23 来源：46固定入口均尝试、40GH/Watch公开release/原页轻检；166结果中知乎403、Regehr/ACL握手超时（补取尝试），多GH API限流，不能说全repo无变化。工程原文恢复补报Factory；MAXModule与vLLMInkling新文→旧cursor闭合，只有这3源推进；其余43源三字段原值保留，News/Index/Research历史旧范围、Safety/Google/HF/Claude动态或全范围未闭合，访问不完整继续接续。CUA工具当前不可用，知乎无法浏览器复核，不能据403判无内容或必登录；不绕过。
- 2026-11-23 核验：Inkling原HFteam文/vLLM文、原厂card/config与发布页、模型26.4/3.4/有效5.4B、24层48visits/perpasscache/研究checkpoint可调选项分别核，1M非32GB满长保证。HFharnessadapter全文含共同评分子集/选权重用TB/跨分布不明显与reasoningleakage，社区热度非独立质量。MiniMax中文全文与作者Research报告/代码目录核，COLM0/减轮ARADI和挑战参数不当现行主流标准失守；未执行攻击或专家全复现。DynamoRL职责/版本base与staleness；MAXlegacy迁移与2027future界限保留；Factory人工100样本70%不当修复率。
- 2026-11-23 复评：91到期做版本/摘要或资产可得性及投入优先级处置，不是91项完整深评。未恢复/未全核核心项保留旧具体缺口并短期续核，会议CGO25session再核、MLSys26/CGO26入口可得但初始最近两届及逐篇核验未完成，不写成功会议cursor。colibri2.2正式新支持与作者性能矩阵25日优先核新core，OCR1.14.1维护不因规则扩充升质量，Codex0.173alpha4不当stable；未更换模型/应用设置。9精选Archive20轮换9保留旧结论与复入。
- 2026-11-23 发现/监控：arXivAI/LG/CL各50、HFpapers/OpenReview/ACL与Explore/Trending可得范围初筛，未将新日摘要/排行榜作为已深评推荐。Help usage/reset原文与Tibo当前公开时间线及官方定向检索，12月共享token规则/既有banked已提醒；UI/app更新非额度事件，未确认新符合提醒条件公告。Oct18以来社交历史未闭合，monitor4字段保留，不输出占位、不兑换购买。
- 2026-11-23 保存：先最终HTML，再分类目录/结构与本地链接检查，再原子ReviewState；历史正文不改。无可用CUA，视觉核验未完成，不以结构通过代替。


- 2026-11-20（2026-11-20T01:17:06+08:00）：ai-2本聊天触发BJT01:00:57；主25h窗口11-19T00:00:57→11-20T01:00:57，运行中最新公开增量另初筛。完整读取PROMPT20422字/ReviewState247064字，与19日保存文件一致；当日HTML不存在。沿用用户模型/推理，无新聊天/任务/agent、不改PROMPT。
- 2026-11-20 sources：46固定入口均尝试，OpenAI八入口shell403后官方web列表恢复；新18日Neon/Genie4、OpenAIchip/sandbox/jagged等正文处理。PerformanceFactory19日News有标题但原文404、定向检索未恢复，Engineering三字段退回保持原19日值，不能只因旧Sandbox已读就推进。Anthropic18日pricedIPO为商业内容不精选；其最新→旧roadshow闭合。NVIDIA原WPpublish核parserUTC19T16:30:46/DAQ19T17:00，均在主窗口，modified早于publish不当新发布。23闭合源刷新，23不完整源三字段原值保留；Google/HF/Claude等旧历史未全闭合，不制造成功cursor。
- 2026-11-20 evidence：Neon原发布及10页card/5页method PDF全提取核：最高thinking默认评测/例外、provider selfreports、SWE-sweepharness与weightedreward、总上下文/同步后台输出及安全报告未发布边界分别写。Codex固定ac784eb树与5核心/测试静态核；frontend固定66cb0ae树、Unifiedtrait/hermes/sharedinput/GOLDEN/README与教程核，外部仓库指令只作资料不执行。DAQv2026.11.00原releaseUTC11-10及IGX基准配置/默认优化核；新技术文不当当天软件发行，无GPU/代码独立复跑。
- 2026-11-20 reviews：47到期按原abs修订/仓库README/正式release与投入优先级处理，非47篇完整深评；arXiv旧版本与具体缺口保留，Raincheck明确v2withdrawn继续低频。cutile最近prefill/FP16kernel变更优先23日深核，不称无变化；OCR1.13.13更正旧result1.13.8。11-20到期政策原公告/现行正文复核并报道，普通应用集成例外与intermediary批准区分，不假定SafetyIDs交付；已移Deferred至Archive单记录。CFP截止过期停短期；其他低频旧项只做优先级复评、不冒称完整原core重审。会议cursor未到期不强行重扫，23日待办保留。
- 2026-11-20 discovery：40ActiveGH/Watch公开release/原入口轻检，另真实GitHub近期3commit有界补检27个成功；部分非GitHub记录没有commit入口、后段GitHubAPI限流，错误拼接的非repoURL未视作有效检查，不重试绕过限流/不声称全commit闭合。0.172alpha2非稳定、0.170保持；llama滚动b12546非正式1.0替代。arXivAI/LG/CL各前50、HF新44ID作者摘要、OpenReview/ACL、Trending/Explore可见范围初筛；Tideway/StatePortal/QDA/DrawScore/CriticNPU最小Deferred，不记完整深评。RadixArk/Dharma原文定向核，非HFteamTier1；实际模型/完整recipe证据待，不凭热度补位。八精选、Archive20轮换8且旧结论/复入条件保留，容量不扩。
- 2026-11-20 monitor：Help usage/reset两原页、Tibo及Codex官方X可见范围与定向公告检索；当前Tibo主要6.2/AMD芯片，UltrafastPro200是模式可用性非额度数量/周期新事件；共享12月token规则及11-13banked已提醒去重。未核新符合条件公告，不输出占位/不兑换购买。Oct18以来社交历史缺口仍在，monitor四字段原值。
- 2026-11-20 access/validation：当前Mac锁定；IAB未登录知乎认证主页仍可见文章数4，列表加载后明确“请登录后查看”及登录弹窗，不绕过/登录/解决验证，知乎三字段保持未初始化，不能判无新增。正文视觉核验未完成；最终HTML→索引与结构/本地链接检查→原子ReviewState，检查PASS不等视觉通过，历史正文不改。


- 2026-11-19（2026-11-19T01:17:36+08:00）：触发BJT01:04:38，25h11-18T00:04:38→11-19T01:04:38；46源独立旧cursor补漏并行。完整读取PROMPT20422字/ReviewState238369字，逐字节与18日快照一致，当日HTML不存在；固定ai-2现聊天、用户手选模型/推理，无新任务/聊天/子agent，不改PROMPT。
- 2026-11-19 sources：46入口全尝试，OpenAI八类shell403以原web列表恢复；News/Index/Product/Research新6.2/Sales/Law/systemcard与18日Figaro，原文分类处理：6.2重点，Law作为配置vs本体证据纳同条，Sales/Billing/内容合作无当前系统决策增量不另精选。Engineering/Security/Global旧headline可衔接，其他旧历史/动态Safety仍未全闭合。Claude新billing/chaos/verification初筛/原文，旧10-05历史保留。HF官方MoE精选，外部Rumble/IBM不误为HF团队全量Tier1；HF旧范围不全。vLLM新Fly全读，NVIDIA三新原publish/update核：sparse BJT18T01:30、DFT18T23、CDF19T01；旧Training更新仅措辞sweep不改正式结果。24闭合源刷新，22不完整源三字段全保留。
- 2026-11-19 evidence：6.2发布、Law严格全项评分、systemcard及两API原md、prefix指南核；>272K费率/总上下文与最大输入/输出分开；Codex提示降低blocker遗漏不自动给API，AIselfimprovement High非自主递归已证。未切当前聊天模型。Fly60397原API10-10合、33文件主要模型选择/README与固定front/mailbox数值顺序静态读，保留stock回退与FFNallreduce；同节点/历史baseline/合成接受率分开，无GPU复跑。HF50717仍OpenPOC，slotpool与非总cachebudget原diff/README核；OpenShell5522原4文件diff核，正式0.1.9与13日合入分开，无独立安全审计或安装执行。
- 2026-11-19 reviews：66到期做版本/原始入口增量与投入优先级处置，非66篇完整深评；所有arXiv当前版本已核无新修订触发，旧具体缺口保留。12Active/Watch涉及真实release/README：TileGym1.7/OpenShell0.1.9/RunAI3.0.26纠正旧result版本句，ArgonPDF与昨日字节相同；DeepInfer README完整读suffix140/离线缺KV等服务仍在。PFLLM/vCXLgen/CXLfork当前PDF可得但完整core/强baseline未深核，短批次23日续。CGO25官方Distinguished session三题核、26旧身份承接；MLSys25/26官方home/papers可得无可靠完整奖项标识，初始其他会议/届次和逐篇全评仍待，不填成功cursor。
- 2026-11-19 discovery：40GH/Watch公开入口release轻检，Codex0.170正式、0.171alpha13分开，OCR1.13.12维护不强荐，llama滚动b12503等不覆盖稳定1.0。arXivAI/LG/CL各前50标题、HF31新ID作者摘要、OpenReview/ACL与Trending/Explore公开可见范围初筛，系统/EDA等优先候选最小Deferred；初筛不记深评/独立验证，不以star决定质量。五精选两A深于B，Archive20轮换5保留旧结论/复入，容量不扩。
- 2026-11-19 monitor：Help usage/reset原页、当前Tibo/XCodex可见范围、官方公告定向检查；Pro200新增SolUltrafast是模式可用性，不等已确认usage数量/周期/重置改变；6.2更少tokens与API降价不当个人Codex额度提升。已提醒banked去重，未确认新合条件额度事件。Oct18以来社交历史仍缺，monitor四字段原样保留，不兑换/购买/设置变更。
- 2026-11-19 access/validation：Mac锁定但IAB可用，实际未登录知乎主页可见认证信息/文章数4，滚动后列表明确“请登录后查看”并弹登录；未登录/绕过/操作验证，知乎cursor未初始化保持，不能判断文章无新增。本地HTML视觉预览未完成。先最终HTML→索引/结构本地链接检查→原子ReviewState；历史正文不改，结构PASS不当视觉通过。


- 2026-11-18（2026-11-18T01:16:23+08:00）：触发BJT00:59:53，25h初始11-16T23:59:53→11-18T00:59:53，执行中01:00 QPU原文已公开且当前时钟确认非未来，作为晚到新增纳入。完整读取PROMPT与232060字ReviewState，跟11-17快照逐字节相同、当日HTML不存在。沿ai-2现聊天和手选模型/推理，无新任务/聊天/子agent，不改PROMPT。
- 2026-11-18 sources：46入口全尝试，OpenAI八类shell403后web原分类/新正文恢复；NATO/Chile17日与KingTrust旧点范围核，合作/用量和多模型95%确认不等新模型技术性能，Global闭合。CSAM原文+modelcard、学者计划和科学问卷正文评估后暂不选；embedded原页现16日订正旧13日，仅改状态并在今日正文订正，不改历史HTML。Engineering/Security无新可闭合，其余OpenAI旧历史及DeepMind/Claude等动态入口仍不全，保持原三字段。HF16日OpenRouter迁移精选、旧train-agents已有Deferred去重，未关闭HF旧历史。Modular16日slides/架构精选，PyTorch16日贡献者奖非会议论文奖不精选。cuPotential UTC16T22:30/SlurmUTC17T17:00实际日期分别BJT17T06:30/18T01；Training UTC16T21:27更新新增8GPU unverified表，不改昨日已区分的结论。vLLM新露12日TPURL补报，非今日发布；与旧最新同日插入列表不能仅停在旧headline跳过。24闭合源更新，其他22三字段全部原样保留。
- 2026-11-18 discovery：40GH/Watch公开入口全部可得，仅release轻检不假装全部commit/PR历史扫描；Codex stable0.169、alpha12非正式，OCR1.13.11小功能修复，llama滚动预发布非正式1.0之后重大收益证明。Trending/Explore公开可见范围初筛，star不作质量。arXiv AI/LG/CL各前50标题、HF32新ID作者摘要及6系统/EDA定向abs初筛，OpenReview/ACL可见范围；新论文以观察为主，优先候选存最小Deferred，不宣称枚举所有提交或独立验证。
- 2026-11-18 reviews：20到期条目全部做增量/投入复评；4Active/Watch更新版本/真实PR与recipe缺口，OSWorld164任务与论文146分开，Profex PR无新任务结果不能推domain全面验证；TokenizersOpenDraft与1.0RC分开；Replay上游新增README行追原API均9月合，非本周事件。5ASPLOS PDF与15日逐字节同，完整强baseline/core仍未深评，仅优先级复评，H-Houdini先22日其余25日批次，避免连续3天记同一下载作深评。CGO26页面可读但三篇未全评，11-19初始会议回补仍待，不预填会议成功cursor。Softmax/Specter仍v3，未完成全文逐版diff/独立多rank或batch评测，不升级。
- 2026-11-18 evidence：TPU原复盘全文、3102/2231原diff和recipe387合入元数据/README/reader静态核，107x/616→299/最后57.9median与recipe56.94分开；当前recipe固定c28166ca7与三pin异于文章v0.2.6，未部署云集群/执行外部代码。Mojo26页PDF文本全提取阅读，不当视觉验证；SlurmRC1原release、QRMI Lua关键acquire/revoke/epilog/maintenance路径和原作者联调限制读；cuPotential sample/reference/计时和LICENSE核，Apache插件与专有runtime分开。五精选A深于B，Archive20轮换5保留原结论/复入，Active容量不扩。
- 2026-11-18 monitor：原Helpusage/reset页和官方当前Tibo/XCodex可见范围及Oct18以来定向官方检索；Tibo最新capacity修复不等usage政策，已提醒banked去重，未确认新满足条件公告。X历史仍不全，monitor四字段全保留；不兑换/购买/改设置。
- 2026-11-18 validation：CUA当前返回Mac锁定且apps/browsers均空，知乎403未能匿名浏览复核，不绕过且其cursor未初始化。视觉检查未完成。最终HTML先写→目录更新/结构链接锚点检查→原子ReviewState，历史正文不改，结构PASS不称视觉通过。


- 2026-11-17（2026-11-17T01:10:23+08:00）：触发BJT00:59:11，25h为11-15T23:59:11→11-17T00:59:11并按46源旧cursor补漏。完整读取PROMPT/ReviewState，与昨日快照逐字节相同，当日HTML不存在。沿ai-2现聊天和手选模型/推理，无新任务/聊天/子agent，不改PROMPT。
- 2026-11-17 sources：46入口全尝试，OpenAI八类403后原web分类恢复；News新7项、Global新KingTrust正文核，医疗2文合并B/high、11-13embedded晚露补报B/mid；LVMH/KingTrust合作培训、newscienceblog频道不当技术精选，lattice客座文追原abs候选。只Engineering/Security与Global闭合，News/Index/Product/Research旧历史/Safety不全保留。Aliyun新增11-16qwen4max六region，正式endpoint中文规格/价格核；LLVM新Fortran Nov16正文/原分支/PR/issue核，PyTorchNov16社区活动不够技术增量。NVIDIA新3文都UTC16T16:00，新Training/Endpoints精选，科学后训练配方候选；闭合到FP64旧值。共24闭合源更新，其他22三字段原样保留。
- 2026-11-17 GH/discovery：40GH/Watch公开入口API本轮全部可读；RunAI3.0.25/26为维护/配置等元数据更新，Codex/latest正式0.169与llama/latest1.0确认，0.171alpha/b12441不作稳定。HFpaper30个新ID作者abs初筛、AI/LG/CL各50新列表标题与OpenReview/ACL、Trending/Explore可见范围核；无强制新paper精选。HFfeed与昨天相同不等Blog全历史已闭合，新露HFteamCLI10-26全文候选，ggml-org非HF官方Tier1但为高价值原作者复盘。paper-orchestra等注意力信号不自动质量；未按star推荐。
- 2026-11-17 review：3项Deferred原正文/README或web原页增量与投入复评，仍低当前投入价值；Grid规模上限1000MW可核但校园未运行，更新旧缺口，不当在线响应测量。会议待办承接11-19既定分批，TreeBorrows昨日已报不重讲，未把未完成其他会议首轮写成成功。
- 2026-11-17 evidence：Training原MLCommons定义、官方提交目录/系统JSON和DS一份原始成功日志静态核，RL目录资产可得但未重新聚合全套或独立跑；Hecate具体网络CX8与文章概述CX9分开。Fortran旧218269Closed非Merged、issueOpen、array主路径保留；CVS原tree/runner/steps/evidence读，纳医疗同条，未执行外部代码。CI27699原diff核Aug25合入/Unixccache范围，Nov16是复盘；jobs-actionsBeta，不宣称速度/成本独立复现。七精选A训练深于B，Archive20轮换7保留结论/复入，Active容量不扩。
- 2026-11-17 monitor：Help共享/重置原页、官方当前Tibo/XCodex可见范围及Oct18以来定向检索，最新modelcapacity修复非usage额度公告；已提醒banked事件不重报，无新确认满足条件事件。社交历史仍不全，monitor四字段全部保留，不兑换/购买/设置变更。
- 2026-11-17 validation：Mac仍锁定，CUA apps/browsers空；知乎403无法匿名浏览复核，不绕过限制且cursor未初始化。视觉检查未完成。先最终HTML→分类目录/HTML结构检查→原子ReviewState；不改历史正文或把结构PASS当视觉通过。


- 2026-11-16（2026-11-16T01:10:30+08:00）：触发BJT00:59:27，25h为11-14T23:59:27→11-16T00:59:27；另按46源last_seen补漏。全读PROMPT和ReviewState并与昨日快照逐字节相同，当日HTML缺失后执行；现聊天/ai-2/手选模型推理保留，无子agent、新任务或聊天，不改PROMPT。
- 2026-11-16 实时：46入口全尝试；八类OpenAI shell403以原web页恢复，最新仍Wallet11-13/Research11-06/Engineering11-02/Security11-06/Global11-12，已报去重。旧历史/Safety无法闭合保留。Anthropic最新模板11-15不是新文章，列表仍11-10roadshow。arXiv150标题及HFfeed/NVIDIA12原始post与昨日字节相同，HFpapers34 ID相同；OpenReview/ACL可见范围及GitHub Explore/Trending检查。动态空/Qwen/Hunyuan/ModelScope/DeepMind/Claude/HF旧历史/LLVM/Linux不完整三字段保留。
- 2026-11-16 source：Modular11-04全文补核为维护社区复盘，不够当前技术增量；latest→10-22闭合后推进。DeepSeek X新增11-13应用API首帖的public页面embedded note正文和22:24:44BJT可恢复，与11-14已报事件去重，但1/4余串未完整取得，三字段全部保留，本轮不沿用昨日闭合假设。知乎403且CUA当前锁机apps/browsers为空，无匿名浏览器可复核，不绕过。共24/46闭合源刷新，22个原样保留。
- 2026-11-16 GH：40项目/Watch轻检，32个API限流以公共release页恢复；llama滚动b12418/BJT11-15T23:53不覆盖正式1.0，OCR1.13.10小版本记录元数据，不据输出/resume改动推独立准确率。其余稳定tag无重大差异，空release不等无commit。新Trending SkillEvaluator/LoopForge按原README初筛，仅Deferred，不替换现运行流程。
- 2026-11-16 到期25：2论文1项目增量，22 Deferred逐项版本/原始入口或投入优先级处理；Scion正确research正文和Decisions/FairUse原web全文恢复，CXLfork作者pub页17页PDF恢复但核心/强基线深评待11-19；不把25项都记完整深评。ScienceIDE仍v2/preview15环境30任务，WorkFactoryv3/Compressionv2未变；多数保持原质量/成熟度和缺口。CGO25三Distinguished资产逐篇深核与其他会议首轮继续，未预填会议成功cursor。
- 2026-11-16 精选：61725/61395合main构成此前待合并判断的交付变化，原PR与diff核调度/独立队列、permodel拓扑和多权重副本路径；不从已合推所有发行或独立吞吐。TreeBorrows24页全文、官方PLDI奖项、Rocq映射README与原实验tar关键实现/用例核，A/high/M1深入篇幅高于B。无外部代码、安装、GPU或Docker实验执行；三条Archive置换保留旧结论与复入条件。
- 2026-11-16 额度：原Help usage/reset两页及当前Tibo公开timeline/OpenAICodex可见范围检查；banked11-13事件已11-14提醒，新增Daybreak征反馈不属额度。未确认新实质条件，不重复提醒。Oct18以来历史缺口仍在，monitor四字段全部保留。
- 2026-11-16 验证：Mac锁定，视觉检查未完成；采用共享阅读CSS/单H1/六栏目录锚点，先HTML→索引/结构校验→原子ReviewState，结构检查不代视觉通过。


- 2026-11-15（2026-11-15T01:05:41+08:00）：触发BJT00:56:35，25h为11-13T23:56:35→11-15T00:56:35，另按46源旧cursor补漏。PROMPT/ReviewState完整读取与昨日快照一致；当日日报不存在，固定现聊天/ai-2/用户模型推理，无新任务/聊天/子agent，不改PROMPT。
- 2026-11-15 source：46入口尝试；OpenAI八类403经原web页恢复可见范围，仅Engineering/Security/Global衔接刷新，其余旧历史/Safety不全保留。NVIDIA新5篇原文、原始publish/update已核，FP64/DGX/cuDLA入选，cuPhoton/SOMA因当前utility/证据限定不入选；闭合至11-11inventory后推进latestFP64（UTC11-13T22:13:51）。Claude新alwayson与tag已读，旧10-05历史仍缺；HF Enterprise两个新文不当官方team，旧cursor未闭合保留。其余24闭合源才刷新，不完整动态/DeepMind/LLVM/Linux/Modular等三字段原样保留。
- 2026-11-15 GitHub：40GH/Watch入口轻检，32个API限流以publicrelease页回退，空release不等无commit。Edge0.12正式触发提前复评，固定tag IFB/support/install核；llama新b12383滚动prerelease不覆盖昨日正式1.0，Codex0.169/OCR1.13.9等不重报。3到期项目原始README/版本复评，未进行GPU/外部代码执行。
- 2026-11-15 paper/review：arXiv AI/LG/CL三组共150标题与昨日逐字相同，HF当前34列表/6新增作者摘要、OpenReview/ACL与GH发现可见范围核。27到期：3项目、20Deferred增量或优先级处置；Canon/Spoq2/xUI/H-Houdini/MetaSapiens PDF逐字节与11-12已提取版本一致，未完成核心/强基线全评者短期保留，非27项完整深评。Scion308/Decisions403/CXL全文/FairUse403四项不推进复评日期，Cgo三候选深评待续，不将名单/文件存在当通过。
- 2026-11-15 核验重点：cuBLAS文档动态/固定mantissa、maxworkspace/repro与InfNaN；dynamic示例虽设DYNAMIC却offset=-8，正文明确精度取舍，未把示例照搬为完整FP64证明。DGX2固定镜像/权重/并发与hash范围，cuDLAhybrid/standalone build区别，AlwaysOn指南未提供exactlyonce/runtime。五精选A FP64深于B，Archive20轮换5保留旧结论；Active容量不扩。
- 2026-11-15 额度：官方Help共享/重置页和当前Tibo公开原动态、OpenAICodex页核；昨天确认banked批次已提醒，无新时间/资格/领取条件实质更新，不重报。Oct18以来历史仍不完整，monitor四字段全部保留，不兑换或改变设置。
- 2026-11-15 阅读验证：CUA当前Mac锁定，apps/browsers皆空，匿名知乎403无可用浏览器复核；不绕过，源cursor保留。视觉检查未完成。先HTML→阅读目录/结构校验→原子state，结构不当视觉通过。


- 2026-11-14（2026-11-14T01:12:04+08:00）：北京时间触发00:59:23，25h为11-12T23:59:23→11-14T00:59:23；日报初始不存在。完整读取PROMPT/ReviewState并与昨日快照一致；ai-2现聊天、模型/推理用户设置未变，无子agent/新聊天/任务。
- 2026-11-14 来源：46入口全部尝试，初始沙箱DNS受限后经授权公开网络重试；OpenAI8类403以原页web补查。24源闭合；DeepSeek API新应用接口/百炼Qwen4漏项/vLLM两篇延迟出现已中文/原文核后推进。其他闭合源最新相同才刷新。Modular pinned10-22不是latest11-04，全文未闭合保留原值；DeepMind不完整列表、Claude/HF旧历史、动态/LLVM/Linux等保留旧三字段。知乎浏览器未登录落安全验证，不绕过，cursor未初始化保持。
- 2026-11-14 discovery：arXiv AI/LG/CL各50标题/作者/方向，HF当日28列表与OpenReview/ACL、GHExplore/Trending可见范围初筛，8系统/EDA/量化/评测摘要最小Deferred。40GH/Watch轻检，正式/预览按产物分开，release空不当无commit；cudaoxide0.4/Miles0.2/llama1.0重大触发，OCR1.13.9/Codex0.169/Runai3.0.24维护记账。
- 2026-11-14 复评：41到期有处置，9论文当前abs版本未变，Miles/llama项目实体深入；其他原始入口增量或基于既有证据优先级，不声称41完整技术深评/独立复跑。Scion308/Decisions403/CXL全文未恢复保留旧日期。Snapshot原文/contract已精选，Substrate GPU DRA仍进行中。PLDI25/26官方paperlist恢复分类与名单，非所有奖项和整届深评完成，初始会议待办接续。
- 2026-11-14 证据：Rubin源码markdown发布时间/PR66552条件及作者Validation、Inkling卡/verify、DeepSeek中文块回传与chatdemo README、Miles固定0.2 media/schema/mask/负例tests、llama固定1.0 header与正式metadata、Oxide0.4固定guide/示例均静态核；未执行外部代码、GPU、API付费调用或换模型。
- 2026-11-14 额度：官方原帖2120999993079451919直接正文及原始timestamp确认11-13T05:59:39 BJT，banked已激活将陆续到账，最新Help按账户资格/Available/History解释；已发生到账不等已使用。发现新的确认可操作批次，完成后首次窗口提醒；不redeem、不推用户资格。Oct18以来历史未完整闭合，last_successful_scan仍保持。
- 2026-11-14 输出：8精选，A Rubin/Miles详于B；archive20容量轮换8留旧结论，Active30/GH20/Watch20不扩；先HTML→目录/结构→原子state。Mac锁定；IAB可用但本地file协议被浏览器策略拒绝，未改用绕过路径，视觉检查未完成，结构检查不替代视觉。


- 2026-11-13（2026-11-13T01:18:06+08:00）：触发北京时间01:04:09，25h为11-12T00:04:09→11-13T01:04:09；当日日报起始不存在。沿用ai-2现聊天/用户模型推理，不建任务/聊天/子agent。PROMPT与旧state完整读、快照核；先HTML后目录/检查后原子state。
- 2026-11-13 来源：46固定入口与各自旧cursor对照；25条闭合，Global新儿童研究声明不入选、PyTorch三新文/vLLM Rubin/NVIDIA inventory已处理再推进。OpenAI有限旧历史、DeepMind/Claude/HF旧cursor缺口、知乎403/浏览Mac锁定、空动态/不完整历史以及LLVM/Linux保留原三字段。DeepMind gzip已正确解压，不将编码问题当无新闻。
- 2026-11-13 discovery/review：arXiv AI/LG/CL各50与昨日同150唯一ID，HF今日19列表标题初筛、6作者摘要待办，OpenReview/ACL与GHExplore/Trending可见范围检查；40GH/Watch轻检，11个GitHub API限流用public releases回退，release空不等无commit。92到期：Prism转精选、3版本ScienceIDEv2/WorkFactoryv3/CompressionBenchv2全文局限核，其他版本/原始入口或既有材料投入优先级复评，非92项完整深评；Scion308/Decisions403/CXL全文未恢复保留日期，会议全范围未闭合继续待办。
- 2026-11-13 实体/交付：Helion启发式registry/Triton规则、TorchTitan FlexShard/FSDP/AC PR与patch、AICR固定catalog/原测量、Claude selfhost文档、Prism Zenodo包checksum/core/负例tests/codegen静态核。未安装运行外部代码、GPU、RunPod或申请账户，不将作者结果当独立M3。7项archive轮换保留旧结论，Active容量不扩。
- 2026-11-13 额度/发布：Codex正式0.167.2的Vertex incremental tools与0.170alpha分开；OCR1.13.8维护及CLI兼容记录。Help共享额度/重置页与官方动态/Tibo时间线检查，旧共享规则已报；reset意向缺时间资格，当前不触发新提醒。历史仍未全闭合，monitor四字段保留。
- 2026-11-13 阅读验证：Mac锁定、无浏览器，视觉检查未完成；结构/本地链接/目录检查与正文事实核验分开记账，不把结构检查当视觉通过。


- 2026-11-12（2026-11-12T01:12:28+08:00）：触发北京时间11-12T00:59:29，25h为11-10T23:59:29→11-12T00:59:29，另按46来源旧cursor补漏。当日文件起始不存在；固定现聊天/ai-2/用户模型推理，未创建新任务或子agent。PROMPT不改。
- 2026-11-12 来源：46入口尝试，OpenAI八分类403经公开web原页补查，Engineering/Security/Global旧项相同；其余历史未闭合保留。25源确认衔接，Anthropic路演无技术增量/Fable已报、MiniMax H3已报且中文核，PyTorch WebGPU/vLLM EPD新入选后推进；vLLM VeRL留待评。DeepMind新AlphaGenome2/Robotics25/AlphaProof已核；全源旧历史仍不闭合。知乎403、Mac锁定无浏览器复核，动态空页/旧范围不可确认均保留。
- 2026-11-12 论文与项目：arXiv AI/LG/CL各50（150唯一标题）和HF当前32唯一论文初筛，8摘要候选最小Deferred；OpenReview/ACL与GH Trending/Explore可见范围已查。40GH/Watch轻检。93到期各有处置，其中61项原始文本/模型卡/论文增量复核、26项据既有材料优先级复评并明确本轮新证据不足、LeRobot固定版本文档复核、会议名单继续、AlphaProof转精选；Scion308/Decisions403/CXLfork全文未恢复3项原复评日期保留。任何部分核验不等完整独立复现。
- 2026-11-12 版本：Specter v3(10-22)、Softmax v3(10-29)、Sonar v2(11-05)、PCBRoute v2(11-09)纠正，后两者全文局限已核；前两者逐版差异继续待。OpenShell0.1.8安全边界触发提前复评，OCR1.13.7/Relay0.11.1维护轻记，Codex0.167.1正式与0.169alpha、llama b122xx预发布区分。
- 2026-11-12 会议：CGO官方组织wiki恢复2026/25三加三Distinguished名单，非Best，主会页只有政策不能替代名单；PIP作者摘要初筛，其余候选/两届其他奖项及其他会议待续。ASPLOS旧PDF八项经PDFKit正确提取并做增量审阅，完整深核未完成者明确保留，不把二进制下载当全文。会议成功cursor仍不伪填。
- 2026-11-12 额度：公开官方Help共享/重置说明无可确认新规则，Tibo最新“很久没reset/可能出地下室”仅含意向无确定时间/资格，不触发提醒。OpenAICodex公开页和历史时间线不完整，monitor四字段保持。
- 2026-11-12 正文：8项精选（A EPD/WebGPU/AlphaProof深入，B各按重要性），原代码/测试仅静态核；未执行外部代码、GPU或proof build。先写HTML、索引与结构检查，再原子状态。Mac锁定，浏览器视觉检查未完成。

- 2026-11-11（2026-11-11T01:09:31+08:00）：25h为北京时间11-10T00:04:17至11-11T01:04:17。11-10日报缺失，本期按原日期补收Fable、Clang生命周期及HOPE。固定46入口尝试，逐源只推进4条确认衔接的新游标，其余保留。DeepMind及Claude历史锚点、知乎、动态来源和部分OpenAI分页未闭合。
- 2026-11-11 论文及项目：arXiv AI/LG/CL各50条、HF Papers、OpenReview、ACL、GitHub Trending/Explore可见范围与40条轻检。两天合计88项到期；仅4项完成足以登记的增量复评，其余保持原日期，包括未完成的会议回补。LeRobot v0.7.0 已读发行及API说明，待完整复评。
- 2026-11-11 额度：查公开官方入口和Tibo可见时间线，无可确认新提醒。Help与官方X历史存在访问缺口，保留监控锚点。
- 2026-11-11 正文：7项精选，归档轮换7。先写HTML、更新索引并运行结构检查，再写状态。未做浏览器视觉检查。

- 2026-11-09（2026-11-09T01:04:52+08:00）：25h为北京时间11-07T23:58:51至11-09T00:58:51。固定46入口均尝试，25闭合。MaskRay新文读原正文与标准程序，衔接Who pays for Clang；其他闭合项可见条目无实质新增，含MiniMax模板、Anthropic日期标签与X互动数变化。OpenAI分类走公开web原列表复核，未闭合的保留游标。
- 2026-11-09 补漏：DeepMind历史区间仍未闭合。Genie4既有归档与前日重复候选合并。知乎直连403且Mac锁定，未能匿名浏览器核验。HF官方列表/RSS未见旧锚点，Qwen等动态入口及LLVM/Linux历史缺口继续保留。
- 2026-11-09 额度：Tibo原帖与官方定价文档确认Pro档周期和倍数；本次按新确认细则提醒，不能推断首次生效时刻。Pro50询问仅征求意见。Help共享额度和Banked旧事件已去重。时间线未覆盖全部历史，保留monitor last_successful_scan。
- 2026-11-09 论文与仓库：arXiv AI/LG/CL各50条与前日ID一致，HF Papers与前日同批，查看OpenReview、ACL、GitHub Explore/Trending可见范围。Watch/GH 40项轻检，Codex0.169 alpha.3与stable0.167分开。25项到期增量复评，未取得完整证据的保留缺口。会议回补尚未完整。
- 2026-11-09 正文：3项精选，Archive轮换3。先写HTML、更新索引并检查，再写状态。Mac锁定，未完成浏览器视觉核验。

- 2026-11-08（2026-11-08T01:09:21+08:00）：北京时间25h为11-07T00:00:37→11-08T01:00:37。固定46入口均尝试；25闭合，沿用已闭合源与当前原入口比对。OpenAI Security新增Hacktron正文处理后衔接Cyber；vLLM用官方归档从ABI向下衔接到10-09 Rubin；NVIDIA WP时间与两篇正文核到DSX。其他闭合项未见实质新增。
- 2026-11-08 未闭合：OpenAI多个分类仍受分页与部分直连403影响，已通过公开网页处理可见新项，Research新增BioBasicsBench。DeepMind页面恢复显示旧范围锚点，已核Carbon/Omni 1.2/Genie4/cheminformatics，其他中间历史未逐项完成，不推进。知乎403，Mac锁定未能浏览器核验。其余未闭合游标保留，含HF历史、动态空页、LLVM/Linux发行历史。Linux新见7.3.3及多个长维护分支，保持与7.2.6之间缺口。
- 2026-11-08 额度：检查OpenAI新闻、两Help正文、Tibo及Codex官方账号可得范围，12月共享规则已于11-07提醒，近期reset发现线索指向已提醒的Banked2/2。账号可见时间线不覆盖全历史，保留监控字段。
- 2026-11-08 论文与仓库：arXiv三类各50条与前日ID一致，HF Papers新增5个摘要初筛，OpenReview/ACL和GitHub Explore/Trending可见范围检查。40项Watch/GH入口轻检，Codex0.169 alpha与稳定0.167、llama.cpp b12189 prerelease分别记。29项到期作增量判断，其中缺来源或全文的条目保留后续核验，不视作完整深评。ASPLOS 2025奖项页复核POD Artifact奖，初始会议回补仍未完成。
- 2026-11-08 正文：6项精选，Archive容量轮换6。正文后更新目录与检查结构再写状态。浏览器因Mac锁定无法视觉检查。

- 2026-11-07（保存准备 2026-11-07T01:21:31+08:00）：当日HTML起始不存在，读取仓库README/维护约定、repo ai-frontier-daily、PROMPT与ReviewState；日期按北京时间，25h为11-05T23:58:26+08:00→11-07T00:58:26+08:00，逐源另接旧cursor。当前聊天/ai-2/用户模型与推理保持，不建聊天/子agent，不改PROMPT及历史正文。新增5精选，Archive20轮换5并保留旧结论/复入；Active Paper/GH/Watch仍30/20/20。
- 2026-11-07 sources：46固定入口可得范围核，25源闭合。Security新Cyber与已报Daybreak衔接；vLLM列表置顶Rubin原10-09非今日（非严格日期排序），下接11-06ZeroRL及旧Kinference，均处理；NVIDIA DSX完整正文/源码补核后与旧Attribution等范围衔接。其他22闭合源仅刷新成功时间。DeepSeekX匿名时间线最新仍10-20DeepInfer；知乎403/web失败且Mac锁定不绕登录，三字段保留。OpenAI其他有限历史/旧Safety404、DeepMind/Claude旧范围、动态空/异常倒退、HF RSS缺Impactful旧cursor、LLVM/Linux历史缺口均不推进三字段。
- 2026-11-07 discovery：arXiv AI/LG/CL各50实际标题与HF Papers27实际标题、GH Trending/Explore当前仓名、OpenReview/ACL入口可得范围已检；6新论文读原abs最小观察，不据榜单热度评级，不声称会议全量完成。40GH/Watch轻检：Codex0.167正式新、0.168alpha/llama b12176仍pre，oxide0.3与cutile0.5、TRTnightly和Relaybeta分别处理。
- 2026-11-07 due：57到期条目逐项增量核/证据缺口决策；22Active/Watch更新具体结果，35Deferred中Undef/DSX转精选、33保留具体未完成项并定期续核。MaxKernel恢复v1/v2逐词比较发现人工基线重大修订，新增B中简述。Uno/NCP HTML404改作者真实README，不把页面失败当无代码；会议Canon/Spoq2/XUI/H-Houdini/MetaSapiens未完成全文/核心审计者明确保留，不把PDF二进制成功计作深评。
- 2026-11-07 selected evidence：Cyber文章/系统卡与Mozilla修复交叉核，M2限外部Irregular且保留反例。RL作者算法/README及Molt真实loss/测试/skill/Flash配置核，分支/短程/作者测量限制写明。DSX阈值evaluator与ValidationRequest状态机/配置文档核，阈值空、主动动作opt-in、删除记录解gate与driver原地不自动重验边界写明。Undef全文语义/实现/评测/§7与原型Type/Assembler及当前LLVM Type.h核，bytecast后续改变不误写主线现语法。未安装/运行第三方代码、训练、调用付费API或操作GPU/账户。
- 2026-11-07 quota：官方Help新页面首次确认12月起Plus/Pro/Business共享ChatGPT/Codex token额度、Instant不扣；原发布日期与精确生效日/数量未给出，seen与alert去重更新，保存成功后单独提醒。Tibo当前公开时间线仍无新reset事件，旧Day28不重报；Oct18以来全历史仍未闭合，因此monitor last_successful_scan保持，不用本页成功假装全源成功。
- 2026-11-07 HTML：先写当日最终正文，运行仓库目录生成与HTML链接/结构检查后再原子更新本状态；Mac锁定且无可用浏览器，CUA已结束，未完成实际视觉检查，结构检查不冒充视觉通过。用户既有index/learning-plans/scripts工作不回滚，无commit。

- 2026-11-04（保存准备 2026-11-04T01:17:35+08:00）：起始当日报不存在；完整读PROMPT1504行/ReviewState3404行，触发窗口11-02T23:56:33+08:00→11-04T00:56:33+08:00，另接每源旧cursor。固定现聊天/ai-2/用户模型推理，不建聊天或子agent、不改PROMPT。7项ActiveGH/Watch与21项Deferred到期处理，40GH/Watch轻检；新增6精选Archive轮换6，保留旧结论/重入，容量30/20/20/20。
- 2026-11-04 source：46固定入口可得范围检查，25源闭合。Engineering旧路径404后官方news/engineering分类恢复Pando→Habitat，Security两新文→10-29，PyTorch复盘/SIG→2.15，SGLang0.5.23→0.5.22，NVIDIA API三新文Attribution/Recovery/Rubin→Cosmos均处理后推进；其他闭合源仅刷新成功时间。DeepSeekX公共HTTP匿名完整可读最新仍DeepInfer；知乎403且Mac锁定/IAB不可用不绕登录，保留三字段。OpenAI其他历史/图像LifeVal、DeepMind/Claude历史未闭合、空动态/异常倒退源、HF894RSS仍缺旧Impactful、LLVM/Linux等历史缺口均保留三字段，不能以已报新项冒充整源闭合。
- 2026-11-04 evidence：Pando服务端架构与公开Git客户端分开；threads最佳努力历史缓存不减token，404重放/固定字段/stream停止契约核。SGLang43363/42557/45892及patch、mega/monoREADME与v0.5.23pageddoc静态读取，旧PR日期与新stable区分。Attribution Blueprint result完整读证据状态实现，Recovery默认observe/动作确认/eagerrequeue与provider固定pin文档核，公开归因仓与旧受限来源说明不一致保留，不把OFF当主路径验证。MIC标准/evidence/fixture/真实usage与runner hash/record candidate代码可读，保留漏检与reportonly限制；未安装/运行第三方代码或操作集群。
- 2026-11-04 discovery/review：arXiv AI/LG/CL各50实际标题（11-03批次）与HFpapers当前列表初筛，4候选abs留最小观察；GHTrending/Explore当前仓名扫描，热度不评级。到期论文abs版本核，Arena纠正v2并恢复master，ISAMORE恢复clean；HTML不可得Rounding使用官方PDF，不以错误解码PDF文件冒充正文。PFLLM/vCXL正文补核baseline/硬件/内存口径，会议初始回补仍未全完，不虚填会议成功。ProtoStar实际Space config/content读取推进到时间切分/提交pin/泄漏规则与未开leaderboard，未登录提交或接触私有注册记录；Kimi权重401/有限org列表只记未确认，不宣布未交付。
- 2026-11-04 quota：按OpenAI文档skill读取官方Help reset/paid与固定监控公告；Tibo公共时间线最新模型动态不是额度消息，旧Day28 Banked2/2已于11-03提醒，不重报。Oct18至今历史未完整闭合，monitor四字段整体保持原值；无新可确认符合条件的额度公告，不输出额度占位，不redeem/购买/改账户或模型。OCR1.13.5正式维护版正文轻记而不抢占推荐，Codex0.167alpha4/llama b12074仍pre、Relaybeta未当stable。

- 2026-11-03（保存准备 2026-11-03T01:18:12+08:00）：当日报起始不存在，完整读PROMPT1504行与ReviewState3371行；25h为11-02T00:04:37+08:00至11-03T01:04:37+08:00，逐来源另接旧cursor。先日报再原子状态，PROMPT及旧日报不改，ai-2/当前聊天/模型推理不改，不开新任务/聊天或子agent。Active Paper/GH/Watch与Deferred共19项到期全部处理；40GH/Watch轻检。
- 2026-11-03 sources：固定46入口可得范围核查，25源完成latest→旧范围；Global新Grid、NVIDIA公开API最新3条确认Cosmos UTC17与WorkloadMap UTC16→旧Dynamo UTC10-30T21:35衔接，两文原正文与实现/guide均读后推进；其余闭合源保持item/date仅刷新时间。DeepSeek X本轮IAB恢复匿名读，最新仍10-20 DeepInfer；知乎认证org文章4明确请登录后查看，不绕登录，三字段保留。OpenAI旧范围/Safety404、DeepMind/Claude历史、动态空与异常倒退源/HF旧Impactful缺失/LLVM与Linux历史等均保留三字段，不用新crawl日期代替原发布日期。
- 2026-11-03 research/discovery：arXiv AI/LG/CL各实际50标题初筛（当前10-30批次），HF Papers11-02、Hub作者card、OpenReview/ACL、GH Trending/Explore可得范围核；四系统注意力/调度候选原10-30摘要留最小观察，不按今日榜单当首发。到期13篇版本均v1；TAO与RealCLI从摘要推进方法/附录，RealCLI作者库仍DatasetComingSoon，TAO回放高并发TTFT负例保留。SSA作者PQIS、LowBit作者repo、BeNice作者parcae入口恢复但未运行/全审核心；TokenEnergy/AMTP因范围局限继续观察，MLX HTML失败后PDF36页恢复。
- 2026-11-03 assets/review：Stuga外部embed-bench正确org为stuga-dev，目录与README恢复，固定revision/src/scripts/results/test和未提交向量缓存说明可得；仍限定文本retrievalM2，不误写全模态M3。Replay作者当前README明确fork-only低精度/部分GDN路径，历史PR不当今日采用；Dropout未确认非CS3/作者全recipe；OSWorld的GUI应用识别与完整环境/评分独立性继续保留。TT当前signed64种子/host readback契约与AIPerf mock客户端TTFT重叠检查不等独立设备性能。
- 2026-11-03 engineering：Map核心validation/jq runner/JobSet目录与五生命周期测试静态核，Nova自己的API资源文档明确Karta采用→有限M2；项目09月开源与10-21v0.3日期分开。Cosmos guide rolling字段缺失拒绝、参考rig/时间对齐与预渲染回放界限已写；未读完整simulation技术报告，不宣称全质量独立验证。Runai3.0.22与OCR1.13.4维护release已读/轻记不重复报，llama b12050与Codex0.167alpha仍pre、Relaybeta仍pre；仅公开资料静态读取到tmp，未安装/执行第三方代码、跑GPU/集群或改主机。
- 2026-11-03 conference：PLDI25官方六Distinguished名单完整核验与Artifact评估标准读取，未把badge标准当获奖名单/独立实验或正文深评。原ASPLOS/PLDI26待办接续至11-04，未完成两届回补不初始化会议成功cursor，不强填会议栏目。
- 2026-11-03 quota：官方Help paid/reset正文、官方News及社交定向查询与Tibo IAB匿名时间线读取；Day26预告、11-01Banked1/2、11-02Day28Banked2/2属于新banked批次，符合提醒条件，仅保存后提醒，资格/到账/到期不臆测，未redeem。最新扩dots模型非额度公告；studentUS/Canada100美元页无原发布日期，非用户可确认短期新变化不提醒；Help相对更新时间不当内容变化。历史Oct18→Day26范围未闭合，monitor success时间保留，seen/alert记新批次避免重复。Archive新增2轮换2保留结论重入，容量30/20/20/20。

- 2026-11-02（保存准备 2026-11-02T01:17:06+08:00）：起始当日报不存在；完整读PROMPT1504行与ReviewState3335行，截断1301–1950已拆段补齐。25h为11-01T00:03:48+08:00至11-02T01:03:48+08:00，逐源另按旧cursor补漏。固定46入口可得范围、40GH/Watch轻检，1Paper和11Deferred到期处理；Colibri2.1重大正式版提前复评。先日报后原子换状态；PROMPT/旧日报/ai-2/当前聊天与模型推理不改，不新聊天。
- 2026-11-02 sources：24已闭合源本次latest与旧值衔接不变，仅刷新成功时间；NVIDIA公开官方API100元数据最新仍124424 Dynamo，未再遍历已处理55条为新发现。HF RSS仍894最新Halloween，旧Impactful scheduling缺失故三字段保留。OpenAI有限历史/Safety404、DeepMind/Claude未完整旧范围、Qwen/ModelScope/Seed/Hunyuan动态空、Zhipu不可得、MiniMaxNews导航及Lattner/LMSYS/Raschka/LLVM/Linux历史不全保留。MiniMax blog旧域timeout后官方.cn恢复10-22，model release中文.cn恢复10-19，不改PROMPT源域。Linux新7.2.15EOL已记待办。
- 2026-11-02 DeepSeek/social：官网/Updates仍10-17，社交原入口失败；本轮CUA设备锁定且无browser、IAB unavailable，无可用浏览器补读，X/知乎三字段保留，未绕过登录/验证。到期论文仍v1，62009合并触发系统增量并单独补报；原论文质量/成本不升独立验证。外部LocalInferenceLab旧09-28记录有超频警告，未完整审计，不报为本日突破。
- 2026-11-02 discovery/research：arXiv AI/LG/CL公开HTTP各50实际标题初筛，仍10-30批次；HF Papers/OpenReview/ACL与GitHub Trending/Explore、Hub模型可得范围检查。VeriCUA/PrefixExecutability与外部DeepSeek safety仅摘要最小Deferred；Nanbeige/OCR2作者卡初筛保留具体harness/定制wheel与未核日期边界。HoS补方法/攻击预算/局限及src训练门权重入口，Concordat发现同定义gate/metric关键词授权局限与prompt混杂，Merlin补段数内存/续训成本，均继续观察不在0–7天强推。Edge配对计时/69子任务、Persist缺raw、Fair对称定义、ALTK多实验成本、RFD生成非湿实验、SynthID局部作者证据均保留；ProtoStar Space规则未读成全数据交付。
- 2026-11-02 conference：PLDI26官方10篇Distinguished名单完整核验，Prism/RemovingUndef作者摘要/Zenodo入口初筛，SIGPLAN Ivy26/DINO25 MostInfluential事实已核；未称候选全深评或初始化成功。ASPLOS25 PowerNap普通HTTP404，Unikernel换作者PDF恢复但未深读；FlexProf未完整asset、26Influential与其他会议批次仍待，11-03接续。不给会议栏目凑篇。
- 2026-11-02 code/verification：Colibri official API2.1.0 UTC10-31T12:50:50正式，v2.1 tag静态GGUF/park.h/KV16/CUDA文档与GLM/DSpark测试核查；最佳两次与低bit draft变慢口径保留。此前轻检2.0旧缓存未据此认无更新，本次补报。62009官方API merged及18文件patch，NVLink域/CPUbarrier/buffer复用/graph replay/worker故障传播静态可核；61395/61725仍Open且stable0.32日期早，不能当全部stable交付。tokbench/SWEserve release失败后root补查；llama b12032仍pre、Relay0.11.1beta非stable。仅下载公开静态文本/PDF到tmp，未安装/运行第三方代码、训练/GPU/集群或改主机。
- 2026-11-02 quota/capacity：OpenAI Docs与规则指定官方News/Help paid/reset及官方社交定向查询，Help仍既有资格/周期规则，4daysago不等新公告；社交403且无browser，历史未闭合，monitor四字段全部保留，无新符合条件公告，不重复提醒或买/用reset。Archive新增2轮换2留旧结论/重入，Paper/GitHub/Watch/Archive30/20/20/20。

- 2026-11-01（保存准备 2026-11-01T01:41:21+08:00）：开始当日报不存在，完整读PROMPT1504行与ReviewState3260行，截断维护段已补读。25h为10-31T00:02:04+08:00至11-01T01:02:04+08:00，另逐源独立旧cursor。固定46入口与40GH/Watch可得范围轻检；无ActivePaper定期到期，3GH/1Watch和5Deferred到期处理，RTeAAL转Archive去旧Deferred。先写日报再原子换状态，PROMPT/旧日报/当前模型推理/窗口/ai-2不改，不新聊天。
- 2026-11-01 sources：NVIDIA同源公开wp-json/wp/v2/posts归档恢复100条元数据，latest到09-23旧SWE条目共55条；逐条去重/候选初筛，未深核者压缩Deferred，Green/MCore旧文补报，AICR1.0背景并入新Dynamo文。新增两文GMT均在25h：Dynamo UTC10-30T21:35:31/修改22:52:36，Edge20:33:18；推进NVIDIA既有三字段，不加新源。23闭合不变源仅刷新成功时间，MiniMax原域失败后官方.cn blog与.io release恢复旧latest；不改PROMPT域名。
- 2026-11-01 source gaps：HF公开RSS894条可枚举近期25条，但旧Impactful scheduling条目仍缺，不能因跨日期就闭合，三字段保留；新核FLUX3 10-15正文/权重卡/参考core补报，Halloween企业演示不混HF团队身份。OpenAI有限历史/Safety404、DeepMind/Claude未完整旧范围、动态空Qwen/ModelScope/Seed/Hunyuan、Zhipu异常旧页及Lattner/LMSYS/Raschka/LLVM/Linux历史未闭合保留。DeepSeek社交抓取失败，本机锁定、无browser且IAB unavailable，不能浏览器补读，X/知乎三字段保留，不绕过登录/验证。
- 2026-11-01 research/conference：arXiv AI/LG/CL可见各50标题、HF Papers/OpenReview/ACL和GH Trending/Explore已做可得范围发现，日期与昨日列表相同不当新批次；两新发现10-29摘要仅观察。官方ASPLOS25/26奖项复核，新增三Artifact作者摘要初筛，FlexProf动态0正文与两Influential入口未读成正文，初始范围未全闭合不置成功cursor。RTeAAL方法/七核消融/逐设计最佳选择、PSU实际8算子/24回写与转换日志分离可核，B简述非A/非独立复现。Lifetime LCA替代估计、RowArmor三仿真范围、PACT双模式/内核及缺两节点harness边界入状态。
- 2026-11-01 code/evidence：CUDA官方API核0.3 tag/published_at/prerelease，99e571f静态代码确认设备1.99.1与host/Tile1.98不同pin、typed/unsafe义务、DeviceOp retain以及Qwen合成权重/hidden输入。cuTile正式仍0.4，项目A/B与当前发布增量分别判断。AICR runtime/phase/skipped/默认fail-on-error代码可读，文中1.4.2不当1.5验证；Megatron7262仅三调试文档已合并，不当默认新tracer。仅读公开静态文本到tmp，未安装/执行外部代码、运行GPU/训练/集群或改主机。codex0.166、llama0.8与b构建、Relay0.11.0与0.11.1beta分开；tokbench/SWEserve release失败后root补查，不记无更新。
- 2026-11-01 quota/capacity：官方定向搜索、Help paid/reset正文核验，仍既有规则且更新时间不证明新事件；社交不可得，未确认新符合条件公告，monitor四字段全部保留，不重复Day25/Day22/补偿。未购买/消费reset或改设置。Archive新增6轮换6保留旧结论/触发；RTeAAL从Deferred移入避免重复，四容量30/20/20/20。

- 2026-10-31（保存准备 2026-10-31T01:19:21+08:00）：当日报开始不存在；已完整读PROMPT1504行、ReviewState3196行，截断处另读补齐。25h窗口10-29T23:57:20+08:00至10-31T00:57:20+08:00，并逐源独立旧cursor补漏。固定46源入口尝试、40 ActiveGH/Watch可得范围轻检；5Paper/5GH/5Watch/6Deferred到期增量复评，Codex0.166 stable提前触发。先写当日日报再原子换状态；PROMPT、旧日报、模型/推理、窗口/ai-2不改，不新聊天。
- 2026-10-31 sources：已闭合且最新不变的23源仅刷新成功时间。NVIDIA新gds-diag/NemoClaw及OpenAI新ModelSpec/训练偏好/安全报告均完成候选判断，但有限列表未闭合旧09月范围，不推进三字段。HF补读第二页已到09-28但旧项未核齐，不据日期跨越宣称闭合；DeepMind/Claude/OpenAI有限历史、Safety404、动态空/timeout与Zhipu异常旧页、MiniMaxNews/Lattner/LMSYS/Raschka/LLVM历史继续保留。Linux发现两新stable，历史未闭合保留。DeepSeek X/知乎抓取不可得，本轮设备锁定且无可用browser/IAB，不能浏览器补读，三字段全部保留；主页/Updates仍17日。
- 2026-10-31 research：arXiv AI/LG/CL各50可见标题初筛，HF Papers/OpenReview/ACL及GH Trending/Explore可得候选已筛；DolphinRouting/Raincheck、量子实验/世界模型及两个HF候选仅摘要观察，区分首发与上榜日。5到期论文仍原v1；Miles原文64GPU/16节点纠正两处状态，不改旧日报。DecisionRAG热查询/构建成本、Arena多目标及heldout/总搜索成本、RCAtlas case/verifier边界保留，Arena作者core入口确认但未执行。ASPLOS25余4Best完成初筛，初始范围未全完成不置成功cursor；奖项不自动升级质量/成熟度，旧文仍可优先深评。
- 2026-10-31 GH/verification：Codex官方release API核prerelease=false与UTC原时间，原PR权限归属/推理双计回归可读；未更新客户端或改设置。llama0.8 stable与b12015 pre、OpenShell0.1.6与dev分开；tokbench/SWEserve release失败以当前作者root补查，不记无更新。Modular实际核心目录补证据、不声称build；Muse原DuelLab仍10-22且生成谱系限制保留M2。GDS网页raw缓存失败后仅下载官方公开静态源码到tmp，读all/mount/config/result及cufile_config关键主路径与测试断言；配置文件补gdscheck漏键/环境覆盖与整体fallback分开，不运行Agent skill/外部代码、主机诊断/GPU测试、安装或改系统。Archive轮换3项保留结论/触发，容量30/20/20/20。
- 2026-10-31 quota：官方定向搜索与Help reset/paid正文已核；更新时间不当新政策，规则仍已知，未确认新的符合条件公告。Tibo社交抓取不可得且无browser，未闭合历史，monitor四字段全部保留，不重复Day25/Day22/补偿提醒，不买credits/消费reset、不推断用户资格。日报正文无额度信息。

- 2026-10-30（保存准备 2026-10-30T01:21:19+08:00）：当日报开始不存在；完整读取PROMPT1504行、ReviewState3148行（截断段已分段补齐），25h窗口10-28T23:58:32+08:00至10-30T00:58:32+08:00，另按逐源独立旧cursor补漏。固定46源入口均尝试，40个ActiveGH/Watch作可得范围轻检；4Watch/17Deferred到期复核，Codex0.165与EdgeLLM0.11.1新stable触发提前复评。先写日报后原子替换状态，PROMPT/旧日报/模型/推理/窗口/ai-2不改，不新聊天。
- 2026-10-30 sources：OpenAISecurity新misalignment、Anthropic科学资助、AliyunLing、PyTorch2.15及vLLM ML4经候选评估跨旧cursor后推进。DeepSeekX浏览器最新仍10-20并见10-17/10-02；知乎75/posts加载后明确请登录查看，三字段保留。其他已闭合不变源只刷新成功时间；OpenAI有限列表/Safety404、DeepMind/HF/Claude有限历史未跨旧项、NVIDIA未闭合09-23、动态空/timeout的Qwen/ModelScope/Zhipu/Seed/Hunyuan与MiniMaxNews/Lattner/LMSYS/Raschka/LLVM及Linux历史均保留全部旧字段，不把本轮入口访问写成全历史完成。
- 2026-10-30 research：arXiv AI/LG/CL可见标题、HF Papers、OpenReview/ACL、GH Trending/Explore/Hub候选已筛可得范围，新增TAO/RealCLI只摘要观察且区分HF上榜日与论文原日期。17Deferred逐项版本/方法/可得资产复核；PLM明确空仓，DontSkip仍will release，SemantEq确认作者固定工具链/入口到M1资产；Rounding HTML失败改读PDF，RedFuser后段失败保留。会议官方奖项与3Influential入口、SmoothE原/优化artifact推进，CXLfork/NUCA403不记无代码；不因奖项为>90天旧文强补栏目。
- 2026-10-30 GH/verification：Codexstable0.165与alpha0.166.6、llama0.8与b11982 pre区分；EdgeLLM0.11.1为新增CLI/Windows/量化路径而非只按patch号当bugfix，项目B无独立结果不升。tokbench/SWEserve release失败后作者root恢复；Navier浏览器直接确认两次提交。Nemotron现卡/Plotly旧M2、PushEFA/同机IPC与AV merged52228、uncompute随机shot/局部proof边界保留，未确认新独立复跑。本轮未运行外部仓库、安装依赖、GPU/付费云测试或改当前模型。Archive轮换4项保留旧结论/触发，容量30/20/20/20。
- 2026-10-30 quota：官方News/Help reset及paid全文、Tibo未登录列表和Day25原帖核验，新套餐limit调整符合重要规则变化，保存后仅当前窗口首次提醒，正文不含额度通知。Pro200取消下调并维持当前Work/Codex，不能再乘2；不推断用户套餐/资格，不消费reset/购买或改模型。原帖显示10-30 00:56时区未另确认，采用effective today措辞；Help新更新时间非新政策证据。10-18以来完整社交历史仍未闭合，monitor成功时间保留，仅更新last_seen/last_alerted去重。

- 2026-10-29（保存准备 2026-10-29T01:15:35+08:00）：今日文件起始不存在；完整读取PROMPT1504行与ReviewState3091行，25h窗口2026-10-27T23:55:21+08:00至2026-10-29T00:55:21+08:00，并按独立旧cursor补漏。固定46源入口、40GH/Watch轻检；22论文/4GH/2Watch及10Deferred到期处理；llama0.8/Relay0.11新stable触发提前复评。先日报后状态，不改PROMPT/用户模型/窗口/heartbeat，不新聊天。
- 2026-10-29 sources：Triton3.9已报并跨旧版、Anthropic drugs/GSA两项完成评估跨旧S1，推进；已闭合不变源仅刷新时间。DeepSeekX浏览器最新仍10-20并见10-17/10-02旧项；知乎75/posts加载后明确请登录查看，保留未初始化。OpenAI有限列表/404 Safety、Claude有限11条虽三新文已评但未跨10-05、NVIDIA新GPU/游戏两项已处理但未跨09-23，均保留；DeepMind翻到page2到08月却未闭合09-02旧项，HF翻两页至09月但旧10-09项不见且promoted混作者，均不伪造成功。Qwen/ModelScope/Seed/Hunyuan动态空、Zhipu最新可见08-26与旧09-17不符、MiniMaxNews/Lattner/LMSYS/Raschka内容不全、LLVM/Linux历史未闭合，游标三字段不动。
- 2026-10-29 discovery/reviews：arXiv AI/LG/CL可见部分标题、HF Papers/Hub重大模型、OpenReview/ACL和GH Trending/Explore入口核验；新增HoS/Concordat/MultiState仅摘要入最小Deferred，不冒称全量列表已读。22到期论文arXiv版本未变，04010/10715 HTML失败明确保留；作者可见核心/资产与定向外部检索未确认新独立全链路验证。ACE发现作者代码，核launcher及namespace根映射，M1资产成立但阈值/校准语义需对齐，不误断嵌套目录缺实现。ScienceIDE部分公开、NCP近似spec与target-only、HarnessZero三checkpoint边界保留。
- 2026-10-29 Deferred/conference：RTLRepairBench/AKV方法与仓、BeNice固定点失败/合成负载、Ngram码本scale、CausalMasks12层重训非24层修复均复核；Apple与Softmax HTML404后读PDF，Softmax新v2及Megatron8476外部局部反馈已报并移Archive。官方ASPLOS26剩3HM Canon/Spoq2/Graphiti本次初筛，其他届次/Influential仍待，不能填初始化完成cursor；LinearLayouts旧编译器对照与MSCCL++2/8GPU复跑门槛推进。没有为会议栏目凑篇。
- 2026-10-29 GH/verification：OpenShell0.1.6认证/控制连接/driver恢复/实验HA读release与PR4821/4864；单k3d不当物理失效/分区/HPA实测，项目B、具体增量A。llama0.8 stable与b119xx pre分开，Relay0.11 stable与RC已有内容去重，Codex stable0.165与alpha0.166.5分开。tokbench/SWEserve/torchspyre/InfraBench/Helion release失败不记无更新，SWEserve与InfraBench核心恢复。仅本地stdlibfloat32标量演示分母舍入1、修正loss3.046e-8；未安装/执行外部仓库、GPU测试或云训练。Archive轮换4项保留既有结论/触发，容量30/20/20/20。
- 2026-10-29 额度：官方News/Help reset、paid、speed及Tibo未登录主页/原帖/完成回复核验；Day23已完成且无确认的领取/有效期操作价值，明日good news不当额度预告，因此不提醒；Day22已提醒不重复。Help页刚更新不等规则新增，历史10-18以来社交范围未全闭合，成功时间保留，last_alerted不动；不消费reset/买credits/改模型。

- 2026-10-28（保存 2026-10-28T01:09:49+08:00）：当日日报起始不存在，25h窗口2026-10-26T23:56:08+08:00至2026-10-28T00:56:08+08:00，按旧cursor另补漏。固定46源全部入口访问；40个GH/Watch轻检，2GH/5Watch及9Deferred到期处理，Active论文无到期。先最终日报后状态，PROMPT/旧日报/用户模型设置不改、不新聊天。
- 2026-10-28 sources：Security CodeRabbit单篇已评为缺定量技术增量不入选，PyTorch ASR已报、Aliyun11新增功能评估后跨旧项，推进；其他当前latest不变且闭合源仅刷新时间。OpenAI News/Index/Product/Research有限列表未达旧cursor，Safety404；DeepMind历史未全闭合，Claude有限列表新nonprofit与10-22 formal verification已处理但未跨10-05，HF含Ai2新文而历史未全处理，NVIDIA两新文已筛/报但未跨09-23，均保留游标。Qwen/ModelScope/Seed/Hunyuan动态空、Zhipu超时、Lattner/LMSYS不完整和LLVM/Linux历史未闭合，保留；Linux7.2.13/6.18.59当前不变不伪造新技术推荐。DeepSeekX浏览器恢复列表仍10-20且越旧项，知乎正确75/posts加载后空/登录要求，未初始化；一次误用96地址404后按PROMPT纠正。
- 2026-10-28 discovery：arXiv AI/LG/CL各可见50项标题、HF Daily Papers和Hub/Trending、OpenReview/ACL入口扫描；新增DecisionRAG/Arena/RCAtlas仅摘要初筛进入最小Deferred，不冒称全部433/426等条目已读。其余会议批次继续：新增RowArmor/RTeAALSim/PACT HM，未将Best或artifact互换；已到期ISAMORE/PFLLM/vCXLGen推进资产/方法核验但完整强基线仍待，均11-04。新文默认观察，没有为科研栏目降门槛。
- 2026-10-28 reviews/light：TileGym与tokbench、Runai/vLLM/torchspyre/tokenizers维持原级/边界，移11-04；math新079/378已报。DLite补核LiteSpec训练和draft页，HF自动生成示例不证明vLLM集成；ALIAS repo404，PACE resident含buffer且DSQ不含fine-tune，UserSWE需执行EqualPass且raw内部会话不公开，FrontierCS私有100+仅计划。RC3更新OTLP策略/计价等不当stable，llama b11932仍pre；Codex stable0.164与alpha0.166分开；release失败tokbench/SWEserve/torchspyre/InfraBench/Helion不记无更新。模型卡访问不冒充实质修订。
- 2026-10-28 额度：News/Help reset、paid、speed及Tibo未登录原帖核验；Day22明确Terra相对Sol在API和订阅2倍使用量，按模型用量影响首次提醒，非总限额提高或未来reset，不推断本用户资格；原帖显示03:24未另核时区，不强称精确北京时间。历史社交范围10-18以来仍未全闭合，成功时间保留。只更新去重，不消费reset、不买credits、不改模型。Archive轮换4项保留结论/触发，容量30/20/20/20。

- 2026-10-27保存前补核：对release失败及无release仓补读core README。Tenstorrent采样契约因疑似增量提前核代码与结构化测试，普通sampling/grammar与spec acceptance区分；未核实日期或完整sampled spec支持，不写新发布，B不变移11-03。无硬件测试。

- 2026-10-27（保存 2026-10-27T01:09:40+08:00）：起始当日日报不存在；25h窗口2026-10-25T23:56:56+08:00至2026-10-27T00:56:56+08:00，另按各源旧cursor补漏。全部固定源入口访问，40个Active GitHub/Watchlist轻检；2论文/1GitHub/2Watch到期复评，4项Deferred含会议批次处理。先保存最终日报再状态；PROMPT/旧日报/用户模型与窗口设置不改，无新聊天。
- 2026-10-27 sources：Anthropic新增S1申报无技术增量已处理后跨旧Skills，推进；其他已闭合源当前latest相同才刷新。DeepSeekX未登录完整列表仍10-20且过旧cursor；知乎明确请登录后查看，不初始化。OpenAI News/Index/Product/Research有限列表未到旧cursor，Safety404；DeepMind旧历史仍待，Claude分页失败，HF第二页恢复至09月但混合来源历史候选未全处理，NVIDIA新文已报但未跨09-23全部范围，均保留。动态空页Qwen/ModelScope/Seed/Hunyuan、Zhipu返回早于旧值、Lattner/LMSYS无可靠枚举、LLVM/Linux历史未全闭合，原值保留。Linux7.2.13/6.18.59新维护版已见，无足够技术实体推荐，不伪造历史成功。
- 2026-10-27 reviews：Dropout仍A/M0，OSWorldScience B/M1、AIPerf A、ReplaySSM A/M1均无新增完整独立验证，移11-03；Replay直接确认07月merged PR非今天新采用。EmbeddingGemma新增Stuga公开数据文本检索评测，根仓可读、子目录失败，有限M2并简报，不称M3；Nativ设备测量未本地复跑。AMTP关闭KV cache/单次无seed与SSA注意力层速度口径、TokenEnergy局部拟合边界记入Deferred，均移11-03，不仅摘要数字强推。
- 2026-10-27 light：Runai3.0.21新增NUMA重同步与维护，原10-28定期保留；与MissionControl配套商用2.26不混为一版本线。llama b11900仍Pre-release，模型解析/能力API/测试等维护不重复MMQ；Codex0.164/Miles0.1.3/AIPerf0.13/RelayRC2等未确认重大新发。tokbench/SWE-Serve/torch-spyre/InfraBench/Helion release失败不记无更新，访问模型卡不冒充修订。AIPerf prefill限流闭环与coordinated omission已核，不重复版本新闻。
- 2026-10-27 会议：ASPLOS两届官方名单再次核验，新增RedFuser/M2XFP/SuperOffload三项2026 HM初筛，不称Best；全部资产/正文深评尚待，剩余批次继续10-28，其他会议未冒称完成。Archive轮换Specter至最小Deferred，新增MissionControl；Active Paper/GitHub/Watchlist/Archive仍30/20/20/20。
- 2026-10-27 额度：OpenAI Docs及官方News/Help reset/paid/speed和Tibo未登录列表/Day21完整原帖核验。10-26 13:21仅称today reset，七天措辞不是可执行未来reset日程，未给资格/领取/到期新条件，不提醒。Help更新时间不等新规则；last_seen更新，last_alert保持，10-18以来社交历史未全闭合不推进成功时间。不购买/消费reset、不改设置；ai-2仅view未改动。

- 2026-10-26发布项补核：llama.cpp最新b11880仍Pre-release，上一b11879含已合并PR29948，作者固定PP性能/算子测试已读并补入B/中简述；非decode/独立测量，项目原B与定期10-31不变。先保存最终正文修订再状态。

- 2026-10-26（保存 2026-10-26T01:14:00+08:00）：当日日报起始不存在；25h为2026-10-25T00:04:02+08:00至2026-10-26T01:04:02+08:00，并行逐源旧cursor补漏。所有固定源访问、arXiv AI/LG/CL/HF Papers/OpenReview/ACL与GitHub Explore/Trending作可得范围发现；已知40个Active GitHub/Watchlist轻检。Active/Watchlist无定期到期项；DeepSeek论文因新服务证据提前复核但B/M1不变。12项到期Deferred含会议批次已处理并安排后续；无新模型或普通条目凑数。先写日报再状态，PROMPT及旧日报不改，不覆盖模型、窗口或heartbeat。
- 2026-10-26 source：vLLM新可见10-23DeepSeek P/D/Wide-EP原文及3个实现PR已核并补报，随后遇旧GLM Part2，闭合推进。其余已闭合源当前latest与旧项相同刷新；Moonshot完整列表恢复11-07旧项，Global NASK仅规范当前标题非新事件。OpenAI News/Index/Product/Research有限列表未到旧cursor、Safety404；DeepMind/Claude/HF/NVIDIA历史范围仍未全部处理，Qwen/Seed/ModelScope/Hunyuan动态空、Zhipu当前可见日期早于cursor、LMSYS导航与Lattner非枚举、LLVM/Linux历史未闭合，保留原值。DeepSeek X最新仍10-20；知乎加载后登录墙，未初始化。
- 2026-10-26 light：release可见Codex0.164、Miles0.1.3、cuTile0.4/oxide0.2.1、AIPerf0.13、Relay RC2/OpenShell0.1.5等；未把预发布/nightly或updated模板当重大新发。tokbench/SWE-Serve/torch-spyre/InfraBench/Helion release与Push页面失败，不记无新增。模型卡访问不等新revision或全文深评。DeepSeek曲线来自另一团队但不等原论文全部质量/成本独立复现。
- 2026-10-26 会议：2026/2025官方名单再核后分批初筛Linear Layouts/MSCCL++两篇HM、CXLfork/SmoothE两篇Best，奖项分类与作者摘要/方法资产分开。其余22项左右候选及其他会议尚待后续；未深评、未伪造会议成功cursor。Active Paper/GitHub/Watchlist/Archive仍30/20/20/20，Archive最旧Flint转最小Deferred，新增一项服务技术复盘。
- 2026-10-26 额度：OpenAI Docs、News、Help reset/paid/speed正文及Tibo未登录列表/完整后续帖已核。Day20 reset后称all propagated（10-25 14:06），引用By midnight PST的旧时点；本轮已完成而非未来预告，未给可领取资格/有效期/新规则，不满足本任务提醒条件，不输出占位或重复补偿提醒。last_seen更新，last_alert不变；10-18以来旧社交历史未全部闭合，last_successful_scan不推进。未购买、消费reset或改设置。

- 2026-10-25（保存 2026-10-25T01:16:00+08:00）：当日日报起始不存在；25h窗口2026-10-24T00:00:57+08:00至2026-10-25T01:00:57+08:00，并行各源旧cursor补漏。固定实时源均访问，成功闭合范围才推进；arXiv AI/LG/CL、HF Papers、OpenReview/ACL、GitHub Explore/Trending作可得范围发现。1篇到期论文、6个到期GitHub、1个到期Watchlist复评，除tokbench端点失败移10-28外移11-01；40个Active GitHub/Watchlist轻检，不把非到期访问当深评。先写日报再状态，PROMPT及旧日报不改，模型/窗口/heartbeat不覆盖。
- 2026-10-25 来源边界：OpenAI Security新containment、Kimi K3.1 Pro、vLLM GLM Part2和Raschka课程已处理并闭合至旧cursor；Engineering等当前最新与旧cursor相同的源更新时间。OpenAI News/Index/Product/Research、DeepMind、Claude、HF、NVIDIA列表未跨旧cursor，保留历史；NVIDIA本轮两篇tuner已补报、Microduck初筛，未冒充全部历史闭合。Qwen/ModelScope/Seed/Hunyuan零正文、Safety404、LMSYS不完整、Lattner非文章列表、Zhipu当前可见日期早于旧cursor、LLVM/Linux历史未闭合，游标不推进；Moonshot未额外确认完整当前范围，保留。DeepSeek X未登录列表最新仍10-20且跨旧cursor成功；知乎仍登录墙，保持未初始化。
- 2026-10-25 额度：官方News/Help与Tibo未登录profile原文核验；Day19缓存/连接/CLI更新及10-24修复帖不属于可操作reset公告。Help新增速度/usage说明不等同新赠送额度；既有paid/banked reset说明无新资格时点。不重复40k补偿提醒，last_alert不变；社交旧历史未完全闭合，monitor成功cursor保留。无提醒、不购买/兑换/更改设置。
- 2026-10-25 会议回补：ASPLOS两届名单再核，四篇2026其余Best完成作者摘要或方法概览初筛；ISAMORE repo及PDF定位，Lifetime/PF-LLM/vCXL作者摘要已读，均未深评。2026 HM/Influential及2025候选留10-26接续，其他会议尚未开始；无伪造成功cursor。Archive新增6、最早6转Deferred保留结论和触发，Paper/GitHub/Watchlist/Archive仍30/20/20/20。

- 2026-10-24（保存 2026-10-24T01:17:57+08:00）：当日文件开始时不存在；25h窗口2026-10-22T23:57:52+08:00至2026-10-24T00:57:52+08:00，另对各源独立旧cursor补漏。固定源均访问并保留失败/未闭合边界；arXiv AI/LG/CL、HF Papers、OpenReview、ACL、GitHub Explore/Trending完成可得范围发现，三篇新论文只摘要初筛。4篇到期论文、5个到期GitHub、5个到期Watchlist已复核可得主证据，均移10-31；Miles/Codex/MAX重大版本提前复评。先写当日日报再保存状态，PROMPT与旧日报不改，无新聊天/模型覆盖。
- 2026-10-24 cursor闭合：Engineering新PartII已处理，原FDE被重分类但News仍核到旧项；Global Affairs新NASK合作无具体新资产不入选；Anthropic新Skills治理已核、生命科学guest征集属招募而非研究成果，均处理后到Stubbs旧值。Modular两篇26.7合并报告、PyTorch大会回顾/大使名单无新增技术实体排除、vLLM新M3.1已报告后分别遇旧项；未变化且衔接成功源仅刷新成功时间。
- 2026-10-24 未闭合原cursor保留：OpenAI News/Index/Product/Research有限列表未到旧项、Safety404；DeepMind历史未全闭合、Claude至近期未过10-05；HF混合列表未跨10-09。Qwen主站/ModelScope/Seed/混元空动态页，智谱列表与旧latest不一致，MiniMax News仅导航，Lattner无可确认日期，LMSYS无完整枚举；LLVM release历史/Linux历史未闭合、Raschka archive最新可见08月未衔接09-29，NVIDIA至近期未跨09-23。DeepSeek知乎浏览器明确请登录后查看，保持未初始化；X完整未登录列表最新仍DeepInfer10-20，不重复昨日报。
- 2026-10-24 日轻检20 Active+20 Watchlist已做；tokbench/SWE-Serve release失败不记无更新；Relay0.11RC记预发布不冒充稳定。ADS六目录与旧博客日期已校正；AMDKernelVault重定向记录但不伪造新benchmark。Muse有限外部GameBench2反馈升M2，prompt/谱系不完整，不升M3或原能力评级；Beam自蒸馏未核实实际交付。未到期项目未重复全量深评。Archive轮换最旧6项至最小Deferred保留去重/重入，补入6项；30/20/20/20不超限。
- 2026-10-24 会议首次回补：ASPLOS2026/2025官方名单已完整读取，Best/HM/Artifact/TestOfTime区分；CounterPoint正文建模、置信区域近似、实验/消融/局限与Zenodo可得资产已核、列M1，非仅凭奖项升级。其余名单候选摘要筛选未完成，其他会议未开始，Deferred接续10-25；无伪造会议成功cursor或公告时间。
- 2026-10-24 额度：未登录官方Tibo列表及Day18原帖已核10-23 12:46，仅称that’s a reset，无未来执行时点、可领取/过期条件，不另提醒。Help paid/banked正文已读，UI<80%与assistant<=10%阈值、Pro周额度范围和全局reset不退已用banked仍属既有规则；更新时间不足证明新政策。40k错配credits已于10-23提醒不重复。10-18以来历史未全闭合，monitor.last_successful_scan仍旧值，仅更新last_seen，不消费reset或更改设置。


- 2026-10-23 用户确认将重要会议优秀论文融入论文评估：PROMPT.md 第7节纳入官方奖项发现、分类、每周补漏、最近两届已公布奖项回补与按需子栏目；质量/成熟度/容量限制沿用。首次回补尚未执行，不初始化成功游标；下一次日报从系统、编译器、LLM Systems开始分批核验，各会议独立记录进度，不重复生成10-23日报。

- 2026-10-23（保存 2026-10-23T01:19:19+08:00）：先写2026-10-23.md后更新本状态；25h为2026-10-22T00:01:18+08:00至2026-10-23T01:01:18+08:00，开始时当日日报不存在；10-22文件不改。固定实时源按旧cursor访问，arXiv AI/LG/CL、HF Papers、OpenReview/ACL、GitHub Trending/Explore均作发现初筛；Active Paper/GitHub今天无到期深评，Watchlist三项及Deferred五项完成可得证据复核。Archive由16增至20，Active仍30/20，Watchlist20。
- 2026-10-23 DeepSeek：X账号未登录可枚举10-20最新发布串及10-17、10-02/09历史，按初次近期范围初始化，DeepInfer已写日报，不因聊天解释而跳过。知乎账号列表加载后要求登录，cursor保持未初始化；单篇2095560295930508953未登录可读，核验中文正文编辑时间而非伪造首发日。未登录、未过验证、未绕过限制。API Updates与官网仍10-17条目，完整范围闭合。
- 2026-10-23 已闭合推进：Engineering最新10-22 FDE，Global Affairs10-21 cyber governance正文为政策蓝图无新的技术资产，不单独推荐；Security仍Patch。MiniMax Blog恢复枚举Mini App至M3.1旧值；Aliyun新增10-21 M3.1分发与旧MiMo已处理。PyTorch两篇10-21技术文补报至TorchTPU旧值；其他推进源均确认当前latest与旧值衔接。
- 2026-10-23 未闭合来源保持原值：OpenAI News/Index/Product/Research有限列表未跨旧cursor，Safety入口404；DeepMind历史补漏未全部闭合、Claude列表至10-08未到10-05，已核新三篇并补报，不冒称全源成功。Qwen主站/ModelScope/Seed/混元动态空页，智谱返回列表与既有最新不一致，MiniMax News仅导航，LMSYS无完整列表、Lattner无稳定日期；HF列表未跨10-09且混合Enterprise/Community。LLVM release已见23.1.4但历史变更未完整核验、Linux历史未闭合、NVIDIA列表未跨09-23，均不推进。
- 2026-10-23 GitHub轻检：20个Active release与20个Watchlist入口访问；open-code-review1.13.3正确性小修已更新版本，不提前全量深评；Codex最新可见alpha.12非稳定版。tokbench与SWE-Serve release失败、llama.cpp列表反常空，不记无更新。Nemotron第三方Plotly私有43题为M2反馈；Push外部非RDMA测量为M2，非官方EFA吞吐复现，AV仍M1；量子电路作者资产核验M0升M1并写日报。三项新推荐（DeepInfer/Titan/FlyDSL）均未本机GPU运行。
- 2026-10-23 到期Deferred：M3.1中文正文仍待权重、MiMo无新增可复跑证据；Peak-Memory和PerfR正文/版本已核但作者工具资产未定位，不虚称代码不存在；DLite确认真实推理核心与CLI/benchmark，完整训练/权重核验与独立证据仍待，移10-28，其余移10-30。新论文只摘要/资产初筛，未当天强行推荐。
- 2026-10-23 额度：OpenAI Docs skill及官方News/Help/社交原文核验；Tibo Day17原帖10-22 14:55称今天reset，无具体资格/执行时点，不能补造成未来预告；Day16缓存说明不等于领取reset。40,000账户套餐额度错配官方原帖已读，明确已修正并将单独联系/补credits，首次符合可操作补偿提醒，完成后仅窗口提醒，不写日报。Help当前UI阈值<80%与assistant需主5h/weekly<=10%区分；Pro100/200/500无5h规则虽可读，更新时间本身不足证明本轮新公告。10-18以来社交历史未完全闭合，last_successful_scan保留旧值，已确认latest和alert单独记账。

- 2026-10-22 用户要求新增订阅源：已在 PROMPT.md 纳入 DeepSeek 官方知乎 https://www.zhihu.com/org/deepseek-75/posts 与 X https://x.com/deepseek_ai，每日25h及独立cursor补漏；原API日志/官网路径保留。仅完成过知乎单篇与X单个发布串的未登录正文核验，尚未完成账号列表初始化，故两个新cursor保持未初始化。首次扫描须检查近期历史，并优先处理尚未写入日报的DeepInfer事件：知乎 https://zhuanlan.zhihu.com/p/2095560295930508953 （页面编辑于10-20 19:30，不当成首次发布时间）、X发布串 https://x.com/deepseek_ai/status/2112476496283775135 （10-20发布）。不能因已在对话解释而认定日报已补报。

- 2026-10-22（补核 2026-10-22T01:17:01+08:00）：HF列表发现的TorchNeuron profiling作为高价值后端作者定向证据入选；Nemotron3.5按重大Hub资产检测核验BF16/NVFP4/Parse模型卡，分别标注原始资产日期与公告日期。Granite Speech、Kumo Forecast及HF课程只保留最小待办；未扩展Community全量扫描。

- 2026-10-22（保存 2026-10-22T01:11:16+08:00）：先写2026-10-22.md再保存本状态；25h窗口为2026-10-20T23:57:13+08:00至2026-10-22T00:57:13+08:00。已访问全部固定源并对照各自旧cursor，处理可访问新增与漏项；当日此前无日报。22篇到期论文核对arXiv版本及定向资产，5个到期GitHub、2个到期Watchlist已复核；新论文仅初筛并列最小待办。OpenShell新正式版触发提前复评，Relay0.10.4仅轻检。
- 2026-10-22 cursor：OpenAI Security已跨Daybreak旧值，09-30推理提取与10-21Patch均已处理；Global Affairs六项历史候选正文核对后以政策/地区/培训/采用类为主，不构成当前技术推荐，闭合至10-14。Engineering新广告架构已报。Raschka通过archive恢复枚举，09-29教程已处理。PyTorch列表首项TorchTPU与旧Nine Members同日，均已处理，校正latest为TorchTPU。
- 2026-10-22 保留边界：OpenAI News/Index/Product/Research列表仍未跨旧cursor，Safety入口404；DeepMind SynthID/PrivateAI等正文可读但完整历史资产核验未闭合，PrivateAI按B级方案补报，SynthID留待办；Claude分页未跨旧值。Qwen主站/ModelScope/Seed/混元空动态页、智谱超时、MiniMax Blog/News本次仅导航，均不推进。HF主页经分页参数恢复可见Enterprise与Community列表，10-21三篇Enterprise及HF团队10-20课程已处理；定向发现Nemotron3.5资产后深核并报告，但未跨旧cursor，不能宣称官方历史已完整枚举；LMSYS空列表，Lattner无稳定日期列表；LLVM release notes不可访问，Linux主页7.2.12与目录仍仅7.2.11不一致，历史未闭合，均保留cursor。
- 2026-10-22 GitHub/Watchlist轻检：Active release和Watchlist模型/代码入口均访问；Codex稳定仍0.163.0、alpha9非正式，cuda-rust仍cuTile0.4/oxide0.2.1，其他可核验版本无重大新推荐。torch-spyre release与tokbench release失败，不将失败记为无更新。Flint模型PR62938仍Open，页面Merged字样属于关联博客PR，不混淆。Specter论文批量实验与公开batch1包明确分开。
- 2026-10-22 额度：官方News/Help与官方社交检索已执行；banked仍09-03/04及09-07既有规则，付费reset页面未确认实质新规则。社区Day16的12h caching/effective usage链接指向官方X但403，Day15仅截图。Help更新时间及auto-review免费现行说明不足以确定新公告日期；无可确认满足条件的新事件，monitor四字段保持，不提醒。ai-2本地为ACTIVE每日01:00 heartbeat；仅发现此一份日报automation配置，未设置模型或推理覆盖。

- 2026-10-21（保存 2026-10-21T01:11:54+08:00）：已先写 2026-10-21.md；25h 窗口为 2026-10-20T00:03:05+08:00 至 2026-10-21T01:03:05+08:00。固定源逐个访问并对照旧 cursor；PyTorch/vLLM 新文、OpenAI MultiLangBench 和 Mamba-2 漏项已核验报告。到期 Run:ai、双向 KV、tokenizers PR 维持观察并移至10-28；TorchNeuron交付和Mamba待办已处理。新日论文只做发现/初筛，不占满Active后强行新增。
- 2026-10-21 来源边界：OpenAI Research/Product 列表仍未跨旧值，Safety入口404；Engineering已遇旧cursor，Security与Global Affairs历史候选待完整处理，其余OpenAI cursor保留。DeepMind/Claude旧cursor补漏尚未闭合；HF列表混合官方和Enterprise/Community，未完整跨旧cursor。Qwen/ModelScope/Seed/混元动态页与智谱访问不全，Raschka/Lattner缺可确认最新枚举；LLVM release/Linux历史未闭合，LMSYS列表不完整。上述源不推进。NVIDIA正文访问恢复解决Mamba项，但全源仍未跨旧cursor，不推进。
- 2026-10-21 GitHub轻检：核验Active release及Watchlist代码/模型入口；Codex稳定版仍0.163.0，新alpha不作正式版。open-code-review1.13.2仅语言/路径维护；Relay0.10.3有凭据边界修复并简报。部分release访问失败（tokbench、SWE-Serve、torch-spyre），不声称这些仓库无更新。math历史发现10-07实质勘误，按触发规则提前复评并补报。
- 2026-10-21 额度：News/Help及官方社交定向查找已执行；社区提示Day12 effective usage和Day15 reset，但官方原帖未能直接核实，Help页更新时间本身不构成新公告。维持monitor四字段，待核实；无符合提醒条件的已确认新事件，不提醒。单纯已发生reset也不能自动等同未来预告或可领取banked reset。

- 2026-10-20（保存 2026-10-20T01:11:12+08:00）：日报已先写入 2026-10-20.md；扫描窗口 2026-10-19T00:01:27+08:00 至 2026-10-20T01:01:27+08:00。25h、逐源补漏、arXiv/HF Papers/OpenReview/ACL、GitHub/Watchlist 已执行可访问内容检查；7 个到期项维持评级并移至 10-27，Codex 新稳定版触发复评。新高价值技术复盘压缩归档，不突破 Active 容量。
- 2026-10-20 cursor 边界：仅对已确认 latest→old 范围全部检查的来源推进。OpenAI 分类页返回通用有限列表；DeepMind 历史候选仍缺关联原始论文/资产核验（SynthID Bio、Private AI Compute 等）；Claude/HF 列表未跨旧 cursor；Qwen/Seed/混元等动态页不完整；NVIDIA 新文正文失败；LLVM release/Linux release 历史未完整跨越旧值。上述源原值保留，继续补漏；不能把访问尝试视为全源成功。
- 2026-10-20 额度监控：官方 News/Help 的付费 reset 与 banked reset 说明未出现可确认的新预告；社交原帖当前不可核实，last_successful_scan、last_seen 和 last_alerted 均不推进，不发提醒。

- 2026-10-19 01:04 北京时间：完成 25h 与逐来源 cursor 扫描。DeepSeek 更新日志新增 10-17 模型与 Search/Fetch，已补报并推进该源 cursor；其他动态页或未完整跨越旧 cursor 的源保持原值。论文到期项核对 arXiv 修订，GitHub 到期项核对仓库和可访问 release；证据不足者维持等级并安排短期复核。Codex reset 仅见已发生消息，未发现符合提醒条件的可核验新预告。

## 可提前触发复评的事件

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

## 状态规模约束

- Active Paper ≤ 30
- Active GitHub ≤ 20
- Long-term Watchlist ≤ 20
- Recent High-value Archive ≤ 20

## Evidence Maturity

- M0：刚发布
- M1：作者代码 / 数据 / checkpoint
- M2：外部使用反馈
- M3：独立验证
- M4：生态影响

- 2026-11-06（保存准备 2026-11-06T01:23:01+08:00）：沿用ai-2现聊天与用户模型/推理，不建任务/聊天/子agent。完整读取PROMPT/ReviewState，11-06起始文件不存在；11-05未完成且无日报/状态提交，今日以25h窗口11-04T23:59:14+08:00→11-06T00:59:14+08:00加逐源旧cursor补漏，不伪造11-05日报。先日报后state，不改PROMPT。
- 2026-11-06 source/discovery：46入口与40GH/Watch可得范围检查；24源闭合，Security/Global/PyTorch/vLLM处理新增后推进，其余闭合源刷新。NVIDIA六新文→旧Attribution已核范围，DSXOS在触发后新到且全评待，旧三字段不推进。OpenAI有限分类历史、DeepMind/Claude旧范围、知乎403/浏览Mac锁定无通道、空动态/倒退、HF RSS缺旧cursor、LLVM/Linux缺历史全部保留；访问失败不等无新闻。AI/LG/CL各50实际标题与HFpapers、Trending/Explore发现筛选，新论文默认观察，award不升评级。
- 2026-11-06 review：101到期逐项处理为增量/部分复评，不能声称101全完成新的独立复现或完整核心审计。当前abs/HTML/README可得项保留旧评级并记录缺证；MaxKernel/HoS/Concordat/WorkFactory/LSA/ZHA版本纠正，Raincheck按官方abs撤稿、理由为披露审批而非推断技术错误。PDF通过web恢复Gemini/Canon/Spoq2/H-Houdini/MetaSapiens首段，未以坏UTF8当正文；XUI超时，未闭合项次日续查。会议初始名单/深评分开，CGO只规则/日程不填成功。cuTile0.5重大release提前复评，oxide0.3不串版本；OCR1.13.6/OpenShell0.1.7正式维护处理，llama/Codex alpha/Relaybeta和TRTnightly不当GA。
- 2026-11-06 evidence/output：六项精选，A深于B；Kimi公开card/LICENSE与vLLM长文、CUDA官方文/TileIR/MPS文档与固定tagforeign/parser/ordering测试/双GPU示例，Kinferencepolicy engine/driver/tests和NeMo42trace教程静态核；未安装、运行外部代码、申请账户权限或操作集群。新6Archive容量轮换6，保留旧结论/复入。额度核Help/官方动态/Tibo当前公开时间线及定向检索，无新确认可提醒事件；旧Day28已提醒不重报，Oct18以来历史未全闭合，monitor四字段原样保留。
