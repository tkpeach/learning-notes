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

- last_seen_item: Scaling Git at OpenAI
- last_seen_publish_time: 2026-11-02
- last_successful_scan: 2026-11-06T01:23:01+08:00

## OpenAI Safety

- last_seen_item: Our framework for reporting model misalignment
- last_seen_publish_time: 2026-09-16
- last_successful_scan: 2026-09-18T01:12:00+08:00

## OpenAI Security

- last_seen_item: Daybreak Red is now available in AWS GovCloud (US-East)
- last_seen_publish_time: 2026-11-04
- last_successful_scan: 2026-11-06T01:23:01+08:00

## OpenAI Global Affairs

- last_seen_item: Setting a new standard for responsible AI infrastructure
- last_seen_publish_time: 2026-11-05
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Google DeepMind Blog

- last_seen_item: Introducing Gemini 3.8 Flash and 3.8 Flash Cyber
- last_seen_publish_time: 2026-09-02
- last_successful_scan: 2026-09-24T01:12:00+08:00

## Anthropic Newsroom

- last_seen_item: AI for Science expands to foundations and institutions
- last_seen_publish_time: 2026-10-28
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Claude Blog

- last_seen_item: How Cresta turned CX expertise into an agent builder on the Claude Agent SDK
- last_seen_publish_time: 2026-10-05
- last_successful_scan: 2026-10-06T01:36:00+08:00

## DeepSeek Updates

- last_seen_item: Opening up the in-house search API
- last_seen_publish_time: 2026-10-17
- last_successful_scan: 2026-11-06T01:23:01+08:00

## DeepSeek Homepage

- last_seen_item: DeepSeek-V4.1-Flash-1017 更新与 Search/Fetch API
- last_seen_publish_time: 2026-10-17
- last_successful_scan: 2026-11-06T01:23:01+08:00

## DeepSeek Official Zhihu

- last_seen_item: 未初始化
- last_seen_publish_time: 未初始化
- last_successful_scan: 未完成

## DeepSeek Official X

- last_seen_item: DeepInfer announcement thread — https://x.com/deepseek_ai/status/2112476496283775135
- last_seen_publish_time: 2026-10-20
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Qwen Blog

- last_seen_item: Qwen3.8-LiveTranslate: Names the speaker. Carries the meaning.
- last_seen_publish_time: 2026-09-18
- last_successful_scan: 2026-09-21T01:10:00+08:00

## Qwen Chinese Blog

- last_seen_item: Qwen3Guard：实时安全，逐词响应
- last_seen_publish_time: 2025-09-23
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Aliyun Model Studio New Models

- last_seen_item: antdigital/Ling-3.1-flash
- last_seen_publish_time: 2026-10-29
- last_successful_scan: 2026-11-06T01:23:01+08:00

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
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Moonshot Platform Blog

- last_seen_item: Kimi 开放平台：新功能发布记录
- last_seen_publish_time: 2025-11-07
- last_successful_scan: 2026-11-06T01:23:01+08:00

## ByteDance Seed Blog

- last_seen_item: SeedRealtime 音视频全双工大模型发布：走向全模态自然交互
- last_seen_publish_time: 2026-08-05
- last_successful_scan: 2026-09-21T01:06:00+08:00

## MiniMax Blog

- last_seen_item: 插件即应用：MiniMax Code Mini App 正式发布
- last_seen_publish_time: 2026-10-22
- last_successful_scan: 2026-11-06T01:23:01+08:00

## MiniMax News

- last_seen_item:
- last_seen_publish_time:
- last_successful_scan:

## MiniMax Model Release Notes

- last_seen_item: MiniMax M3.1 Flash
- last_seen_publish_time: 2026-10-19
- last_successful_scan: 2026-11-06T01:23:01+08:00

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

- last_seen_item: Static Memory Planner for MLIR: A GSoC 2026 Journey
- last_seen_publish_time: 2026-10-19
- last_successful_scan: 2026-11-06T01:23:01+08:00

## MaskRay

- last_seen_item: Who pays for Clang
- last_seen_publish_time: 2026-10-12
- last_successful_scan: 2026-11-06T01:23:01+08:00

## John Regehr

- last_seen_item: Looking for Missed Alarm Bugs in a Formal Verification Tool
- last_seen_publish_time: 2024-09-04
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Chris Lattner

- last_seen_item:
- last_seen_publish_time:
- last_successful_scan:

## Modular Blog

- last_seen_item: MAX is now source available and open to everyone / Modular 26.7: Opening up MAX
- last_seen_publish_time: 2026-10-22
- last_successful_scan: 2026-11-06T01:23:01+08:00

## PyTorch

- last_seen_item: Call for Proposals: PyTorch Day China 2026
- last_seen_publish_time: 2026-11-04
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Triton

- last_seen_item: Triton 3.9.0 Release Notes / v3.9.0
- last_seen_publish_time: 2026-10-28T02:56:00+08:00
- last_successful_scan: 2026-11-06T01:23:01+08:00

## MLIR / LLVM Project Updates

- last_seen_item: LLVM 23.1.1
- last_seen_publish_time: 2026-09-08
- last_successful_scan: 2026-09-18T01:12:00+08:00

## vLLM

- last_seen_item: Introducing Kinference: An Open Source Inference Control Plane for vLLM and Kubernetes
- last_seen_publish_time: 2026-11-04
- last_successful_scan: 2026-11-06T01:23:01+08:00

## SGLang

- last_seen_item: SGLang and Miles Add Day-0 Support for DeepSeek-V4.1
- last_seen_publish_time: 2026-09-10
- last_successful_scan: 2026-09-21T01:06:00+08:00

## SGLang GitHub Releases

- last_seen_item: v0.5.23
- last_seen_publish_time: 2026-11-03T06:14:10+08:00
- last_successful_scan: 2026-11-06T01:23:01+08:00

## CUDA / NVIDIA Developer Technical Updates

- last_seen_item: Diagnose Distributed AI Workload Failures with NVIDIA Attribution
- last_seen_publish_time: 2026-11-03T07:39:34+08:00
- last_successful_scan: 2026-11-04T01:17:35+08:00

## Lilian Weng

- last_seen_item: Harness Engineering for Self-Improvement
- last_seen_publish_time: 2026-07-04
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Sebastian Raschka

- last_seen_item: Build Your Own Reasoning Model: A Full Video Course
- last_seen_publish_time: 2026-10-24
- last_successful_scan: 2026-10-28T01:09:49+08:00

## Chip Huyen

- last_seen_item: Common pitfalls when building generative AI applications
- last_seen_publish_time: 2025-01-16
- last_successful_scan: 2026-11-06T01:23:01+08:00

## GCC Releases

- last_seen_item: GCC 13.5
- last_seen_publish_time: 2026-09-11
- last_successful_scan: 2026-11-06T01:23:01+08:00

## Linux Kernel Releases

- last_seen_item: Linux 7.2.6
- last_seen_publish_time: 2026-09-14
- last_successful_scan: 2026-09-21T01:06:00+08:00

---

# Codex Usage Monitor State

- last_successful_scan: 2026-10-18T01:05:00+08:00
- last_seen_announcement: Tibo Day28 Banked2/2 https://x.com/thsottiaux/status/2117035794678546764；11-02原帖匿名可读，串接Day26预告下两天banked及11-01 Banked1/2。新增第二批banked reset，未公布全部资格/有效期，按账户Available/History确认；不是自动刷新当前usage。
- last_seen_publish_time: 2026-11-02（原帖UI07:27，显示时区未独立确认；不推断精确北京时间）
- last_alerted_announcement: 10-30首次提醒 Tibo Day25 https://x.com/thsottiaux/status/2115850175868727621：称即日起Pro100/200/500及Business Premium所有usage limits翻倍；同时明确Pro200现有Work/Codex用量维持、取消下调，不能解读为在当前有效额度上再次乘2；dot扩展额度继续且与默认usage分开。 仅在日报和状态成功保存后于当前窗口发送；此前Day22 Terra消耗差异已10-28提醒、40k补偿已10-23提醒。 11-03首次提醒Day28 Banked2/2 https://x.com/thsottiaux/status/2117035794678546764：符合资格账户的新banked批次，到账/到期以Available/History为准；本次报告和状态保存成功后发送，不自动redeem。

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
- last_review: 2026-11-03
- next_review: 2026-11-10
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
- last_review_result: 11-03到期：仍09-04v1，正文补核超参转移与CS-3硬件局限；定向官方研究者/论文资产查询未确认作者完整核心recipe或非Cerebras独立复跑，引用既有drop_path实现不当本工作资产，A/M0保留，不重复推荐。

## 2609.04523

- title: MaxKernel: Agentic Kernel Generation for TPUs
- url: https://arxiv.org/abs/2609.04523
- direction: AI 系统 / 编译器 / TPU kernel agent
- first_seen: 2026-09-08
- last_review: 2026-11-06
- next_review: 2026-11-07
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
- last_review_result: 11-06增量复评：官方abs最新v2（11-02 UTC），已恢复当前HTML；TPU三种agent路径与已有核心资产复核，但未完成v1→v2逐项差异和独立成本复跑，不当已确认重大提升，B/M1保留，短期续核。

## 2609.05228

- title: ACE: Adaptive Calibration-Free Expert Skipping for MoE-based LLMs
- url: https://arxiv.org/abs/2609.05228
- direction: MoE / 推理效率 / Serving
- first_seen: 2026-09-08
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1及ACE贡献估计/校准边界增量检查；原root阈值与README一致性待证，未完成独立质量/安全复跑，B保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-07
- last_review_result: 11-06增量复评：官方abs版本检查完成，HTML本轮未恢复；作者仓release空不能证明无源码变化，旧质量/资产结论保留，正文与完整证据复评待补。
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
- last_review: 2026-10-31
- next_review: 2026-11-07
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
- last_review_result: 10-31 arXiv仍v1，复核原100步案例与作者0.1.3资产；原文为64张GPU、16台四GPU节点，32 rollout/32 training，更正旧状态64台GB300两处。前30步中位值与短跑不等长期稳定性，论文B/M1保留。

## 2609.04971

- title: BeaconKV: Key-Value Cache Compression Guided by Beacon Queries for Efficient Large Reasoning Model Inference
- url: https://arxiv.org/abs/2609.04971
- direction: LLM Serving / KV cache / 长上下文推理
- first_seen: 2026-09-10
- last_review: 2026-10-31
- next_review: 2026-11-07
- last_review_result: 10-31 arXiv仍v1，作者BeaconKV实现与评测入口可读；未确认新正式serving集成或独立同条件质量/延迟复跑，B/M1保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v2（10-15），方法与85任务评测框架增量复核；轨迹分析只覆盖一个E2EO任务的局限仍需保留，未完成独立总预算复跑，不升级。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v3（10-09），复核gold泄漏/任务范围与执行oracle；现有可信资产不等独立标签审计，既有评级保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1，harness与LoRA联合演化问题/作者评测增量核；未补全总搜索预算、冻结测试及独立跨模型复跑，不升级。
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
- last_review: 2026-11-06
- next_review: 2026-11-07
- last_review_result: 11-06增量复评：abs当前版本可核，HTML本轮未恢复；LUMIA旧核心与性质边界保留，不把摘要可得当完整复评，短期续查。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v2（10-14），部署相关安全/utility权衡方法增量复核；未追加独立跨域适应攻击与预算审计，既有等级保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v3（09-16），低比特注意力方法与局限复核：未评估Qwen3-32B以上，agent/coding有效性未知；release空不当无代码变化，B保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v2（10-07），重复数据与MoE设置复核，规模至1B激活边界不外推frontier；未追加独立长训练复跑，既有评级保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1，模板/跨sandbox页冗余与压缩目标复核；缺完整独立尾延迟、泄漏/隔离与总内存成本审计，既有等级保留。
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
- last_review: 2026-10-31
- next_review: 2026-11-07
- last_review_result: 10-31 arXiv仍v1，8B200代理实测与Rubin/LPX解析投影区分；未确认真实异构集群/调度器新资产和独立复跑，B/M0保留。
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
- last_review: 2026-10-31
- next_review: 2026-11-07
- last_review_result: 10-31 arXiv仍v1，作者AMDKernelVault当前核心、CPT/SFT/RL及HIP/Triton资产可读；仓重定向并非新性能证据，外部讲解不当独立跨ROCm复跑，B/M1保留。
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
- last_review: 2026-10-31
- next_review: 2026-11-07
- last_review_result: 10-31 arXiv仍v1，推进正文方法及任务/轨迹边界；三个Kotlin仓库4.9pp的方差限制未消除，未定位可核验新增完整核心复现包，不把引用的第三方GitHub当作者资产，B/M0保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1，plan injection与monitor评测边界复核；不把单一actor/monitor组合泛化为普遍不可监控，独立适应攻击证据未补齐。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v2（09-28），冻结模型线性读出routing方法复核；skill库漂移/训练成本与完整独立对照仍待，既有等级保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v2（09-15），readiness gate/分解/反馈结构复核；证明产物与LLM自评必须分开，未补独立数学核验及总搜索预算。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1，明确1000环境仍为开发目标，reference-verifiable科学代码不等开放科学发现；独立外审与reward-hacking审计尚缺，既有等级保留。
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
- last_review: 2026-11-02
- next_review: 2026-11-09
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
- last_review_result: 11-02 到期核仍09-17v1；62009官方API确认UTC10-29T19:20:18合并，61395与61725仍Open，最新stable0.32于10-18早于合并。新系统增量另报，原论文B/M1保留。外部LocalInferenceLab09-28四卡运行记录可读但超频且未核完整质量/压缩消融，不当全论文M3；新2610.35671安全报告仅摘要初筛，独立身份/资产/全评估待核，不能替代KV成本验证。

## 2609.20519

- title: SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness
- url: https://arxiv.org/abs/2609.20519
- direction: Coding Agent / Harness / Context Compression / Evaluation
- first_seen: 2026-09-19
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1，harness可迁移机制与局限复核，当前从单一LLM轨迹优化而跨backend触发不足；README可读，未新增独立多backend质量/总成本复跑。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1，源代码到RL任务/verifier的机制复核；可运行环境数量不能替代oracle可靠性，独立标签/预算及完整资产待证。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v2（09-21），符号等价round-trip实验复核；限树结构算式，不据此推出自然语言通信统一极限，独立跨任务验证待。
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
- last_review: 2026-11-06
- next_review: 2026-11-07
- last_review_result: 11-06增量复评：abs当前v1可核，但HTML本轮未恢复；未完成正文/资产新增复评，不升级或宣告无变化，短期续查。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1，context cliff与scaffold固定开销局限复核；只比较推理时history管理，不含训练记忆/外部memory，未新增独立尾部成本验证。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1、作者README可得，53任务与多处执行修改/verifier范围增量复核；个别attempt缺可用patch/verifier被排除，不把通过当全实现正确，独立部署验证待。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：当前v1，自修改agent与后续轮次作为被优化对象的方法复核；未补冻结留出/全搜索成本和独立递归收益证据，既有等级保留。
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
- last_review: 2026-11-03
- next_review: 2026-11-10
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
- last_review_result: 11-03到期：仍09-30v1，作者当前README与论文方法/局限可读；26个应用使用判定中22有执行代码证据、4依赖叙述并人工复核，GUI坐标难识别应用。既有grader/任务资产不等全部VM及独立oracle审查；未确认独立新增验证，B/M1保留。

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
- last_review: 2026-11-03
- next_review: 2026-11-10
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
- last_review_result: 11-03到期：官方releases空，当前README含signed64位request seed/slot compaction、selective host readback及边界责任，host/device随机流不保证相同；block-output不支持用host sampler替换整canvas。支持范围、设备故障后的恢复和真实硬件一致性仍须单独验证，未安装/运行，B保留，不以文档新增当stable。

## AI-Hypercomputer/accelerator-agents

- repo: AI-Hypercomputer/accelerator-agents
- url: https://github.com/AI-Hypercomputer/accelerator-agents
- direction: AI 系统 / 编译器 / 自动 kernel 优化
- first_seen: 2026-09-08
- last_review: 2026-11-01
- next_review: 2026-11-08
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
- last_review_result: 11-01 当前作者core/MaxCode/MaxKernel与release可得范围复核，未见稳定release；仍为TPU工具合集且非Google正式支持产品。未核实新的独立TPU总成本、失败恢复或跨DSL迁移复跑，维持B，不把已有论文代码重当新增。

## NVlabs/cuda-oxide

- repo: NVlabs/cuda-oxide
- url: https://github.com/NVIDIA/cuda-rust/tree/main/cuda-oxide
- direction: GPU 编译器 / Rust / CUDA SIMT kernel
- first_seen: 2026-09-09
- last_review: 2026-11-01
- next_review: 2026-11-08
- status: active
- quality: B
- personal_value: high
- last_release: cuda-oxide/v0.3.0（官方published_at=2026-10-31T08:07:37Z，北京时间16:07，prerelease=false；tag 99e571f）
- last_commit_or_major_delta: 0.3：设备编译stable1.99.1、共享host runtime0.5与CuTe预览；native MIR/Pliron/LLVM/PTX与CuTe/CUTLASS路径分开。默认Qwen结构benchmark不是完整真实文本质量评测。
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
- last_review_result: 11-01 新0.3.0正式版与99e571f源码已核：设备stable1.99.1/rustc-dev，host和Tile另pin1.98；共享runtime与CuTe预览构成A/高技术增量，项目B/early-stage保留。CuTe仅sm100a/120a、动态同步仍作者负责；Qwen基准默认合成权重/hidden输入、层footprint非全VRAM，未独立验证。已单独入选。

## NVlabs/cutile-rs

- repo: NVlabs/cutile-rs
- url: https://github.com/NVIDIA/cuda-rust/tree/main/cutile-rs
- direction: GPU 编程 / Rust / tile-level DSL
- first_seen: 2026-09-09
- last_review: 2026-11-06
- next_review: 2026-11-13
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
- last_review_result: 11-06提前复评：0.5正式tag已确认，与oxide0.3分开；CUDA13.5预览需配套assembler与tilelib，Rust声明unsafe、调用方义务与编译检查分开。token/跨GPU system release-acquire/alias fence不是同一保证，公开ordering测试compile-only，双GPU有限覆盖。未运行或取得独立端到端数据，A/M1保留，已归并今日CUDA条目。

## radixark/miles

- repo: radixark/miles
- url: https://github.com/radixark/miles
- direction: LLM 后训练 / 分布式系统 / RL infrastructure
- first_seen: 2026-09-10
- last_review: 2026-10-31
- next_review: 2026-11-07
- status: active
- quality: A
- personal_value: high
- last_release: v0.1.3（2026-10-23 北京时间11:25）
- last_commit_or_major_delta: P2P双pinned buffer、写错误失败、权重版本/故障隔离与全异步状态恢复；旧rollout checkpoint不兼容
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
- last_review_result: 10-31 正式版仍0.1.3，权重版本/P2P与恢复资产增量复核；原规模是64张GPU、16节点非64台GB300。新小规模故障测试不能替代原大规模训练复现，项目A保留。

## openai/codex

- repo: openai/codex
- url: https://github.com/openai/codex
- direction: Coding Agent / Harness / Sandbox / Developer Infrastructure
- first_seen: 2026-09-11
- last_review: 2026-10-31
- next_review: 2026-11-07
- status: active
- quality: A
- personal_value: high
- last_release: 0.166.0 / rust-v0.166.0（官方published_at 2026-10-29T19:47:53Z；北京时间10-30 03:47，prerelease=false）
- last_commit_or_major_delta: 0.166：resume/fork恢复来源明确的权限快照；持久化推理用量是否已包含标记，避免重复计账导致过早compaction；保留显式覆盖及旧记录回退。未改当前模型/推理设置。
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
- last_review_result: 10-31 0.166正式版触发提前复评；官方API published_at=10-29T19:47:53Z即北京时间10-30 03:47。核release、PR57227权限快照归属/显式覆盖与57839推理计账去重，回退兼容保留。项目A、本次增量B；作者回归测试非本机已运行，不推断桌面版本/当前聊天设置已变。

## JustVugg/colibri

- repo: JustVugg/colibri
- url: https://github.com/JustVugg/colibri
- direction: LLM Inference / MoE / Memory Hierarchy / Storage Streaming
- first_seen: 2026-09-15
- last_review: 2026-11-02
- next_review: 2026-11-09
- last_review_result: 11-02 新2.1正式版提前触发；官方API、tag静态park.h/GGUF文档与GLM/DSpark测试可读，恢复范围/缓存身份不满足时回原重读路径。默认link不重量化，非全后端逐位一致或量化质量保证；测量最佳两次与DSpark负例已报。项目实际quality=B，纠正此前结果文字误称A；未build/跑GPU，维持B/M1。
- status: active
- quality: B
- personal_value: high
- last_release: v2.1.0（官方published_at=2026-10-31T12:50:50Z，北京时间20:50，prerelease=false，704a3f6）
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
- last_review: 2026-11-04
- next_review: 2026-11-11
- status: active
- quality: B
- personal_value: high
- last_release: v1.5.1（2026-09-22）；GitHub release 已核验，修复 wheel 中 .cuh/.rs/JSON 资源打包
- last_commit_or_major_delta: 11-04当前README支持矩阵列Blackwell/CUDA13.1+和Ampere/CUDA13.2+；原始变更日期未核，不当今日发布，release仍1.5.1。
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
- last_review_result: 11-04到期：官方release仍v1.5.1（09-22），当前README可读，现列Blackwell CUDA13.1+、Ampere13.2+及作者验证声明；不以未核原始变更日期的支持矩阵当今日发布。旧Mamba2前向示例非新wheel，独立端到端/反向/跨平台复跑未补齐，维持B。

## alibaba/open-code-review

- repo: alibaba/open-code-review
- url: https://github.com/alibaba/open-code-review
- direction: Coding Agent / Code Review / CI / Deterministic Harness
- first_seen: 2026-09-15
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：正式1.13.6（11-05 UTC）正文核：显式false流式覆盖保持、只重写bot自身summary，Starlark/C#规则与provider展示；维护增量可信，未新增独立AACR公平性/漏报证据，不另推荐。
- status: active
- quality: B
- personal_value: high
- last_release: v1.13.6（2026-11-05T11:49:27Z）
- last_commit_or_major_delta: 正式1.13.6（11-05 UTC）正文核：显式false流式覆盖保持、只重写bot自身summary，Starlark/C#规则与provider展示；维护增量可信，未新增独立AACR公平性/漏报证据，不另推荐。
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
- last_review: 2026-10-31
- next_review: 2026-11-07
- last_review_result: 10-31 作者主仓六类目录及原有说明可见，既有5月/7月文章不当本期新增；未确认跨架构端到端收益与独立复跑，A保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：正式版仍0.11.1，当前README可读；已有统一CLI/FP4准备等上轮结论保留，未完成独立并发/质量成本补证，不重复旧发布。
- status: active
- quality: B
- personal_value: high
- last_release: v0.11.1（原发布说明2026-10-28；GitHub显示28 Oct 17:53，未据无时区摘要强换算）
- last_commit_or_major_delta: 0.11.1新增统一CLI/交互chat/Windows x64源码构建/NVFP4-A16与RTX JIT缓存，以及KV缩放和模板等正确性修复；未独立复跑。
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
- last_review: 2026-10-31
- next_review: 2026-11-07
- last_review_result: 10-31 作者当前主树实际可见GraphCompiler/AsyncRT/MLRT/Target/Cache/Licenses，补充核心实体可得性；仍按26.7既有交付处理，不据目录存在声称构建成功或统一开放许可。未本机build或独立性能复跑，A保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：官方releases返回空、README可得；单backend轨迹/harness迁移局限复核，空release不代表无源码变更；未追加独立复跑。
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
- last_review: 2026-11-03
- next_review: 2026-11-10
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
- last_review_result: 11-03到期：官方release仍0.13.0（09-24）；当前README/真实prefill_concurrency测试可读，测试用mock TTFT和客户端request_start→首token区间判重叠，排除取消/错误项。该区间不等真实GPU prefill调度；closed-loop偏差与独立开放负载尾延迟待核，A保留。新可选tdigest安装说明不当端到端性能证据。

## huggingface/tokbench

- repo: huggingface/tokbench
- url: https://github.com/huggingface/tokbench
- direction: LLM Systems / Tokenization / Benchmark
- first_seen: 2026-09-22
- last_review: 2026-11-04
- next_review: 2026-11-11
- last_review_result: 11-04到期：官方releases API成功返回空；当前README复核ID hash一致性gate、load与encode计时拆分、单线程和重复文本控制。公开语料与不可再分发code-mixed/agentic traces分开；未确认新独立公平性/Python路径证据，B保留，不由release空断言无源码更新。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：官方releases空、README可得，与论文条目去重；当前执行verifier边界与资产可参考，独立生产收益未补证，维持。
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
- last_review: 2026-11-06
- next_review: 2026-11-13
- status: active
- quality: B
- personal_value: high
- last_release: v0.1.7（2026-11-04T03:24:39+08:00）
- last_commit_or_major_delta: 新stable0.1.7（UTC11-03T19:24）正文核：OCSF仅1.8且旧设置忽略、MicroVM实际sandbox UID、pool配置校验、私有CA与OTLP传输/认证；direct DNS目的地检查修正。既有项目B/M1保留，独立安全审计未补；维护/升级信息不抢本期主推荐。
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
- last_review_result: 11-06增量复评：新stable0.1.7（UTC11-03T19:24）正文核：OCSF仅1.8且旧设置忽略、MicroVM实际sandbox UID、pool配置校验、私有CA与OTLP传输/认证；direct DNS目的地检查修正。既有项目B/M1保留，独立安全审计未补；维护/升级信息不抢本期主推荐。

## NVIDIA/NeMo-Relay

- repo: NVIDIA/NeMo-Relay
- url: https://github.com/NVIDIA/NeMo-Relay
- direction: Agent / 执行运行时 / 可观测性 / 策略中间件
- first_seen: 2026-10-01
- last_review: 2026-11-06
- next_review: 2026-11-13
- last_review_result: 11-06增量复评：stable0.11.0与0.11.1-beta.1分开，当前README可得；未发现可据以升级的正式release，但未做全commit差异/独立复跑，保留已有结论。
- status: active
- quality: A
- personal_value: high
- last_release: 0.11.0（2026-10-28T09:34+08:00，正式版）
- last_commit_or_major_delta: 0.11稳定相对0.10线：framework hook刷新、policy先于cache与typed result等；RC已有修复不作首次新增。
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
- last_review: 2026-10-31
- next_review: 2026-11-07
- last_review_result: 10-31 正式版仍3.0.0，当前训练/数据路径与EOS、loss归约等既有边界增量复核；未确认独立长训新结果，A保留。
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
- last_review: 2026-11-06
- next_review: 2026-11-07
- last_review_result: 11-06增量复评：最新b12128仍prerelease，不能当新GA；0.8既有正式版结论保留，本轮未完成其后所有nightly源码/回归审计，短期续查。
- status: active
- quality: B
- personal_value: high
- last_release: v0.8.0（2026-10-28T20:47+08:00，正式版）；另有b119xx预发布
- last_commit_or_major_delta: 0.8.0正式引入LFM3多模态与实验流式音频/服务端realtime，随LFM3合并报道，不把旧已合入架构全部重新算新。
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
- last_review: 2026-11-06
- next_review: 2026-11-07
- status: watchlist
- quality: A
- maturity: M1
- personal_value: high
- watch_reason: 官方模型卡已能核验架构、局限、内部安全比较及前沿风险阈值措辞；更细训练规模、外部任务复跑和部署安全验证仍缺。
- trigger_events:
  - 独立长任务与代码修复评测
  - 模型卡或安全报告实质更新
  - 成本、延迟和工具行为的真实工作负载复跑
- last_review_result: 11-06增量复评：官方14页PDF通过web解析恢复，首页仍Published October2026；抓取时间不当修订时间，未做逐页差异/新的独立任务复跑，保留A/M1，短期补核。

## dsx-ai-factory/run-ai

- type: github
- title: NVIDIA Run:ai open-source GPU orchestration platform
- url: https://github.com/dsx-ai-factory/run-ai
- direction: Kubernetes GPU 调度 / 多租户资源治理 / 工作负载抽象
- first_seen: 2026-10-14
- last_review: 2026-11-04
- next_review: 2026-11-11
- status: watchlist
- quality: A
- maturity: M1
- personal_value: medium-high
- watch_reason: NVIDIA 于 2026-10-13 开放 Apache-2.0 单仓源码，含控制面、集群组件、安装器、本地 Kind 路径及规模测试；尚缺可复现的相对现有调度器的真实集群收益。
- trigger_events:
  - 第三方部署或性能复现
  - 正式 release 与安装兼容矩阵
  - Workload Map / GPU Fractioning 的生产反馈
- last_review_result: 11-04到期：官方仍3.0.22，当前核心README/部署边界可读；11-02排队upsert/Advice API等维护release已于11-03轻记。Workload Map的Nova采用属于另一项目，不能移作Runai独立集群收益；未确认新独立规模/效率证据，维持A/M1。
- last_release: 3.0.22（2026-11-02T08:34:26Z）
- last_commit_or_major_delta: 11-03轻检新3.0.22：删除runner后跳过已排队external-workload upsert、导入Heimdall Advice API与依赖维护；新release未替代原正式复评日。

## vLLM bidirectional KV transfer

- type: project
- title: Bi-Directional KV Transfer for Multi-Turn Agentic Workloads
- url: https://vllm.ai/blog/2026-10-12-bidirectional-kvxfer-multiturn-agentic-workload
- direction: 多轮 Agent serving / KV 缓存 / prefill-decode 分离
- first_seen: 2026-10-14
- last_review: 2026-11-04
- next_review: 2026-11-11
- status: watchlist
- quality: A
- maturity: M1
- personal_value: high
- watch_reason: vLLM v0.21.0 实现与可复现实验显示长多轮提示 TTFT 改善，作者评测关闭 prefill 前缀缓存；仍须验证真实缓存命中、KV 保留显存与多节点失效。
- trigger_events:
  - 独立多会话复现
  - 路由器与 KV TTL 生产改进
  - 与高命中前缀缓存的对照
- last_review_result: 11-04到期：原作者方法/配置仍为v0.21、NIXL、1P1D P5en/EFA，prefill prefix cache关闭。跨轮KV复用与TTL/路由的收益条件保留；没有核到新独立高命中缓存、多会话失效及显存总成本证据，不重复旧TTFT数字，A/M1保留。

## 2610.13778 / ReplaySSM

- type: paper / github
- title: ReplaySSM: Cache SSM Inputs, Not State
- url: https://arxiv.org/abs/2610.13778
- direction: 混合模型推理 / SSM 状态 / 推测解码 / 低精度
- first_seen: 2026-10-13
- last_review: 2026-11-03
- next_review: 2026-11-10
- status: watchlist
- quality: A
- maturity: M1
- personal_value: high
- watch_reason: 作者论文、vLLM 研究 fork、benchmark 脚本和框架集成 PR 支持核心机制；batch 256 的 1.20～1.47 倍 decode step 加速来自作者指定的四模型单卡配置，batch 1 无增益。
- trigger_events:
  - 上游框架正式 release
  - 独立跨硬件复跑
  - 长生成低精度质量验证
- last_review_result: 11-03到期：仍10-09v1，当前作者README细分Mamba/GDN、标准/MTP、emulated quant及B300低精度CuTe；已有框架合并PR与生产采用声明不等本日新增。先前48018/16464历史合并保留，其他PR逐个release映射和独立长生成质量/吞吐未闭合；A/M1保留。

## google/embeddinggemma-2

- type: project
- title: EmbeddingGemma 2
- url: https://huggingface.co/google/embeddinggemma-2
- direction: 多模态嵌入 / 代码检索 / 端侧 RAG
- first_seen: 2026-10-12
- last_review: 2026-11-03
- next_review: 2026-11-10
- status: watchlist
- quality: A
- maturity: M2（有限外部文本检索；公开复现目录已恢复，未本机复跑，不代表原多模态/代码主张M3）
- personal_value: high
- watch_reason: 官方权重与模型卡可读；新增外部文本检索对照提醒原文本检索不可直接迁移。仍需完整公开资产与长上下文/多模态、低维及跨设备独立验证。
- trigger_events:
  - independent retrieval benchmark
  - device-level latency and memory reproduction
  - framework integration or checkpoint revision
- last_review_result: 11-03到期：官方当前card及Stuga原文复核；首次恢复stuga-dev/experiments/embed-bench目录与README，src/scripts/results/test入口、固定数据revision、paired区间与19GB未提交向量缓存说明可得。仍MIRACL3语种BF16文本61.1/55.5旧结果；BRIGHT117题为探索且非代码检索，2048截断、不测多模态/8K，未本机复跑，不升全模型M3或重报旧分数。

## openai/math

- type: github
- title: OpenAI mathematics manuscripts and proof artifacts
- url: https://github.com/openai/math
- direction: AI for science / 数学 / Lean 形式化验证
- last_review: 2026-11-04
- next_review: 2026-11-11
- watch_reason: 2026-10-06 首次公开 722 份手稿、372 个家族和部分 Lean 形式化；公开产物可核验，但未形式化结果可能有错，独立数学审查与命题语义核对仍待积累。
- trigger_events:
  - independent mathematical review
  - Lean formalization expansion
  - material corrections or retractions
  - independent build and proof audit
- last_review_result: 11-04到期：当前公开README仍区分研究手稿与部分Lean资产，release API空不等无更新；10-26已报的079/378材料不重复。未核到新独立数学确认或完成依赖/命题语义审计，不将全部手稿视为形式化定理，保留观察。

## torch-spyre/torch-spyre

- type: github
- title: PyTorch backend for IBM Spyre AIU
- url: https://github.com/torch-spyre/torch-spyre
- direction: 异构加速器 / PyTorch PrivateUse1 / Inductor / 推理运行时
- last_review: 2026-11-04
- next_review: 2026-11-11
- watch_reason: 2026-10-08 PyTorch 技术文章给出从二次建图到原生设备、驻留张量及有序队列的完整重构和 Granite 3.3 8B 对照；仓库有核心代码、文档与测试，但外部构建需 IBM 软件栈开发版本，缺独立复跑。
- trigger_events:
  - reproducible public build
  - independent performance reproduction
  - operator or model coverage expansion
  - upstream integration or release
- last_review_result: 11-04到期：当前核心README仍要求IBM软件栈development build；官方release API空，不凭空列表否定源码迭代。未确认可公开独立构建整栈及真实设备收益复跑，既有PrivateUse1/队列重构不重报。

## Muse Spark Open

- type: model
- title: Meta Muse Spark Open 816B-A42B
- url: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- direction: 多模态开放权重 / MoE / Agent Serving
- first_seen: 2026-10-17
- last_review: 2026-10-31
- next_review: 2026-11-07
- status: watchlist
- quality: A
- personal_value: high
- main_evidence: 官方 BF16/NVFP4 权重、模型卡、评测方法及 HF 部署说明；816B/42B，文本/图像/音频/视频输入。
- missing_evidence: 独立同条件代码 Agent 评测、长上下文成本/准确率、完整安全报告、真实多租户吞吐。
- next_review_focus: 模型卡/许可更新、vLLM/SGLang 性能、第三方同口径复跑。
- last_review_result: 10-31 官方10-15模型卡与资产可读；DuelLab原页仍10-22 public release，搜索摘要后续日期不当新实验。prompt/生成谱系与独立重复不足保留，GameBench局部外部反馈仍M2，不升原始模型/serving主张到M3，A保留。
- maturity: M2（有限外部使用/游戏程序评测；不代表原始能力主张被独立复现）

## Beam 501B-A23B

- type: model
- title: Reflection Beam 501B-A23B
- url: https://reflection.ai/beam-model-card
- direction: 开放权重 / 文本 Agent / MoE / 后训练
- first_seen: 2026-10-17
- last_review: 2026-10-31
- next_review: 2026-11-07
- status: watchlist
- quality: A
- personal_value: high
- main_evidence: 2026-10-16 权重正式发布；BF16/FP8/NVFP4、Apache 2.0、模型卡、部署和 TRL/Miles 配方。
- missing_evidence: 独立同 harness 的代码任务/推理 token 成本对照、长上下文生产表现；自蒸馏配方尚待发布。
- next_review_focus: 第三方复跑、自蒸馏配方实际交付、量化与 serving 成本。
- last_review_result: 10-31 官方模型卡BF16/FP8/NVFP4、1M与评测设置可读；本轮未确认自蒸馏完整recipe实际交付或独立同harness量化/serving成本复跑，不以列表收录升级证据，A保留。

## Zephon

- type: paper
- title: Elastic Determinism for Online, Stateful Foundation Model Data Loading Pipelines
- url: https://arxiv.org/abs/2610.03087
- direction: 分布式训练 / 数据加载 / 弹性确定性
- first_seen: 2026-10-17
- last_review: 2026-10-31
- next_review: 2026-11-07
- status: watchlist
- quality: A
- personal_value: high
- main_evidence: 论文与 PyTorch 技术文章、TorchTitan 集成代码；16→8/32/64 GPU 恢复时全局 batch hash 一致，DCLM/FineWeb 消融跨度明显缩小。
- missing_evidence: 独立大规模复跑、复杂动态课程/多模态 pipeline 的吞吐与恢复成本。
- next_review_focus: 主线上游集成、不同集群配置的恢复成本和外部复现。
- last_review_result: 10-31 arXiv仍10-02v1，当前作者Pipeline/checkpoint/restore实现入口及PyTorch作者集成文复核；canonical_replicas可整除与global batch条件保留，同batch非同loss/权重。未确认独立跨拓扑/恢复成本新结果，A保留。

## jerrysfls/HyQuant

- repo: jerrysfls/HyQuant
- url: https://github.com/jerrysfls/HyQuant
- direction: LLM Serving / Attention / KV cache / Triton
- first_seen: 2026-09-12
- last_review: 2026-10-31
- next_review: 2026-11-07
- last_review_result: 10-31 当前作者核心与既有量化/补丁入口可读；未确认新正式框架集成或独立同条件质量—延迟结果，原评级保留。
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
- last_review: 2026-10-30
- next_review: 2026-11-13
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
- last_review_result: 10-30 浏览器直接核main提交历史，仍只有09-10 f9e8bc5与09-08 8937a8f，弥补网页抓取缓存较旧的局限。未确认独立数学语义审查或新proof build结果，维持B；未本地运行Lean。

## ifm-ai/uno

- type: github
- title: Uno: Unlocking Lossless Speedups in LLMs via Discrete Diffusion
- url: https://github.com/ifm-ai/uno
- direction: LLM 推理 / speculative decoding / 离散扩散
- last_review: 2026-10-31
- next_review: 2026-11-07
- watch_reason: 核心代码、训练 recipe、评测与 checkpoints 已公开，但截至本次复评仍未见稳定 release、主流 serving 集成或独立端到端复现，转入低频观察。
- trigger_events:
  - stable release
  - vLLM / SGLang integration
  - third-party reproduction
  - production adoption
- last_review_result: 10-31 当前作者AR/diffusion权重、Psi-Spec与评测入口可读；lossless采样分布性质不等硬件吞吐免费提升，未确认新的正式serving集成或独立端到端结果，原评级保留。

## NVIDIA/TensorRT-Model-Connect

- type: github
- title: TensorRT Model Connect
- url: https://github.com/NVIDIA/TensorRT-Model-Connect
- direction: C++ 推理运行时 / 模型接入 / TensorRT / 验证契约
- last_review: 2026-11-06
- next_review: 2026-11-13
- watch_reason: 已公开核心代码、Qwen 端到端路径、模型 family 描述符、C++ runtime DSO 与 E2E oracle；截至 2026-10-08 未确认新的稳定 release 或独立硬件复跑，继续低频观察。
- trigger_events:
  - stable release
  - broader model qualification
  - independent hardware reproduction
  - ABI or bundle contract change
- last_review_result: 11-06增量复评：release仍trtmc-nightly-20260814，API prerelease=false不改变nightly命名语义；当前README可得，未新增独立适配资格，保留观察。

## one2piece2hello/faibench_Frontier_InfraBench

- type: github
- title: Φ-Bench / Frontier InfraBench
- url: https://github.com/one2piece2hello/faibench_Frontier_InfraBench
- direction: AI 系统 / Coding Agent / Kernel / Runtime / Benchmark
- last_review: 2026-11-06
- next_review: 2026-11-13
- watch_reason: 85 项任务与离线评分仍可用，但当前未见稳定 release、独立跨硬件复跑或正式榜单；与同名活跃论文维持独立观察。
- trigger_events:
  - stable release
  - independent agent evaluation
  - cross-hardware recalibration
  - benchmark revision or leaderboard
- last_review_result: 11-06增量复评：作者README可得、releases空；公开基础设施任务/评测入口不等全部独立复现，未完成新核心commit/强baseline审计，保留。

## redhat-et/vllm-helion

- type: github
- title: Helion vLLM Linear Backend
- url: https://github.com/redhat-et/vllm-helion
- direction: LLM Serving / GPU Kernel / AOT Autotuning
- last_review: 2026-11-01
- next_review: 2026-11-08
- watch_reason: 2026-10-11 复评未确认上游合入、独立端到端 benchmark 或跨硬件结果；作者 fork 已开放 Helion 线性后端、预调配置与 benchmark 工具，逐形状调优及维护成本仍待验证。 2026-10-18 复评仍未确认上游合入或独立同配置端到端复现。
- trigger_events:
  - vLLM upstream merge
  - independent benchmark
  - Blackwell or AMD end-to-end result
  - autotuning cost reduction

---
- last_review_result: 11-01 可读作者README仍明确not upstreamed；C++改动需源码构建，VLLM_USE_PRECOMPILED不充分；H100与指定Helioncommit、三量化格式及逐shape预调配置有实际入口。未确认新的上游release映射或独立同配置端到端结果，不以其他Helion算子实验替代该fork验证。

## nvidia/Nemotron-3.5-Super-VL

- type: project
- title: NVIDIA Nemotron 3.5 Super VL
- url: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- direction: 开放多模态 MoE / Agent 推理 / 量化与缓存
- first_seen: 2026-10-16
- last_review: 2026-11-06
- next_review: 2026-11-07
- status: watchlist
- quality: A
- maturity: M2
- personal_value: high
- watch_reason: 120B-A12B 权重、技术报告、NVFP4 与服务配方已公开；需要独立同任务的质量/延迟/成本分层复现。
- trigger_events:
  - 独立 Agent 与视觉任务复跑
  - 量化、LiLiCorr、Dynamo 的消融与跨硬件结果
  - 权重、模型卡或许可实质变更
- last_review_result: 11-06增量复评：官方模型页可得，原多模态/低比特资产结论保留；未完成此次模型卡逐项差异或独立长任务/质量成本复评，短期续核。


## huggingface/tokenizers#2508

- type: project
- title: BERT / Unicode normalizer optimization
- url: https://github.com/huggingface/tokenizers/pull/2508
- direction: tokenizer / CPU 性能 / 检索服务
- first_seen: 2026-10-16
- last_review: 2026-11-04
- next_review: 2026-11-11
- status: watchlist
- quality: A
- maturity: M1
- personal_value: high
- watch_reason: 原团队提供待合并 PR、分语种性能矩阵和复现代码；中文及短文本有回退，需确认合并与正式发布。
- trigger_events:
  - PR merge 与稳定版发布
  - 独立语种/长度矩阵复跑
  - 中文性能回退修复
- last_review_result: 11-04到期：官方PR API仍open/draft=true、16commits、merged=false、merged_at=null；候选v1.0.0-rc.3不能证明本PR正式交付。语种回退、短文本及独立复跑仍待，A/M1保留。

## vllm/push-kv-and-adaptive-verification

- type: project
- title: vLLM Push KV connector and online Adaptive Verification
- url: https://vllm.ai/blog/2026-10-14-nixl-push-connector
- direction: prefill-decode 分离 / 推测解码 / 在线校准
- first_seen: 2026-10-16
- last_review: 2026-11-06
- next_review: 2026-11-13
- status: watchlist
- quality: A
- maturity: M2
- personal_value: high
- watch_reason: 两项 10 月 14 日漏报实现均有原团队技术文和代码；Push 的极端加速限定 1P1D/EFA 且关闭 decode 前缀缓存，AV 的收益限定可变长验证与合适 batch。
- trigger_events:
  - 独立真实生产负载复跑
  - 与前缀缓存、动态路由及双向 KV 的对照
  - AV 对更多模型对与 batch 的收益验证
- last_review_result: 11-06增量复评：原作者完整技术文可读，push KV/验证路径增量复核；仍需PD拓扑、传输/验证开销与SLO公平对照，未追加独立跨负载复跑，保留。


## 2610.22367

- type: paper
- title: Discovering state-of-the-art quantum circuits with large language models
- url: https://arxiv.org/abs/2610.22367
- direction: AI for science / verifiable search / quantum circuits
- first_seen: 2026-10-18
- last_review: 2026-11-06
- next_review: 2026-11-13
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
- last_review_result: 11-06增量复评：官方abs仍v1、HTML可得；量子线路作者方法可查，独立量子性能/搜索预算与完整核心资产验证未补齐，保留观察。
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

## aicr-dynamo-20261030

- type: systems / Kubernetes inference runtime
- title: Validated Dynamo runtime with AICR
- url: https://developer.nvidia.com/blog/build-a-validated-kubernetes-runtime-for-nvidia-dynamo/
- archived_at: 2026-11-01
- reported_at: 2026-11-01
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: UTC10-30 21:35原站10-30、本期新增。既有AICR1.0下Dynamo1.4.2固定recipe；native Frontend选路转发与GAIE/EPP选端点/Gateway代理分开，TCP请求/ZMQ事件、NATS opt-in。离线行为skipped、部署/一致性与独立性能阶段区分，代码/验收示例可读但未实集群。1.5RustEPP不计入1.4.2验证。
- reconsider_if: 指定recipe版本的新验证矩阵、独立集群故障/吞吐复跑或路由/状态一致性新证据。


## mcore-determinism-20261006

- type: systems / training correctness diagnostics
- title: Megatron bitwise determinism and debugging
- url: https://developer.nvidia.com/blog/scale-bitwise-deterministic-pretraining-with-nvidia-megatron-core/
- archived_at: 2026-11-01
- reported_at: 2026-11-01
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: 10-06原文补报、PR7262在10-30合并实际仅三份debug skill文档。固定环境独立/恢复两类bitwise契约；per-rank离线指纹、候选因果与chunk/hash碰撞边界可学，hash匹配非逐字节证明。确定性mode有拒绝项；保留MoE融合主路径再局部修复，作者低税案例非独立或任意配置保证。
- reconsider_if: 可复现独立trace/位一致训练、性能税与配置覆盖、默认实现或检查点契约实质变化。


## cuda-oxide-030-20261031

- type: GitHub / GPU compiler and runtime
- title: cuda-oxide 0.3.0
- url: https://github.com/NVIDIA/cuda-rust/releases/tag/cuda-oxide/v0.3.0
- archived_at: 2026-11-01
- reported_at: 2026-11-01
- quality: A
- maturity: M1
- personal_value: extremely high
- key_conclusion: 10-31 BJT16:07正式版；静态核99e571f实际toolchain、SIMT/Pliron与CuTe独立路径、shared DeviceOp资源保留/launch契约、CuTe仅100a/120a与动态unsafe义务。Qwen36层脚本默认合成权重/hidden输入，checkpoint另选；3.56x层footprint/warp映射对照不作完整语言质量/全VRAM或Rust优越证明。未build/GPU复跑。
- reconsider_if: 独立编译/同步正确性、真实checkpoint任务质量与端到端服务性能、支持矩阵或API兼容实质变化。


## 2601.18140-rteaal-sim

- type: conference paper / EDA and compiler
- title: RTeAAL Sim
- url: https://arxiv.org/abs/2601.18140
- archived_at: 2026-11-01
- reported_at: 2026-11-01
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: ASPLOS26 BestPaperHonorableMention官方核验，01-26v1旧文补读。FIRRTL/稀疏张量/C++核，七种展开配置+跨CPU作者三次均值；主表按设计/机器取最佳而非通用默认。实际PSU8算子/24回写及YAML→JSON管线可读，通用核编译复用非零设计转换成本。多数输入待生成，未独立语义/现代强基线复跑，B简述。
- reconsider_if: 完整语义/输入资产、独立现代Verilator/活动感知强baseline或自动选核/总转换成本证据。


## vllm-deepseek-eplb-62009

- type: systems / MoE serving
- title: DeepSeek EPLB mapping and symmetric-memory migration
- url: https://github.com/vllm-project/vllm/pull/62009
- archived_at: 2026-11-02
- reported_at: 2026-11-02
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: UTC10-29T19:20合并，11-02补报。默认后端保留、NVLink/MNNVL显式symm_mem；CPU barrier/buffer消费同步/worker错误传播与graph replay映射测试静态可核。GB300+12–26.2%为作者patched nightly叠61395、decode-only已缓存前缀，非单因/独立复现；61395/61725仍Open、stable0.32早于合并。
- reconsider_if: 完整stable映射、独立同配置质量/吞吐/故障复跑或elastic/sleep语义变化。


## colibri-210-20261031

- type: GitHub / local inference
- title: Colibri 2.1.0
- url: https://github.com/JustVugg/colibri/releases/tag/v2.1.0
- archived_at: 2026-11-02
- reported_at: 2026-11-02
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 官方API10-31BJT20:50正式版，本期补充。native GGUF link/copy不重量化、CUDA/GPU专家路径和park恢复有实体；缓存身份/形状/写入范围不满足时原重读。作者tiny测试非全模型保证，最佳两次性能与1bitDSpark降速负例保留；无独立同条件质量/吞吐，项目B。
- reconsider_if: 独立量化质量/端到端并发复跑、跨后端状态正确性或后端/发行兼容重大变化。


## workload-map-technical-20261102

- type: systems / Kubernetes workload abstraction
- title: Workload Map shared definitions and consumers
- url: https://developer.nvidia.com/blog/support-new-ai-frameworks-faster-using-nvidia-workload-map/
- archived_at: 2026-11-03
- reported_at: 2026-11-03
- quality: A
- maturity: M2（有限外部采用，非性能独立复现）
- personal_value: high
- key_conclusion: 11-02UTC16新文，本期深析；项目09月迁移/改名、v0.3正式10-21非今日首次开源。JobSet目录/SDK/校验/jq有界执行与生命周期测试静态可核；KAI native优先通用fallback不改主路径。Nova自有文档明确用Karta抽资源，支持外部采用而非调度利用率收益。
- reconsider_if: 独立接入工时/真实多租户收益、CRD版本语义/状态与mutation正确性，或新稳定兼容变化。


## cosmos-simulation-framework-20261102

- type: industry / world model systems
- title: Cosmos simulation and serving recipes
- url: https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/
- archived_at: 2026-11-03
- reported_at: 2026-11-03
- quality: B
- maturity: M1
- personal_value: medium
- key_conclusion: UTC11-02T17新文在25h内。Transfer-Auto离线双向与Sim-Auto四步滚动KV分开；当前作者guide参考rig/30FPS-camera10HzLiDAR/条件RGB对齐、checkpoint滚动字段缺失拒绝可核。预渲染WSM回放不等真正闭环或物理准确；NIM吞吐多卡并发、H2002–3倍作者条件，不外推真实策略/成本。
- reconsider_if: 独立同步/物理与策略有效性、真实闭环质量/全链成本或自定义传感器可复现适配。


## pando-scaling-git-20261102

- type: industry / source control systems
- title: Pando: Scaling Git at OpenAI
- url: https://openai.com/index/scaling-git-at-openai/
- archived_at: 2026-11-04
- reported_at: 2026-11-04
- quality: A
- maturity: M0（服务端架构/内部测量；公开客户端不等服务端实现）
- personal_value: high
- key_conclusion: 11-02原文游标补读，per-ref serializable/cross-ref causal、不可变pack与有界metadata事务/依赖、packfile-uri及代理迁移。默认只advertise trunk有重复带宽代价，内部push中位数约80%改善非通用benchmark；Pando服务端未开放，客户端补丁公开。
- reconsider_if: 公开服务端/独立容量与故障复现，或跨ref一致性与pack规划关键变化。


## claude-message-threads-20261102

- type: industry / API serving
- title: Claude message threads beta
- url: https://claude.com/resources/articles/message-threads
- archived_at: 2026-11-04
- reported_at: 2026-11-04
- quality: B
- maturity: M1（公开API与SDK路径；作者长会话测量）
- personal_value: high
- key_conclusion: 11-02公告/API文档核：只传增量减少上传，完整模型token不变，缓存另配。5min过期≤1h删除、app历史source-of-truth、404重放，fixed fingerprint/append-only/stream结束约束；SDK历史仅RAM。50万–100万token35%TTFT作者条件非全负载。
- reconsider_if: 独立多轮尾延迟/失效成本、持久/兼容语义或GA支持范围实质变化。


## sglang-v0523-20261103

- type: systems / serving runtime
- title: SGLang v0.5.23
- url: https://github.com/sgl-project/sglang/releases/tag/v0.5.23
- archived_at: 2026-11-04
- reported_at: 2026-11-04
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: 正式release UTC11-02T22:14:10；43363修已有CUTLASS MoE启动调优prefill范围，非新增通用kernel；paged专家默认OFF/单GPU，host pinned全权重GPU K槽与KV竞争，版本doc确定性/量化边界分开；mega/mono是实验可选，特定单用户数据不当吞吐。旧PR合并日期与stable分开，未运行。
- reconsider_if: 独立负载质量/冷启动-稳态收益、分页多GPU/推测支持与正式plugin兼容变化。


## aicr-rubin-preview-20261102

- type: systems / Kubernetes deployment
- title: AICR Rubin Preview deployment qualification
- url: https://developer.nvidia.com/blog/making-kubernetes-ai-ready-for-nvidia-vera-rubin-on-day-one/
- archived_at: 2026-11-04
- reported_at: 2026-11-04
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: 11-02UTC18新文：rke2/Ubuntu26.04arm64/64K、K8s≥1.34.1/containerd2.1与driver/operator/DRA配套；Preview实际testedtuple不当官方最低版本。NVLink跨节点NCCL通过不等ConnectX9RDMA数据面/MIG/训练质量均验证；只学习范围与归属，不改本机。
- reconsider_if: 正式支持矩阵/独立新硬件复跑、RDMA/MIG资格或真实端到端负载证据。


## nvidia-attribution-recovery-20261102

- type: github / training reliability
- title: NVIDIA Attribution and Recovery
- url: https://github.com/dsx-ai-factory/NVIDIA-Recovery
- archived_at: 2026-11-04
- reported_at: 2026-11-04
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: 11-02UTC22:43/23:39原文与两仓核；attempt证据与complete/partial/none、诊断/持久Advice/调度动作分层。Recovery默认observe/ackfalse、single replica、eagerrequeuefalse，appcheckpoint路径保留；experimental非prod，Slurm/Slinky而非K8snative。Attribution仓公开而Recovery仍称provider受限、pin7d6dff/生成V2客户端需核，OFF不qualify闭环；94s到动作末非训练恢复产出，采用引述不当M3。
- reconsider_if: 配套provider pin可构建/原生qualification、独立故障误报与恢复后进度验证，或稳定支持边界。


## hf-transformers-mic-20261103

- type: github / model compatibility testing
- title: Model Integration Contracts (MIC)
- url: https://github.com/huggingface/transformers-mic
- archived_at: 2026-11-04
- reported_at: 2026-11-04
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: 11-03官方blog/README/标准/evidence/runner静态核：固定缩小fixture+真实usage+平台人工baseline，文件hash与缺失输出错误，record新进程稳定检查只candidate不改approved。初始5月1catch4miss1falsealarm，补调用回溯5/5非未来召回率；Whisper仍有miss。CIreportonly、6control180prototype非全审核coverage，完整集成测试保留，未运行。
- reconsider_if: 独立回归召回/误报与维护成本、blockingCI/审核fleet范围或完整checkpoint替代的可量化证据。


## kimi-k31pro-vllm-weights-20261104

- type: industry / model and serving
- title: Kimi K3.1 Pro weights and vLLM implementation
- url: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- archived_at: 2026-11-06
- reported_at: 2026-11-06
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: 官方card/LICENSE与vLLM11-04正文已核；2.8T/104B、69KDA24DSA，索引缓存非免费，packed state/TP→token prefill与DCP容量延迟权衡；8GB300340K15.89→9.42s为作者单请求。topk溢出补传保原精确，DSpark实测AL与合成AgentX分开；权重自定义许可，创建时间非开放日。
- reconsider_if: 独立真实Agent接受率/质量-延迟-容量复跑，关键正式支持或索引/状态布局变化。


## cuda135-cutile050-20261105

- type: systems / compiler and runtime
- title: CUDA 13.5 and cuTile Rust 0.5.0
- url: https://github.com/NVIDIA/cuda-rust/releases/tag/cutile-rs/v0.5.0
- archived_at: 2026-11-06
- reported_at: 2026-11-06
- quality: A
- maturity: M1
- personal_value: high
- key_conclusion: 正式CUDA/RubinGA与cuTile0.5，tilelibinterop仍13.5预览需配套assembler/link→cubin非driverJIT。固定tag声明/ordering测试/unsafecomms示例静态核：foreign unsafe义务、token不等跨GPU同步、VMM/lifetime/两次握手；compile-only不当全硬件验证。MPSv3optin旧v2默认；未运行。
- reconsider_if: 预览转正式/版本互操作、独立硬件多GPU正确性与性能，异步生命周期或支持矩阵实变。


## openai-kernel-root-verification-20261104

- type: industry / evaluation and security
- title: A thousand fewer paths to root
- url: https://openai.com/index/a-thousand-fewer-paths-to-root/
- archived_at: 2026-11-06
- reported_at: 2026-11-06
- quality: B
- maturity: M0
- personal_value: high
- key_conclusion: 官方研究正文：948独立问题patch为内部模型/受控kernel管线，不等发布模型或全部上游接受；200抽样20走其他漏洞，最终状态要与指定根因路径双验。缓解设置与API-only成本边界保留，完整管线未开源。
- reconsider_if: 公开可复现pipeline/独立指定路径核验、上游接受与完整成本证据。


## images26-20261104

- type: industry / image workflow
- title: Images 2.6
- url: https://openai.com/index/introducing-images-2-6/
- archived_at: 2026-11-06
- reported_at: 2026-11-06
- quality: B
- maturity: M1
- personal_value: medium
- key_conclusion: 官方11-04新Flare/Sunburst与complexity/quality不同预算、标注/SVG/sprite工作流；最快秒数/整体加速为作者非自身SLO，GIF示例不当原生视频。
- reconsider_if: 独立多轮编辑保持、中文文字与尾延迟/成本，接口控制语义变化。


## kinference-20261104

- type: github / inference routing
- title: Kinference
- url: https://github.com/Kinference-AI/kinference
- archived_at: 2026-11-06
- reported_at: 2026-11-06
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 11-04作者文/README与policy engine/driver/tests静态核，KV/queue/history路由与vLLM执行分离。默认requested model，unknown/notlisted pool回普通picker，known空目的地或Reject拒绝；分类PII不当强隐私。早期v1alpha1，性能对K8sService且限定负载，未独立复跑。
- reconsider_if: 独立强KVaware基线/尾延迟，failopen/failclosed与policy revision语义、稳定API变化。


## nemo-trace-eval-harness-20261104

- type: github / agent evaluation
- title: NeMo trace to eval and harness fixes
- url: https://github.com/NVIDIA/nemoclaw-community/tree/main/examples/tools/enterprise-assistant-harness-optimization
- archived_at: 2026-11-06
- reported_at: 2026-11-06
- quality: B
- maturity: M1
- personal_value: high
- key_conclusion: 作者新文及checked-in walkthrough可读：42虚构企业轨迹→4eval、2dev2heldout×3runs，3/6与4/6→6/6；样本小且提示确认不替工具授权，冻结留出/回归/总成本关键。未安装执行。
- reconsider_if: 更多独立任务/冻结留出及权限端执行验证，跨模型收益与评测生成总成本。

# Low-value / Deferred

> 低价值或当前证据不足的条目只保留最小状态，避免重复扫描和重复深评。

<!--
- id:
  reason:
  reconsider_after:
-->

---

- id: conference-awards-initial-backfill
  reason: 11-06增量：CGO26官方Main Conference可读、定向搜索只定位奖项规则/日程，未获得获奖名单，不用up-to10%规则冒充实际获奖。ASPLOS/PLDI既有官方事实保留；本轮恢复Canon/Spoq2/H-Houdini/MetaSapiens作者PDF首段，完整强baseline/核心深评未完，初始化不得计成功。
  reconsider_after: 2026-11-07

- id: 2610.23328 / Peak-Memory Schedules You Can Trust
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30核arXiv仍v1并重读固定生成程序重排、所有权/分配契约与GPU限制；未定位可核验作者完整复现包，不把CPU编译重生失败比例或理想live-byte峰值当通用GPU节省。继续观察。
  reconsider_after: 2026-11-13
- id: 2610.23044 / Where Does Performance Go? C-to-Rust
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1，复核profile/LLVM IR/remark与行为—性能双门控；正文GitHub多为第三方基线，未定位作者工具/完整工作负载包，测试一致不等语义证明。继续观察。
  reconsider_after: 2026-11-13
- id: 2610.23787 / DLite
  reason: 11-04仍10-16v1，作者当前README/核心tree与原训练资产入口复核；history-free draft KV不消除target历史，轻顺序head/两阶段训练成本需计入。完整vLLM适配仍不能由模型页示例替代，未核到独立服务吞吐/质量新证据，M1继续观察。
  reconsider_after: 2026-11-11
- id: xiaomi/mimo-v2.6-pro-ultraspeed
  reason: 10-30阿里云原10-19条目仍可读，今日Ling上架非MiMo更新；未确认新的同口径benchmark/公开权重或复跑配方，不据速度宣传推荐。
  reconsider_after: 2026-11-13

- id: 2610.26632 / When the harness decides success
  reason: 11-02仍10-19v1；HTML404后原abs与作者当前README恢复，预注册/冻结ARC/成本账本可得，raw transcripts仍不公开且两项分析依赖它，四游戏单次配置局限未解除；M1，未确认独立完整复跑，不重复推荐。
  reconsider_after: 2026-11-09
- id: 2610.26693 / Parallel Language Models via Variational Decoding
  reason: 11-03仍10-19v1，HTML方法/资产链接复核，mandt-lab/plm内容API404，无法确认可检查作者核心；并行联合建模与额外latent计算成本仍需完整端到端验证，保留M0观察，不把404判为永久无代码。
  reconsider_after: 2026-11-10
- id: 2610.22791 / Harness-Policy Optimization
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1，核Self-HPO README中base/HPO/Self-HPO policy与harness链接、8B200/Orchard及评估入口。作者资产M1成立；独立同预算交叉组合、训练与harness搜索总成本尚未核齐，不只按均值提升推荐。
  reconsider_after: 2026-11-13
- id: FairStress / https://huggingface.co/blog/allenai/fairstress
  reason: 11-02复核作者10-20正文及主仓；仍为对称公平特定定义，300情景与扩展数据/拒答指标需分开；raw main README404不等仓库无资产。未确认独立泛化/当前直接采用需求，原M1资产结论保留，低频观察。
  reconsider_after: 2026-11-16
- id: ALTK-Evolve customer-service / https://huggingface.co/blog/ibm-research/altk-evolve-bc
  reason: 11-02作者正文与当前README核验，latest仍10-20；sup3/全部guidelines、Pass^4与mean、GPT4.1/5.5模拟及token额外成本分开。AppWorld为不同实验，不能叠成统一提升；未确认新独立同预算复跑，M1观察。
  reconsider_after: 2026-11-09
- id: AnyLanguageModel 1.0 / https://huggingface.co/blog/anylanguagemodel-1-0
  reason: 11-03作者HF原文可得，仍为既有Swift统一模型访问路径；本轮未确认新独立采用、核心机制或对当前任务更高价值的实质变化，低频观察，不按聚合日期重复推荐。
  reconsider_after: 2026-11-17

- id: 2610.28595 / RTLRepairBench
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29核当前论文与作者核心README，reset/首周期oracle与spec-only基线结论未变；5784/5775差异及单draw限制保留。作者资产M1，未独立运行形式验证，不重复推荐。
  reconsider_after: 2026-11-13
- id: 2610.28576 / Token-Energy Law
  reason: 11-03仍10-20v1，HTMLDiscussion/Limitations复核：GPU-board/full-history denseBF16、观察到的decode时间与model/hardware/runtime专用系数，不含CPU，MoE/multinode/不同graph policy需另验证；未定位作者完整测量核心或独立外推，不当免测量能耗预测器。
  reconsider_after: 2026-11-10
- id: 2610.28369 / Dont Skip the Baseline
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1，正文继续称will release code；K_eff匹配是expert activation代理，不能替代真实端到端成本与路由/通信对照。未确认研究核心复跑包，不据此断言ACE已被证伪。
  reconsider_after: 2026-11-13
- id: 2610.28577 / AKV
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29核当前论文/作者主仓与操作入口；KV操作与版本/引用/恢复契约仍需实际system核验，token费率成本不当GPU账单。未独立逐出/恢复/并发复跑，维持M1观察。
  reconsider_after: 2026-11-13
- id: 2610.28441 / Stratified Sparse Attention
  reason: 11-03仍10-20v1，作者SSA-Paper-Code当前PQIS最小核心/benchmark说明可得，M1；优化GPU版本heavy fraction固定，adaptive仍未来。1MH200 batch1注意力层1.79倍、batch16 2.96倍非全模型吞吐；完整训练/serving质量和独立复跑待，不重复早期数字。
  reconsider_after: 2026-11-10
- id: 2610.28619 / Adaptive Multi-Token Prediction
  reason: 11-03仍10-20v1，全文局限明确单序列且无KV-cache，batched缓存成本未来；4.1倍相对plain decode而相对固定window最多10%、8/10设置。未定位作者完整核心及独立真实缓存服务复跑，维持观察。
  reconsider_after: 2026-11-10
- id: 2610.24648 / EdgeKernelBench
  reason: 11-02仍10-17v1，推进方法/附录：TVM0.23修改、三后端69 agent子任务、90/155分钟同预算；三seed容差正确性与同session配对中位数/rCV分开，计时排除编译部署。尚未核齐完整one-shot/agent驱动/输出资产与独立端侧强基线，不当43.5%全任务或生产收益。
  reconsider_after: 2026-11-09
- id: RFD4-Proteina / https://developer.nvidia.com/blog/design-proteins-with-rfd4-proteina-using-reward-guided-inference-time-search/
  reason: 11-02原10-21教程与作者当前README复核，训练/采样/reward、PyPI/Diffusers与默认compile/可选BioIR有实际入口；不执行安装及主机改动。指定生成效率非湿实验设计成功率，独立全链成本与当前个人采用需求未补，低频观察。
  reconsider_after: 2026-11-16
- id: SynthID-Bio / https://deepmind.google/blog/introducing-synthid-bio/
  reason: 11-02官方09-30正文复核：三靶点作者湿实验、序列水印与AF3坐标路径分开；专家引语不是独立完整篡改鲁棒性复现，正文后续论文/全资产仍未闭合，不推进DeepMind全源，继续观察。
  reconsider_after: 2026-11-09
- id: Raschka-classifier-history-and-jev / https://magazine.sebastianraschka.com/p/classifier-history-and-jev
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：09-29教程已核原始日期及正文，主要为分类与校准解释，非新独立benchmark；当前投入优先级较低。
  reconsider_after: 2026-11-13

- id: granite-speech-5 / https://huggingface.co/blog/ibm-granite/granite-speech-5
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-21 IBM Enterprise正文已核，2B ASR/翻译及470M CTC、4.1 Plus更新真实；现阶段语音工程投入优先级低，WER/RTFx作者测量，暂不推荐。
  reconsider_after: 2026-11-13
- id: kumo-forecast / https://huggingface.co/blog/nvidia/kumo-forecast
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-21 NVIDIA Enterprise正文已核，340M MOMENT编码器+检索增强预测头及代码/权重；当前用户价值较低，未核实完整量化强baseline，暂不推荐。
  reconsider_after: 2026-11-13
- id: hf-train-agents-curriculum / https://huggingface.co/blog/huggingface/train-agents
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-20 HF团队作者课程整合，虽为Community模板但作者官方；主要归纳既有学习材料，未识别足以改变当前判断的新技术，暂缓。
  reconsider_after: 2026-11-13

- id: 2610.29932 / FrontierCS 2
  reason: 11-04仍10-21v1，全文方法补核48任务13域、保留依赖而删除论文核心实现的reference构造及held-out workload；100+private仍未来。原作者源码/论文污染、oracle隔离和公平预算未独立审计；既有M1不因本轮未恢复全部核心链接降级，不重复推荐。
  reconsider_after: 2026-11-11
- id: 2610.29767 / ALIAS
  reason: 11-04仍10-21v1，HTML行为判分、改名暴露控制与局限复核；已知任务/训练集未知时不能把所有下降归记忆。作者链接LUC-AI4FM/ALIAS本轮默认main读取404，未闭合仓库可得性，不断言永久无代码；核心可运行与独立审计仍待。
  reconsider_after: 2026-11-11
- id: 2610.29545 / PACE
  reason: 11-04仍10-21v1，HTML方法/局限补核四类Qwen hybrid GDN及decode buffer/scale内存、作者重实现baseline；不能推广所有sequence mixer或忽略长序列质量。作者完整核心/独立端到端质量成本未确认，M0继续观察。
  reconsider_after: 2026-11-11
- id: 2610.29822 / UserSWE
  reason: 11-04仍10-21v1，HTML补核EqualPass需实际重写测试通过而baseline失败、72个维护任务与20859内部用户会话；raw会话不公开，跨模型Reviewer不等独立gold。harness/泄漏隔离、预算稳定性与外部真实用户证据仍待。
  reconsider_after: 2026-11-11
- id: kumo-relational / https://huggingface.co/blog/nvidia/kumo-relational
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-21 NVIDIA Enterprise文章，非HF团队自动Tier1；定向读原文，合成关系预训练与时间截止上下文有代码入口，当前用户数据库预测投入价值较低，不因标题领先推荐。
  reconsider_after: 2026-11-13
- id: vocabx / https://huggingface.co/blog/Dharma-AI/vocabx-vocabulary-specialization
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30核原作者10-21正文，仍为待发论文预览；葡语评分Qwen3-4B/5090特定负载与计费结果不能外推通用节约77%。未确认完整复现资产，继续观察。
  reconsider_after: 2026-11-13
- id: claude-fold-subagents-20261022
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23已报B/高；按需上下文与共享主循环的工程建议，客户约2倍个案非普遍对照；有迁移资产触发再评。
  reconsider_after: 2026-11-07
- id: claude-duet-20261021
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核正确官方claude-duet与10-23安全正文，仍为美国Pro/Max候补研究预览、共享套餐额度，已报内容不重发。原始introducing-claude-duet猜测路径失败后由官方列表/搜索定位；未确认独立长时成功率/消耗和权限隔离测量。
  reconsider_after: 2026-11-07
- id: minimax-miniapp-20261022
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23已报B/中；中文原文与MiniMax-Code-MiniApps源码仓库，前端/Node/宿主分层；部分统一授权工具入口仍计划，非代码沙箱证明。
  reconsider_after: 2026-11-07
- id: claude-security-continuous-20261021
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23补报B/中；Enterprise public beta，持续扫描/修复验证与API/MCP闭环，缺独立误报漏报评估。
  reconsider_after: 2026-11-07
- id: openai-fde-20261022
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23已报B/中；EDA案例harness到公共skills/plugins，内部案例数字无公开完整工作负载，当前学习看验证路径。
  reconsider_after: 2026-11-07
- id: openai-consistent-standards-20261021
  reason: 10-23补报B/中；公告称11-20规则更新涉及直接模型访问router/gateway事先审核，SafetyIDs仍推进，接口不可假定交付。
  reconsider_after: 2026-11-20
- id: openai-google-cloud-20261021
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23正文核验：Model Garden/Marketplace与云承诺额度渠道，GA计划未来几周；无新模型技术增量，暂不推荐。
  reconsider_after: 2026-11-07
- id: openai-uber-work-20261022
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-23核原文为员工采用与合作扩展，缺新技术/可复跑方法，低重要性不纳入。
  reconsider_after: 2026-11-07

- id: helion-compileiq-20261019 / https://pytorch.org/blog/one-search-two-layers-compiler-controls-inside-pytorch-helion-using-nvidia-compileiq/
  reason: Archive容量轮换，保留已报去重；有配置接口与预调优 kernel；GB200/CUDA13.3/Triton3.8 作者重测的 kernel 收益约 4.8%/6.9%，非端到端或独立结果；保留无 ACF 基线并逐环境校验。
  reconsider_after: 2026-11-07

- id: mlir-static-memory-planner-20261019 / https://blog.llvm.org/posts/2026-08-24-gsoc-2026-static-memory-planner/
  reason: Archive容量轮换，保留已报去重；10-19 技术复盘，基础/控制流修正代码此前已合并；别名、嵌套释放与保守生命周期是主要学习价值，未证实通用性能收益。
  reconsider_after: 2026-11-07

- id: anthropic-scion / https://www.anthropic.com/engineering/redesigning-source-control
  reason: Archive容量轮换，保留已报去重；正文 10-13 发布、10-15 更新，列表 10-19 不作首发日；changeset/派生数据/在线客户端/不可变缓存值得学习，200 倍基础设施缩减为内部自报，未开源。
  reconsider_after: 2026-11-07

- id: sglang-v0.5.22 / https://github.com/sgl-project/sglang/releases/tag/v0.5.22
  reason: Archive容量轮换，保留已报去重；10-19 正式版；prefill_complete KV 分配为 opt-in，early 仍默认；特定压力负载 26.8% 吞吐/48.9% p95 TTFT 为作者结果，后续 rebase 验证仍需补齐。另修正混合模型推测解码与结构化输出的 Mamba 状态追踪边界。
  reconsider_after: 2026-11-07

- id: torchtpu-20261020 / https://github.com/google-pytorch/torch_tpu
  reason: Archive容量轮换，保留已报去重；10-20 新原生后端；公开 0.2.0 安装与文档，eager/StableHLO/PjRT 与插件路径可审查；无崩溃与数值容差检查不等价，vLLM 插件 Python3.12/v7x 与其他代际实验支持有边界。
  reconsider_after: 2026-11-07

- id: spyre-dataflow-scheduler / https://github.com/torch-spyre/dataflow-scheduler
  reason: Archive容量轮换，保留已报去重；10-20 技术文和 Apache-2.0 核心/测试/CLI；固定 LLVM22.1.3，KTIR→ScheduleIR→DFIR，以架构图合法化数据搬运，V1 局部启发式，matmul 尚待完善。
  reconsider_after: 2026-11-07

- id: 2610.31633 / BeNice!
  reason: 11-03仍10-22v1，首次恢复作者sandyresearch项目页→parcae主仓README，BeNice finetune/eval configs、训练命令与HF权重入口可得；完整核心/吞吐驱动未审计，不自动视M3。随机深度收缩不保证同固定点，须basis-shift修复；tokenizer与ClimbMix路径需匹配。23.6%/83.6%仍作者内存受限条件，真实serving独立验证待。
  reconsider_after: 2026-11-10
- id: 2610.31646 / Low-Bit N-Gram Embeddings
  reason: 11-03仍10-22v1，论文直链dualverse-ai/lowbit-ngram当前README可得，31M等五小模型、三seed/低bit微调及大模型评估命令有入口；不包含数据/checkpoint，主核心未全审计/运行。表索引与16bit scale、表内存非全LLM内存、真实吞吐/外部验证仍待；不把首次读到repo当今日新发布。
  reconsider_after: 2026-11-10
- id: 2610.31522 / Beyond Causal Masks
  reason: 11-03仍10-22v1，全文局限确认prefix invariance是必要实践检验非形式因果证明，失败需定位具体实现路径；此前24层泄漏与12层重训不混作checkpoint修复。未核作者完整核心，外部教学重构不当独立原模型复现，继续观察。
  reconsider_after: 2026-11-10
- id: decisions-api-ga-20261022 / https://openai.com/index/decisions-api/
  reason: 10-31官方10-22GA正文复核，400问题/native JSON/Live集成/缓存与驻留为已知能力；Box30例与Datadog引语不是完整独立校准/延迟测量，未确认新交付或同口径外部复跑，不重复入选。
  reconsider_after: 2026-11-07
- id: claude-google-cloud-anthropic-managed-20261022
  reason: 官方正文已核Anthropic managed完整平台/US与Global/IAM账单及data processor区别，质量B中但无当前采用需求，未入选；并非所有Google managed功能一致。
  reconsider_after: 2026-11-07
- id: agent-skills-aaif-20261022
  reason: 官方捐赠名称/域名/GitHub与治理变化已核，未确认新的格式或执行语义变更；版本治理/安全指南仍计划，当前无实施增量不推荐。
  reconsider_after: 2026-11-07
- id: litpivot-20261023 / https://huggingface.co/blog/allenai/litpivot
  reason: 10-31作者正文复核：problem/contribution/evaluation分面检索与证据修订、17人研究/5人形成性研究区分，文献片段和用户选择是主路径。未确认新独立长周期研究收益或当前采用需求，不将主观新颖性等同客观突破，不重复入选。
  reconsider_after: 2026-11-07
- id: granite-timeseries-ensemble-r1-20261022
  reason: IBM Enterprise定向评估，97配置MASE0.683对单模型0.685增益有限，CRPS不全面领先，IQR过置信风险已核；无当前用户应用价值不入选。
  reconsider_after: 2026-11-07

- id: vllm-elastic-ep-20261019
  reason: Archive容量轮换；既有结论：10-19 漏报已补；异步准备+NIXL EP 保持 CUDA Graph 地址/布局，指定 DeepSeekV4Pro/GB200 的扩容暂停0.82s、总耗时92.34s；v0.30.0 有四 GPU 扩缩容/准确率测试，非独立复现。 再进入条件：独立跨拓扑复跑、失败恢复与控制面集成。
  reconsider_after: 2026-11-08

- id: mps-2.15-20261020
  reason: Archive容量轮换；既有结论：10-20 HF 团队复盘，相关 grouped_mm/padding PR 9 月已合入；当前为候选版试用，2.16 另算。正文 MoE 5～6.5倍与小节1.3倍口径不同，日报不复述统一模型加速承诺；重点 GPU 偏移、driver memory 与 stream 生命周期。 再进入条件：正式版、独立硬件/模型复跑与2.16交付。
  reconsider_after: 2026-11-08

- id: minilangbench-20261019
  reason: Archive容量轮换；既有结论：10-19 公开，10-21 补报；SQLite3.40.1 数据库状态接口，约24k转换测试、标准272子集、隔离/去SQLite约束明确。模型分数作者自报，不能等同完整SQL/并发行为或通用工程成功率。 再进入条件：独立跨 harness 复跑、测试覆盖/污染审计。
  reconsider_after: 2026-11-08

- id: torchneuron-native-beta
  reason: Archive容量轮换；既有结论：10-21 核验代码、示例和安装已公开，torch2.14/torch-neuronx2.14.*需配套；旧同名包是XLA路径。静态shape/连续tensor限制、float64降为float32、TorchAO未交付需明确。 再进入条件：独立构建/正确性/性能复现与动态形状或数值支持改变。
  reconsider_after: 2026-11-08

- id: mamba2-cutile-20261019
  reason: Archive容量轮换；既有结论：10-19 技术文，10-21 正文恢复可读并补报；三kernel、布局/TensorMemory/自动调优和TileGym测试入口，B300前向1.14～1.82倍为作者自测，无反向/整训练收益。 再进入条件：独立复跑、反向实现与完整训练benchmark。
  reconsider_after: 2026-11-08

- id: humming-20261021
  reason: Archive容量轮换；既有结论：10-21完整技术发布；此前已存在。量化表示、三类配置与JIT可审查；8H20端到端14%～43%包含BF16→FP8激活变化，不能全归因内核；autotune仍计划。 再进入条件：独立同精度与质量复跑、autotune交付或重要硬件支持变化。
  reconsider_after: 2026-11-08

- id: asplos26-isamore / https://github.com/isamore-group/ISAMORE
  reason: 11-04恢复官方仓metadata→默认clean分支完整README，Rust nightly、egraph anti-unification、JLM/profiler/XLS及面积-延迟选择链路可得，M1。main分支404不当代码缺失；作者性能/复用数不是本日新增，PDF直链工具不支持octet-stream，完整强baseline/综合约束和语义边界深核尚未闭合，不凭Best推荐。
  reconsider_after: 2026-11-11
- id: asplos26-lifetime-aware / https://arxiv.org/abs/2509.08193
  reason: 11-01核arXiv仍04-10v2，推进寿命/算法/架构与碳模型；晶片实样与完整系统LCA/真实减废收益分开。正文承认柔性传感器等缺LCA、使用替代估计并扫描有效率，不能把大规模CO2预测当部署实绩；当前系统学习直接价值较低，保留官方Best身份但未升级。
  reconsider_after: 2026-11-15
- id: asplos26-pf-llm / https://fact-lab.hkust.edu.hk/publications/conference-paper/2025/xu-2025-pf-llm/3779212.3790202.pdf
  reason: 11-04作者15页PDF补核：static x86汇编生成hint、PC/ASLR/JIT适配边界，Qwen2.5-Coder两epoch/8H20训练、SPEC06训练与SPEC17/ChampSim留出；95%policy准确率与9.8%IPC不能混同。loader/IR适配仍未来，完整作者训练/模拟artifact和独立强baseline复跑未定位，不凭Best推荐。
  reconsider_after: 2026-11-11
- id: asplos26-vcxlgen / https://dse.in.tum.de/wp-content/uploads/2026/03/vcxlgen_asplos_preprint.pdf
  reason: 11-04作者20页PDF补核：排除compile内存缩减92%/98%，包含compile为86%/>96%；原大模型baseline1.8TB OOM，不能当完成运行的精确比例。公开README/tree与Murphi/Rumur、gem5资产M1，模型验证不等物理CXL正确。仓60/100GB与PDF近2TB预算仍需实际配置核；无独立硬件/复跑新增，不凭Best推荐。
  reconsider_after: 2026-11-11
- id: 2610.31479
  reason: 11-03仍10-22v1，HTML404后官方PDF恢复36页；补核megakernel只一模型一芯片、KV pruning缺task-quality，Metal grid同步/驻留保证与15微秒dispatch对78微秒fixed-grid开销为限定平台观察，非不可能定理；4090只部分机制对照，缺完整作者资产/多请求服务与独立复跑，继续观察。
  reconsider_after: 2026-11-10
- id: kimi-k31pro-weights-deadline
  reason: 11-06已确认官方K3.1Pro模型卡/自定义LICENSE与11-04vLLM实现，公开权重及93层/DSA/KDA细节可查；此前401不证明延期。权重创建时间不作首次公开日期，M1；已归并今日Kimi精选，后续只看独立真实负载与正式支持变化。
  reconsider_after: 2026-11-13
- id: claude-cowork-enterprise-20261023
  reason: 官方企业上线正文已核；管控/网络/凭据与效率模式有说明，但现阶段无用户企业接入需求或足够独立测量，未另报。
  reconsider_after: 2026-11-07
- id: microduck-sim-agents-20261023
  reason: 官方仿真教程可读，资产生成/环境与步态训练工作流，缺独立及sim-to-real证据；相对当前系统学习优先级低，未入选。
  reconsider_after: 2026-11-07

- id: flint-vllm-20261021
  reason: Archive容量轮换；已报结论：10-21专用镜像可用，模型PR仍Open；单Blackwell TP1小batch，NVFP4 GGUF实际W4A16/BF16KV；作者固定tree测试267passed1skip，非独立与非逐位数值验证。 再进入条件：主线合并/稳定release、独立数值或多租户成本复跑。
  reconsider_after: 2026-11-09
- id: asplos26-linear-layouts / 2505.23819
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29推进v5方法/实验：F2线性映射、右逆转换/warp shuffle/shared-bank优化；论文Triton-Linear对照旧layout编译器，不能当今天3.9相对3.8加速。官方2026 HM保留，未独立重跑artifact/完整强基线审计，不据奖强推。
  reconsider_after: 2026-11-13
- id: asplos26-mscclpp / 2504.09014
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29推进v4 artifact附录，primitive/DSL/collective三层；功能至少2GPU、论文数值8+数据中心GPU与互联/RDMA，nccl-tests/rccl-tests路径明确。采用仍需独立核验，未实测内存模型/生产收益，保留2026 HM而非Best。
  reconsider_after: 2026-11-13
- id: asplos25-cxlfork / 10.1145/3676641.3715988
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核官方2025 Best与DOI；ACM原文403，定向检索未获得可核验作者全文/资产，不把访问失败写成不存在。硬件模拟、基线/一致性仍未深核，不报旧文为新论文。
  reconsider_after: 2026-11-07
- id: asplos25-smoothe / https://github.com/cornell-zhang/SmoothE
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30推进作者15页PDF优化/采样/结果、原artifact与优化主仓。论文采样只保证完整性，无环依赖目标约束；非线性cost部分为合成MLP，不能当真实运行时证明。原文15min ILP表与新仓60s e-boost自测为不同版本，未混比；>90天缺重大新证据/独立复跑，不凭Best补栏目。
  reconsider_after: 2026-11-13

- id: specter-v2-20261020 / https://arxiv.org/abs/2511.14102
  reason: Archive容量轮换；已报结论：初版2025-11-18，v2于2026-10-20修订并有artifact；draft路由预测+FP16目标验证，单请求相对SpecMoEOff均值1.50x/最高1.88x为作者A100测量。公开包batch1，与论文额外batch实验分开；依赖锁定/资产哈希/状态边界可审查。 再进入条件：独立A100与其他硬件复现、批量artifact交付或长上下文质量审计。
  reconsider_after: 2026-11-10
- id: minerva-telemetry-20261026
  reason: 10-27已报B/中；10-26新文与相关性配置/MCP/1.0.1说明已核；MissionControl2.5说明为限量beta，MCP认证只读不等全平台认证，backend默认未认证与租户隔离限定类型。无独立收益或核心代码，M0；有交付/独立故障验证再评。
  reconsider_after: 2026-11-10
- id: anthropic-s1-20261026
  reason: 10-26官方S1申报正文已核，属公司融资/上市流程，无当前技术学习增量，不入选。
  reconsider_after: 2026-11-10
- id: asplos26-redfuser / 2603.10026
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1；HTML初始可得、后续方法展开失败，作者alibaba/redfuser入口已访问，不把失败当无代码；融合变换/强编译器同预算与端到端收益仍待补，保留HM而非Best。
  reconsider_after: 2026-11-13
- id: asplos26-m2xfp / 2601.19213
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍01-28v2，推进硬件映射/metadata量化，并恢复作者SJTU-ReArch-Group/M2XFP_ASPLOS26资产入口。README明确仅伪量化精度评估，含mxq/脚本及固定vLLM0.7依赖；代码存在不证明硬件1.91x加速或实硅，强基线与独立硬件验证仍待。
  reconsider_after: 2026-11-13
- id: asplos26-superoffload / 2509.21271
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-30仍v1，推进GH200/Grace72核与NVLink-C2C、内存/优化器卸载方法；平台内高带宽条件不外推普通PCIe机器，完整公开资产与同成本强基线/独立结果仍待，不因HM推荐。
  reconsider_after: 2026-11-13
- id: 2610.32919 / SemantEq
  reason: 11-04仍10-23v1，当前作者README/tree及论文role/relevance/antecedent replay复核；Lean4.30rc1、Mathlib、20s与约9GB资源条件保留。M1资产，有限数据0误收不等普遍可靠，未有独立标签裁决/污染与预算审计新增。
  reconsider_after: 2026-11-11
- id: 2610.32881 / NgramRL
  reason: 11-04仍10-23v1，HTML补核有界per-prompt cache、CPU:GPU比例、prefetch fanout与fallback；1.38x相对同步实现非整个RL端到端收益。未核到完整作者核心及跨负载独立复跑，保留观察。
  reconsider_after: 2026-11-11
- id: 2610.32951 / Rounding-Location Alignment
  reason: 11-04仍10-23v1，HTML仍不可得，官方PDF方法/训练范围补核；FP32 RoPE对齐结果限定作者Qwen模型，0.90–2.04%是训练计算额外开销非整RL成本。核心/多seed大规模独立验证待，不绕既有位一致主路径。
  reconsider_after: 2026-11-11

- id: nemotron-35-retriever-20261021
  reason: Archive容量轮换；既有结论：10-21技术文；8B Embed卡标10-20、Parse标10-17。冻结语言部分保留对应BF16文本嵌入；新视觉能力、重排与结构解析各有独立成本。NVFP4需Blackwell/vLLM，量化不可沿用相同向量假设；Agent token减少不等于总GPU成本下降。Parse单遍72.74/16.1页秒、三遍75.20/10.5为不同H100配置。权重OpenMDW1.1。 再进入条件：独立任务召回—全链成本评估、量化索引兼容验证或重要后端更新。
  reconsider_after: 2026-11-11
- id: torchneuron-profiling-20261021
  reason: Archive容量轮换；既有结论：10-21教程正文有可审查示例；PrivateUse1+Neuron trace对齐框架/运行时/硬件，循环内同步避免空设备计时。BF16[4,512]单active iteration中朴素/融合/compile设备时间2355/403/376us，不能当整模型或生产尾延迟。外链examples本次不可访问，不据此声称独立复跑。 再进入条件：后续设备级分析或独立多负载复跑。
  reconsider_after: 2026-11-11
- id: deepinfer-20261020
  reason: Archive容量轮换；既有结论：10-20官方X发布串与中文知乎部署正文已核，10-23补报；真实核心/离线/eval/sweep可读，完整KV存储、VE/PD服务及跨DP负载均衡未包含。README retained suffix为140；平台SM100/Ascend950，确定性功能有NVIDIA限制，未独立复跑。 再进入条件：完整服务组件开放、跨硬件独立复跑或正确性/缓存契约重大变化。
  reconsider_after: 2026-11-11
- id: torchtitan-update-20261021
  reason: Archive容量轮换；既有结论：10-21总结、10-23补报；TitanRL共享模型/内核及生成契约可检查，并非今天首次交付；FlexShard布局与Muon/量化的关系有代码。作者规模数据非独立，blog与FlexShard README优化器测量口径不同，未合并为统一加速。 再进入条件：独立一致性/规模复跑、稳定API或新并行/后端正式交付。
  reconsider_after: 2026-11-11
- id: pytorch-arm-asr-20261026
  reason: 10-28已报B/中，ET1.3.1 Pixel11同模型单线程24.9s录音1120mschunk，SME2 on/off处理速度2.12/1.61x；host WER与chunk收集等待分开，单次tracing非广泛独立验证。完整adapter/设备复跑资产待核。
  reconsider_after: 2026-11-11
- id: ling-spark-three-optimizations-20261027
  reason: 11-04官方原技术文可完整读取，仍10-27三优化：Humming、FP8LMhead、NEXTN须共享module，合成decode与完整GSM8K口径不同。未核全部cookbook核心/独立质量与总成本新增，不重复旧已报B/中。
  reconsider_after: 2026-11-11
- id: qwen-audio-31-flash-and-tripo-20261027
  reason: 11-04百炼固定新模型入口仍Ling10-29→Audio/Tripo10-27→旧范围，未见相关质量/延迟/方法新证据；仅上架与功能列表不足改变当前工程决策，转低频观察。
  reconsider_after: 2026-11-18
- id: nvidia-local-personas-20261027
  reason: 11-04官方原教程完整可读，既有behavior contract/frozen holdout/LoRA流程未获新的独立保持/泛化证据；不把人口画像当事实知识注入或旧教程当新发布，当前优先级低，低频观察。
  reconsider_after: 2026-11-18
- id: allenai-novelty-bench-20261027
  reason: 11-04HF作者Ai2正文完整读取，community作者与HF团队发布分开；prior-work novelty裁决仍受检索、judge/措辞变化和总成本影响。未核完整核心与独立标签一致性新增，不仅榜单或日期推荐。
  reconsider_after: 2026-11-11
- id: 2610.35868 / DecisionRAG
  reason: 11-04仍10-26v1，HTML方法补核多候选hierarchy decision与查询成本边界；PageIndex引用链接不是本工作完整核心。层级构建总成本/强baseline及完整作者资产与独立复跑仍待，继续观察。
  reconsider_after: 2026-11-11
- id: 2610.35866 / Auto-Research Arena
  reason: 11-04纠正版本：官方现v2（10-27），不是先前v1。恢复metadata确认默认master，README含九任务、engine/API/固定reference及预算；v2正文可读，既有M1保留。需区分discovery与冻结heldoutBPB、admissibility以及总搜索成本，未运行或确认独立agent复跑，不因恢复分支重报旧成绩。
  reconsider_after: 2026-11-11
- id: 2610.35767 / RCAtlas
  reason: 11-04仍10-26v1，HTML方法补核90案例/8数据集、5agent与3简单harness及模型effort；仅参考项目链接不能当自身完整case/verifier资产。预算可比、污染/SLO与独立标签仍未闭合，观察。
  reconsider_after: 2026-11-11
- id: asplos26-rowarmor / https://github.com/scalable-arch/RowArmor
  reason: 11-01作者artifact三组security/reliability/performance与原始依赖/实验入口增量复核；可靠性为MonteCarlo故障注入，性能为模拟，不能当实DRAM攻击/硬件复现。完整威胁模型/强缓解baseline与安全验证仍未深核，不凭官方HM升级。
  reconsider_after: 2026-11-08
- id: asplos26-pact / https://github.com/MoatLab/PACT
  reason: 11-01当前仓实际共用patched Linux6.3、PAC/MLP与两种模式PACT/Tierce；慢NUMA仿CXL、PEBS/uncore/CAT及平台表有前提。单节点交付明确不含论文Redis-YCSB两节点harness，不能当论文旧5.15全量复跑；未独立运行/root改动，继续观察。
  reconsider_after: 2026-11-08

- id: flydsl-pytorch-20261021
  reason: Archive容量轮换；既有结论：10-21技术文、10-23补报；显式layout/copy/MFMA+MLIR，Inductor候选测速、eager条件分派、AOTriton三条接入。MI355X kernel稳态数字排除编译调优，非统一模型收益；03-tiledMma核心例已核，未GPU复跑。 再进入条件：独立模型质量/端到端成本复跑、支持架构或正式版本条件变化。
  reconsider_after: 2026-11-12
- id: dgx-spark-eight-20261022
  reason: Archive容量轮换；既有结论：10-22技术文；ROCEnante需交换机any-to-any，八节点Qwen3.8-27B NVFP4/C1/8192→256约4.43倍作者自测，不套用环网/其他模型；助手后续集群支持仍计划项。 再进入条件：独立拓扑复跑、集群工具实际交付或通信正确性/回退变化。
  reconsider_after: 2026-11-12
- id: counterpoint-2601.01265
  reason: Archive容量轮换；既有结论：论文01-03/v3 02-26；官方Best事实已核，公告精确日未标；Haswell模型约束与相关计数置信区域、工作负载/微基准消融可读；Zenodo18017051 05-06公开165.8MB数据模型脚本。公开wrapper及子模块配置可见，子仓抓取失败；未本机运行。 再进入条件：现代架构/多核扩展、独立复现或资产安装路径交付变化。
  reconsider_after: 2026-11-12
- id: minimax-m31-flash
  reason: Archive容量轮换；既有结论：API10-19已报；10-23vLLM新技术文与官方模型卡下载/draft资产触发重报，权重开放精确日未标不猜。428B/23B、1M、MSA/QAT/DSpark；MSA核心/tests/benchmark已核，AgentX含输入输出且合成接受长度，不是独立业务TPS。 再进入条件：独立同口径质量/吞吐、稳定框架合入、权重许可或部署revision变化。
  reconsider_after: 2026-11-12
- id: asplos26-canon / https://pranavdangi.com/papers/ASPLOS26.pdf
  reason: 11-06恢复作者19页PDF可解析，确认Canon的可编程FSM与数据驱动动态执行；只完成首段增量核，强baseline/仿真器与面积/功耗深评未完成，不凭Best升级。
  reconsider_after: 2026-11-07
- id: asplos26-spoq2 / https://www.cs.columbia.edu/~nieh/pubs/asplos2026_spoq2.pdf
  reason: 11-06恢复作者17页PDF可解析，Spoq2把安全性质归到transition不变量、路径级COI和pointer abstraction减SMT复杂度；只完成方法首段增量核，性质/假设/完整核心与独立证明复跑待，不凭Best升级。
  reconsider_after: 2026-11-07
- id: asplos26-graphiti / https://github.com/VCA-EPFL/graphiti
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-29官方HM与作者Lean4/core/benchmarks/CLI初筛，有M1；--fast为未验证改写，不能把可运行快速路径等同证明覆盖。完整论文语义/综合对照与独立build待。
  reconsider_after: 2026-11-13
- id: hf-cli-hub-20261026
  reason: 10-29核HF团队官方文，Xet共享缓存/prune、Jobs retry、Buckets直传及datasets5.1兼容有真实增量；宣称agent99–100%未提高准确率。当前无工具迁移需求，B中未入选，后续具体采用再评。
  reconsider_after: 2026-11-12
- id: anthropic-drug-dev-20261027
  reason: 10-29核官方六合作组原文：Generate/BigHat等湿实验案例，但任务对照、Claude因果贡献和全资产尚未深核，临床效果不可推出；当前系统学习优先级低，不据10倍受体表达等单值强推。
  reconsider_after: 2026-11-12
- id: claude-legal-financial-roi-20261027-28
  reason: 10-29三篇官方新文已候选评估：法律artifacts/顾问connectors是垂直工作流；GCP gateway cap为per-user继承并非group共享池，429/OTel教程有细节但当前无GCP采用需求。未确认新的系统方法/可比性能，不入选。
  reconsider_after: 2026-11-12
- id: nvidia-transcribe-granary2-20261028
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-29定向核NVIDIA作者HF正文，40语ASR/31翻译/13说话人、最长1h与8说话人，量化仍coming soon；leaderboard独立性、数据/微调脚本完整性尚未核齐，当前个人语音学习价值不够优先，观察。
  reconsider_after: 2026-11-07
- id: nvidia-rtx-spark-games-20261027
  reason: 10-29核官方神经渲染/游戏角色文章，演示与平台宣传尚不能建立用户当前系统学习的独立增量/公平负载收益，不入选。
  reconsider_after: 2026-11-12
- id: 2610.37657 / Heads of Security
  reason: 11-06官方abs纠正为v2（10-30 UTC），注意力head gating的trusted/untrusted分离与两模型适应攻击框架可读；未完成v1→v2差异、作者完整资产与独立攻击深评，不能宣告安全保证，继续观察。
  reconsider_after: 2026-11-09
- id: 2610.37461 / Concordat
  reason: 11-06官方abs纠正为v2（10-30 UTC），当前HTML确认按会话有限状态限制工具且非法调用先于副作用拒绝；tool参数/自然语言确认与外部接口逃逸仍待深核，未完成完整核心及独立验证，不升级。
  reconsider_after: 2026-11-09
- id: 2610.37645 / Multi-State Linear Attention
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02仍10-27v1，推进Merlin均值+二阶矩独立softmax门控、16K/256段、GDN1.3B50B预训练后2B+60M续训；不是无训练替换。状态随段数增长，64对512段长内存约8倍，未定位可核完整作者核心/真实serving成本，继续观察。
  reconsider_after: 2026-11-13

- id: habitat-part-ii-20261023
  reason: Archive容量轮换；既有结论：10-23内部工程复盘；热key/分区RU/隔离与重连控制面故障、CDC缓存/Rust组合读p50 120→10ms，不归因单因素；下一代RocksDBCloud/Raft仍开发中。 再进入条件：源码或可复现负载、尾延迟/故障恢复定量新证据。
  reconsider_after: 2026-11-13
- id: kvikio-gds-path-20261022
  reason: Archive容量轮换；既有结论：10-22教程补报；KvikIO/cuFile两层路径选择，用nvfs/posix计数区分加速与staging；H100/CUDA13.3/cuFile1.18特定拓扑；调度piece不是DMA transfer size。未本机GPU运行。 再进入条件：版本/平台支持或独立存储吞吐验证变化。
  reconsider_after: 2026-11-13
- id: torchneuron-model-support-20261023
  reason: Archive容量轮换；既有结论：10-23 HF官方：公开脚本/版本/内存/错误/NEFF cache；最多4Trn2设备16cores、32token，多核流畅度judge不等于CPU数值对齐或吞吐/长上下文验证。 再进入条件：长输出正确性、完整任务质量或服务吞吐资产。
  reconsider_after: 2026-11-13
- id: thinkingbox-training-20261022
  reason: Archive容量轮换；既有结论：10-22联合技术文章；终态reward/187任务离线筛选/24H100参考栈与VeRL补丁公开；原187任务私有。作者pass@1 51.70→60.78、20/20任务38→107但pass@20下降；非生产零故障或完整独立复现。 再进入条件：训练池开放、独立507×20复跑及总训练/仿真成本披露。
  reconsider_after: 2026-11-13
- id: aliyun-ling31flash-20261029
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核官方中文10-29上架，560B-A25B/1M/文本思考模型；只有服务描述不足支持速度/质量比较，未确认权重与复现资产，不据参数上架推荐。
  reconsider_after: 2026-11-07
- id: granite-switch-411-20261029
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核IBM作者HF文，ASR/Decision adapter补丁与base不重训为明确增量；非HF团队文章不混作者身份。完整同预算校准/延迟与独立结果未核，当前无采用需求不入选。
  reconsider_after: 2026-11-07
- id: hf-protostar-20261029
  reason: 11-04从官方blog推进实际Space仓README/config/content：训练数据截止2018-12-31，预测2019–25的210城市×7年×4指标5880行；禁用事后天气/含答案预训练模型作预测输入。公开dataset提交固定commit，规则要求code/data但Space只检查forecast/README；注册/提交需登录。config开始11-02、截止11-10ET且LEADERBOARD_OPEN=False，README部分限额滞后与config不一致，不能当完整上线评分或AI增益证据。继续核模板checker/数据card与独立结果。
  reconsider_after: 2026-11-08
- id: hf-anyspeech-anydecision-20261029
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：10-30核Mattt原文，Swift统一Speech/CoreML与typed decision概率、校准及多后端入口；原有Apple主路径默认保留。当前无Swift应用采用任务，独立ASR/decision校准成本未深核，暂不入选。
  reconsider_after: 2026-11-07
- id: claude-enterprise-smart-reports-20261028
  reason: 10-30核新官方文：共享group月预算与member限额双扣、先耗尽者停止，与此前GCP per-user继承cap不同；reports/surveys为企业治理产品。无当前Enterprise部署需求，未据ROI引语推荐。
  reconsider_after: 2026-11-13
- id: industry-partnerships-20261028-29
  reason: 10-30核Anthropic AIforScience20机构、IDCQuanta、OpenAI ServiceNow合作及future-ready firms文章。MHS仅研究预览线索，合作/credits/ROI与宏观判断未建立当前个人系统学习的可复现技术增量，不入选。
  reconsider_after: 2026-11-13
- id: 2610.37230 / TAO
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-03仍10-27v1，推进26页HTML方法/附录：CPU工具返回readiness和GPU admission、lexicographic snapshot规划、缓存credit；natural-live与InferenceX固定trace分开。回放32/64workers下cache-aware TTFT更低，不能只取最大收益；history预测接近oracle是特定配置。引用他人仓库不等作者完整TAO核心，未核完整复现资产，M0继续0–7天观察。
  reconsider_after: 2026-11-13
- id: 2610.22507 / RealCLI
  reason: 11-03仍10-15v1，HTML补双mode、脚本用户与ledger、6/10小时及600turn预算；GLM5.3模拟非真人。作者RealCLI-Benchmark-v1.0当前README明确Dataset Coming Soon，仅入口不等可复现完整基准；37.6联合分不外推真实协作。继续待核心/数据及oracle与同预算审查。
  reconsider_after: 2026-11-10

- id: trt-global-tuner-20261023
  reason: Archive容量轮换；既有结论：10-25补报10-23两篇说明；外层route搜索保留builder主路径，accuracy-aware需显式参考/阈值；trtexec源码有Linux/特性条件，路线非位确定，保留engine。官方速度非独立。 再进入条件：跨硬件独立对照、准确率/构建成本与API集成落地。
  reconsider_after: 2026-11-14
- id: glm53-pcp-dcp-20261023
  reason: Archive容量轮换；既有结论：10-25补报；PCP计算分工+DCP常驻KV分片，临时allgather与通信开销仍在；16H200自测/合成MTP口径，gist与测量commit不同，非独立质量复跑。 再进入条件：版本对齐、真实接受率/任务质量、独立相同硬件测量。
  reconsider_after: 2026-11-14
- id: openai-training-containment-20261023
  reason: Archive容量轮换；既有结论：10-25补报；分层威胁模型与假设host失陷测试可学，定向提示红队不是自主攻击率；停训为09-20至10-01历史披露。Kata链接02-19公告只确认container到guest，不冒充host逃逸或本次新CVE。 再进入条件：新的公开修复/独立审计与部署边界。
  reconsider_after: 2026-11-14
- id: asplos25-xui / https://cseweb.ucsd.edu/~tullsen/asplos_xui.pdf
  reason: 11-06作者PDF直链web超时；错误UTF8解码不作正文，未完成XUI全评。保留ASPLOS25官方奖项信号和原待证，次日恢复资产/方法/强baseline。
  reconsider_after: 2026-11-07
- id: asplos25-hhoudini / https://cwfletcher.github.io/content/research/2025.asplos.hhoudini.paper.pdf
  reason: 11-06恢复作者16页PDF首段，H-Houdini通过层级增量SMT检查组合不变量，VeloCT针对硬件安全；Rocket/BOOM数字为作者限定任务，不当任意验证通用加速。完整artifact/基线预算与性质边界深核未完。
  reconsider_after: 2026-11-07
- id: asplos25-metasapiens / https://horizon-lab.org/pubs/asplos25.pdf
  reason: 11-06恢复作者14页PDF首段，MetaSapiens结合剪枝、foveation及专用加速器；主观质量/user study与模拟硬件收益分开，未完成核心、全质量/面积能耗及公平baseline深核，不凭奖项升级。
  reconsider_after: 2026-11-07
- id: asplos25-orion / 2311.03470
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31官方2025Best对照原2023论文摘要与baahl-nyu/orion作者core入口，PyTorch到CKKS的packing/bootstrapping/scale；完整复跑与安全/精度/成本基线待深核，不当2025新论文或私有LLM通用结论。
  reconsider_after: 2026-11-13
- id: 2610.40292 / DolphinRouting
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31摘要初筛，10-29首发；PD集群按prompt/cache-adjusted输入/输出信息聚类，离线binary policy、在线查表。需核输出长度信息可得性、强Dynamo基线/同SLO/配置迁移与核心资产，作者P90收益先观察。
  reconsider_after: 2026-11-13
- id: 2610.39562 / Raincheck
  reason: 11-06发现官方abs v2（11-03UTC）已withdrawn，作者注明等待公司披露和发表审批；缓存HTML仍v1不能覆盖撤稿状态。不据此推断技术错误；停止作为有效新推荐，仅重新发布/审批完成或明确新证据时复入。
  reconsider_after: 2026-11-20
- id: 2610.40589 / Collaborative AI agents quantum spins
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31摘要初筛，10-29首发；实验漂移后拒绝初始结论、修订协议但不放宽验收，作者GitHub链接可见未核core。多研究/物理实验控制与完整轨迹、人工干预成本待核，先观察。
  reconsider_after: 2026-11-13
- id: 2610.40637 / world2vec
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31摘要初筛，10-29首发；无reward的latent dynamics、像素控制与71 attractors系统辨识，项目链接可见。参数量优势非训练/控制总成本，机制可辨识性、强world-model基线和核心资产待深核，先观察。
  reconsider_after: 2026-11-13
- id: 2610.29927 / Benchmark empirical measure over difficulty
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：10-31发现HF10-30上榜而arXiv首发10-21；摘要中的难度经验测度/覆盖与BenchFill有评测价值，完整基线、重写是否改变分布及作者核心未深核，不按榜单日算新论文。
  reconsider_after: 2026-11-13
- id: 2610.37161 / WorkFactory
  reason: 11-06官方abs最新v2（11-03UTC），当前HTML补核semantic workflow graph与execution repair；teacher只接受text，未验证视觉专业任务，当前训练研究为SFT而非已交付RL。版本差异/完整资产与独立oracle审计待，继续观察。
  reconsider_after: 2026-11-09
- id: nvidia-nemoclaw-blueprints-20261030
  reason: 10-31原技术正文及NemoClaw/DeepAgents/quickstart入口复核，主要是现有harness、Nemotron、Relay/OpenShell的受控组合，不是新执行引擎。10x成本口径未核齐同任务预算，当前无部署需求不入选。
  reconsider_after: 2026-11-07
- id: openai-training-preferences-20261030
  reason: 10-31官方正文明确aim to implement coming months，网站训练偏好信号属计划；现有crawler控制保留，不能报已生效新默认或正式RFC。等待实际实施及协议交付。
  reconsider_after: 2026-11-14
- id: openai-community-safety-20261030
  reason: 10-31官方正文核：首份报告计划2027年初覆盖2026下半年；自动结束聊天/暂停账户等部分能力仍working on，不混已实施限制。当前无独立误判/效果技术材料，不入选。
  reconsider_after: 2027-01-15
- id: linux-stable-731-7214-20261030
  reason: 11-06复评未闭合：本轮未恢复足够原始正文/新增交付证据，保留原判断，不将访问失败当无更新，次日续核。既有结论与待证：11-03官方kernel.org可读，新主线7.4-rc1日期11-01，stable7.3.1与7.2.15EOL保留；公告lore查询可得范围未闭合完整changelog/旧7.2.6范围，不推进source，不凭版本号判无重要改动或要求本机升级。
  reconsider_after: 2026-11-07

- id: kimi-k31pro-20261024
  reason: Archive容量轮换；既有结论：10-25已报；中文Code10-23、Blog索引10-24，服务可用/完整权重11-04前计划分开。1M/两速度档及CNY价格已核，混合harness与预算不能排统一榜；两官方页默认effort描述不一致未认定。 再进入条件：11-04前完整权重/架构、独立同harness任务成本与速度证据。
  reconsider_after: 2026-11-08
- id: claude-duet-security-20261023
  reason: Archive容量轮换；既有结论：10-25报新增安全技术说明；意图/外发检查、凭据proxy、浏览器VM和记忆断连区别；预览分类器误判与完整外部测试报告缺口未消除。 再进入条件：公开评测或外部审计、新边界变化。
  reconsider_after: 2026-11-08
- id: rasbt-reasoning-course-20261024
  reason: Archive容量轮换；既有结论：10-25简报；10-24新增视频课程，不当新算法或新仓库；ch03评估/parser与ch06代码目录已核，教学GRPO不代表生产方案。 再进入条件：教学代码重大变化或独立学习复现。
  reconsider_after: 2026-11-08
- id: deepseek-vllm-pd-wide-ep-20261023
  reason: Archive容量轮换；既有结论：10-23原文10-26补报；DeepInfer prefill硬件/DEP/replay/输入不同且图读数，非公平引擎加速；GPU/serving分层测量、最慢rank与KV接入突发可学。61339已合并，62009/61725仍Open且nightly叠补丁；组合修复不单因归因，未本机复跑。 再进入条件：稳定版映射、独立同配置质量/吞吐、EPLB或admission正确性变化。
  reconsider_after: 2026-11-08
- id: mission-control-k8s-recovery-20261026
  reason: Archive容量轮换；既有结论：10-26技术解读，release notes更新10-23；保留K8s调度主路径，job recovery与hardware隔离诊断并行。明确Runai/KAI+Kubeflow PyTorch与NVRx另装，VR NVL72本版不支持Runai/ARE；未核核心源码/独立MTTR或checkpoint状态正确性。 再进入条件：公开恢复核心/故障注入、独立正确性与MTTR对照、平台或框架正式支持变化。
  reconsider_after: 2026-11-08
- id: gpt61-terra-20261026
  reason: Archive容量轮换；既有结论：官方ALE中medium较5.6Terra+15pp/~1/3任务成本与3x速度仅该基准；标准API1/.05/5美元，>272K整请求加价；图像输入/Responses工具已公开，未独立复测。 再进入条件：独立固定预算GUI/代码任务对照、失败恢复/提示注入与API计价实质变化。
  reconsider_after: 2026-11-08
- id: asplos25-tally / 2410.07381
  reason: 11-01官方Artifact事实、作者摘要与tally-project/tally入口初筛；非侵入GPU并发性能隔离有当前系统价值，尚未深核抢占/调度安全、强baseline与artifact完整复跑，不能凭奖作独立验证。
  reconsider_after: 2026-11-08
- id: asplos25-velosiraptor / 2608.07966
  reason: 11-01官方2025Artifact及原作者摘要初筛；声明式内存映射/OS环境到低层代码合成，arXiv2026是后补，论文已ASPLOS25发表。信任模型、规格覆盖与完整资产尚待，奖项不证明全部OS隔离性质。
  reconsider_after: 2026-11-08
- id: asplos25-podattention / 2410.18038
  reason: 11-01官方2025Artifact及作者摘要初筛；prefill/decode同SM资源协同的GPU attention核值得读，平均28%/最高59%仅作者算子对照。端到端请求/SLO、当前框架和独立资产复跑待核，不当2026新论文。
  reconsider_after: 2026-11-08
- id: 2610.40541 / Prefill-based decoding length limits
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-01 arXiv10-29v1摘要初筛；将decode随机性与预测器误差分离，固定模型/数据/采样评估，作者代码链接可见未核core。正态/仿射方差适用条件、调度真实SLO与对照待核，先观察。
  reconsider_after: 2026-11-13
- id: 2610.40655 / LM Data Attribution CATT
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-01 arXiv10-29v1摘要初筛；合成虚构事实控制冗余等因子，帮助区分归因失败原因。作者资产/合成到真实语料迁移及独立方法对照未深核，不当覆盖真实污染问题，先观察。
  reconsider_after: 2026-11-13
- id: nvidia-edge-cli-20261030
  reason: 11-01核原站10-30教程，EdgeLLM0.11.1/trtedge与Lightning/DSpark为此前版本能力的具体Spark64GB演示；依赖TensorRT10.16.1.11/CUDA13，不当新runtime或跨嵌入式性能证明。无当前部署需求，暂不另报。
  reconsider_after: 2026-11-08
- id: nvidia-monsterhouse-20261030
  reason: 11-01作者HF Enterprise万圣节演示，RSS UTC10-30T17:57；NemotronVoiceAgent/ASR/Bolt/TTS/Audio2Face组合与角色LoRA，不自动HF团队Tier1或新模型首发。当前无投影/语音角色工程需求，不凭演示替代完整延迟/质量评估。
  reconsider_after: 2026-11-15
- id: nvidia-gpunetio-storage-backfill
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-01原文初筛并列待核：10-06 GPUNetIO统一GDA-KI（https://developer.nvidia.com/blog/doca-gpunetio-gda-ki-unified-gpu-networking/）、09-30 cuObject/SCADA（https://developer.nvidia.com/blog/expanding-ai-storage-access-with-nvidia-cuobject-and-the-nvidia-scada-server-sdk/）。CPU控制面与GPU数据面有技术增量，具体核心/硬件支持与独立成本未深核，不把RDMA等同全链零CPU。
  reconsider_after: 2026-11-13
- id: nvidia-cuopt-mpdlp-20261007
  reason: 11-01原文初筛，https://developer.nvidia.com/blog/scaling-decision-optimization-to-100-million-variables-and-beyond-with-mpdlp-in-nvidia-cuopt/；多GPU LP分布与内存容量有价值，但同容差/精度/强baseline和核心复跑未核齐，当前无LP求解采用任务，不据10x宣传入选。
  reconsider_after: 2026-11-08
- id: nvidia-cpp-ort-samples-20261001
  reason: 11-01原文初筛，https://developer.nvidia.com/blog/build-local-ai-apps-with-c-and-nvidia-tensorrt-rtx-samples/；Python导出与C++ORT会话主路径、可选厂商加速分离。当前无本地应用接入任务，样例全量/跨EP正确性未深核，不因C++相关性升质量。
  reconsider_after: 2026-11-08
- id: nvidia-nvcre-nodewright-backfill
  reason: 11-01补漏原文初筛：09-23 NVCRE cluster readiness与NodeWright节点配置。前者真实workload诊断、后者node生命周期皆有工程潜力，尚未闭合控制器故障/rollback或生产收益证据，当前无实集群采用需求。https://developer.nvidia.com/blog/validate-gpu-cluster-readiness-before-ai-workloads-land/ ; https://developer.nvidia.com/blog/manage-kubernetes-node-fleets-with-nodewright/
  reconsider_after: 2026-11-08
- id: nvidia-bluefield-security-and-skills-backfill
  reason: 11-01原文初筛09-28/10-21 OpenShell介绍/Reference、Sentry及10-01DOCA AgentSkills；OpenShell通用部分归并已报项目，额外BlueField/in-silicon参考边界及四开发场景不能作纯软件独立安全保证。尚缺当前硬件采用条件与完整独立对抗证据，暂不另报。
  reconsider_after: 2026-11-15
- id: nvidia-vertical-demos-backfill-20260923-20261021
  reason: 11-01旧范围原文初筛：WordPress IDs122705 NVReasonCT、122860生物MoE、122986沙特ASR、123017 VSS3.3、123110 HSTU、123177机器人装配、123195数字孪生验证、123309 SparkUDF、123330 cuPhoton、123426 KDD analytics、123534 SimReady、123865 RTXSpark、123879 factory twin、123892 DSXPOD。垂直演示/作者单场景结果尚未建立用户当前采用价值及独立强对照，未当全资产深评；模型/Relay已有事件去重。可从原固定博客公开wp/v2/posts/<id>恢复原URL。
  reconsider_after: 2026-11-15
- id: tierce-author-repo-20261101
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-01在PACT作者仓发现第二模式Tierce，作者标SOSP2026并共用Linux6.3；本次仅核README模式/前提，未核官方会议身份、首次日期/奖项或独立多租户结果，不称获奖论文。https://github.com/MoatLab/PACT
  reconsider_after: 2026-11-13
- id: openai-fair-use-20261030
  reason: 11-01核官方10-30正文为版权立场与政策论述，未确认新的模型/API/实现交付，不作为当前技术学习条目。https://openai.com/index/fair-use-benefits-everyone/
  reconsider_after: 2026-11-15

- id: genie4-20261027
  reason: Archive容量轮换；既有结论：原生音画与Gemini循环引导；可信测试者research preview，长期物体/空间/物理一致性仍漂移，无独立定量模拟/机器人迁移验证。 再进入条件：公开可用接口、长程可验证状态/物理一致性与真实策略收益。
  reconsider_after: 2026-11-09
- id: oss-verify-20261022
  reason: Archive容量轮换；既有结论：10-22原文补报；官方123库239入口与公开26库61入口区分；Rocq9.2、LPS核心/证明/构建公开，静态单线程RISC-V及有限输入，未本机复跑。语义/定理/补丁行为为信任边界。 再进入条件：独立构建审计、公开证明覆盖扩展、x86/Arm/线程语义或补丁保真验证。
  reconsider_after: 2026-11-09
- id: pldi26-prism / 2511.11939
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02官方PLDI26 Distinguished核验；原11-14-2025v1，typed perspectives/Bundl与compiler作者摘要已读。Zenodo19079590于03-18发布135.3kB artifact有H100/4090/vendor baseline复跑说明，未下载审计或跑硬件；完整强baseline/定理与实现对应待深评，不凭奖推荐。
  reconsider_after: 2026-11-13
- id: pldi26-removing-undef / 10.1145/3808250
  reason: 11-06作者publication页摘要恢复，undef/poison的IR语义问题可查；未完成论文正文、LLVM正式落地范围及强正确性验证，不将Distinguished直接变A。
  reconsider_after: 2026-11-07
- id: 2610.40578 / VeriCUA
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02发现，arXiv10-29v1非本日新批次；摘要动态GUI/code补证与rubric，Work in progress。真实oracle/状态污染、探索总成本与作者核心待核，先观察。
  reconsider_after: 2026-11-13
- id: 2610.40444 / Prefix Executability
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02发现arXiv10-29v1，PEC/FED/TER与任务终态分开有价值；仅作者称NeurIPS26 accepted非获奖。完整协议/资产/公平预算与中间失败恢复审计待，摘要观察。
  reconsider_after: 2026-11-13
- id: 2610.35671 / DeepSeek safety evaluation
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02定向发现10-26v1的87页外部安全报告，仅摘要初筛34bench/5内部套件；原始过程轨迹、评价标准/污染及独立性仍需全文核验，不能把安全结果当原KV压缩/成本复现。
  reconsider_after: 2026-11-13
- id: nanbeige43-33b / https://huggingface.co/Nanbeige/Nanbeige4.3-33B
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02 Hub定向初筛作者卡，33B/512K/Apache权重与多harness配置可见，preserve_thinking影响agent评测；3B蒸馏仍未来。首次日期/完整资产及同预算独立质量—成本待核，不按trending/updated当今天首发，不仅分数推荐。
  reconsider_after: 2026-11-13
- id: unlimited-ocr2 / https://huggingface.co/baidu/Unlimited-OCR-2
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-02 Hub定向初筛原作者卡与SR-SWA/有限reference、多页接口；SGLang推荐路径要定制0.5.20.dev13 wheel而非自动生成generic vLLM示例。最初06月原项目与新2区分，独立百页质量/全链显存及具体版本日期/核心待核，当前无OCR部署任务，先观察。
  reconsider_after: 2026-11-13

- id: openai-science-20261026
  reason: Archive容量轮换；既有结论：079/378范围与comparator公开，规范编码复杂度界和手稿更强界区分；未构建/核axioms或独立语义审查，物理材料未公开；不宣告ETH等学界确认。 再进入条件：独立构建与命题/axiom审计、合作组公开结论或实质修正。
  reconsider_after: 2026-11-10
- id: triton-390-20261028
  reason: Archive容量轮换；既有结论：10-28 02:56 BJT正式版；block pointer删除、ordered atomic CTA barrier及dtype/平台破坏变化已报，3.9融合仍on而3.10预告off；未本地GPU迁移/并发复跑。 再进入条件：独立迁移/正确性回归、版本修复或真实服务性能新证据。
  reconsider_after: 2026-11-10
- id: grid-protectors-20261102
  reason: 官方11-02正文已读，未来campus与utilities安排可削减负载/电池等，具体规模/响应时延与生效条件仍待。基础设施合作事实可信，但当前缺学习/工程决策的具体技术增量，不入选；https://openai.com/index/grid-protectors-program/。
  reconsider_after: 2026-11-17
- id: planassist-20261031
  reason: 11-03cursor补读官方10-31正文：三council试点平均评估时间减58%及70%以上草稿无修改为作者口径，扩12共15、12个月beta；无样本规模/对照质量与失败成本，非审批自动化。未闭合DeepMind整源历史，不推进cursor；https://deepmind.google/blog/speeding-up-planning-decisions-with-ai/。
  reconsider_after: 2026-11-17
- id: 2610.42147 / Latent Sparse Attention
  reason: 11-06官方abs最新v2（11-03UTC），当前HTML的学习层级聚类/索引与D-LSA/N-LSA、PaperTrail可查；不把kernel/索引节省当全训练收益。逐版差异、索引总成本、完整核心和独立超长文质量待。
  reconsider_after: 2026-11-09
- id: 2610.42148 / Flide
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-03实际列表→abs初筛，原10-30v1；摘要ForkAttention分支状态复用与GDN、exact arithmetic等价不等浮点逐位保证；9.5倍baseline配置与核心/状态隔离/端到端成本待深读，0–7天观察。
  reconsider_after: 2026-11-13
- id: 2610.42112 / ZHA
  reason: 11-06官方abs最新v2（11-02UTC），树状key摘要/层级路由方法HTML可读；亚二次复杂度不等真实长文服务领先，构建/更新总开销、完整核心和独立质量复跑待。
  reconsider_after: 2026-11-09
- id: 2610.41359 / LEAP
  reason: 11-06增量复评：当前原始正文/作者README可得，复核问题、方法及既有证据缺口；本轮未完成新的独立复跑或全核心审计，原质量判断不升级。既有结论与复入条件：11-03实际列表→abs初筛，原10-30v1；prefill hidden线性readout+CPU异步RLS在线长度排序适应；已完成请求监督的偏差、饥饿/SLO、漂移与总成本和完整核心待核，摘要最大数字不强推。
  reconsider_after: 2026-11-13

- id: cuda134-gpu-fractioning-20261027
  reason: Archive容量轮换；既有结论：10-27原文；scheduler放置与operator/NRI/driver执行分开，request/limit按设备、time-slicing和SM-sharing错误域不同；r615/CUDA13.4前置且非默认驱动。KAI0.18为09-23旧release，非今日新版本。未实机超限/邻居隔离。 再进入条件：可复现超额分配/故障/延迟测试，驱动支持/版本约束变化或独立安全保证。
  reconsider_after: 2026-11-11
- id: lfm3-20261027
  reason: Archive容量轮换；既有结论：10-27模型与10-28正式llama0.8合并；三混合1.73B/256K、LFM Open License、量化/微调资产可核。1GB权重不等256K进程内存，模型卡不建议复杂编程Agent；作者Q4_0单请求速度未独立。 再进入条件：同版本运行时/质量约束的独立端侧/并发复跑，工具或专用化实际收益。
  reconsider_after: 2026-11-11
- id: softmax-fix-2610.31642
  reason: Archive容量轮换；既有结论：10-22首次/10-27BJT v2；文内JAX实现区分collapse与cancellation，toy grokking/蒸馏不能外推LLM。Megatron issue8476外部单rank替身最小复现仅局部M2，PyTorch201986功能请求不等已合入；本地仅stdlib标量float32舍入示例。 再进入条件：loss实现合入、独立多rank/大词表复现、吞吐开销与LLM训练收益。
  reconsider_after: 2026-11-11
- id: mistral-large4-weights-20261029
  reason: Archive容量轮换；既有结论：10-06 API预览、10-29权重/工程交付；49B核心与52B含IO统计分开，1M标称与recipe仅验256k分开。vLLM需专用镜像、DCP容量非速度免费增益、DSpark不可简单相乘。许可MaaS条件保留；作者性能未独立复跑。 再进入条件：同镜像/负载独立成本与质量复跑、框架正式合入、上下文验证或许可/权重实质revision。
  reconsider_after: 2026-11-11
- id: openai-misalignment-monitoring-20261029
  reason: Archive容量轮换；既有结论：分层异步监控与当前API覆盖已报；METR7-8月历史红队不证明当前版本仍有相同缺陷或修复已复验。Responses持久上下文的阻断、其他Responses webhook-only与ChatCompletions未覆盖区分；异步停止不回滚工具动作。M2仅外部历史反馈。 再进入条件：当前版本独立覆盖/修复复验、API阻断契约或可靠性实测变化。
  reconsider_after: 2026-11-11
- id: pytorch-215-20261028
  reason: Archive容量轮换；既有结论：10-28正式版补报；nccl默认重写/eager/单device、legacy仅一版；FSDP2 None默认跟grad_dtype使常见归约字节翻倍；DCP新metadata不能由2.14读且无旧格式开关。作者十步parity非长时/网络故障独立验证，未本机GPU升级。 再进入条件：真实多节点恢复/精度/通信性能独立对照、兼容修复或默认语义新变化。
  reconsider_after: 2026-11-11
- id: 2611.03634 / WebHarbor
  reason: 11-04 arXiv实际列表→abs初筛，153Docker重建网站/3518任务的可重置环境；不能外推真实Web动态/视觉忠实/人工oracle，完整核心与强baseline待深核，0–7天观察。
  reconsider_after: 2026-11-08
- id: 2611.03577 / Sonar-MoE
  reason: 11-04实际列表→abs初筛，optimizer-in-backward与expert batching内存/step改善为作者配置；不clip时bitidentical不能外推global norm clipping语义，梯度累积/DP/全资产与独立复跑待，0–7天观察。
  reconsider_after: 2026-11-08
- id: 2611.03344 / FLAMIA
  reason: 11-04实际列表与HFpapers→abs初筛，Blackwell microscaling注意力的scale因果泄漏与前后向一致性问题有价值；kernel速度不当全训练速度，完整核心/长训练质量/公平baseline待，0–7天观察。
  reconsider_after: 2026-11-08
- id: 2611.03575 / VeriHarm-Bench
  reason: 11-04实际列表→abs初筛，task success与unintended side effects分开、programmatic oracle；oracle覆盖/误报、预算和完整资产待核，0–7天观察。
  reconsider_after: 2026-11-08
- id: ibm-palette-20261103
  reason: 11-03HF企业作者community原文完整读取：20B LoRA designer/coder+几何checkrepair，131deck配对harness+3.5分、三域均值59.7对60.8；plan另用frontier、baseline取论文，非同预算独立比较。geometry改善不保证事实无损，未核可复现训练/模型/核心交付，当前优先级较低，非HF团队Tier1。
  reconsider_after: 2026-11-11
- id: pytorch-ray-accelerator-sig-20261102
  reason: 11-04原11-02官方正文完整读，三路线developmentCI/hardwareawareness/transport；vendor-neutral接口/拓扑与RDT恢复有学习线索，但主要roadmap而非新已交付加速，不把成立SIG当性能/成熟度提升，暂不入选。
  reconsider_after: 2026-11-18
- id: pytorch-kvcache-meetup-recap-20261103
  reason: 11-03新复盘对应09-30活动，官方全文可读；Furiosa12,370token单请求3测的92vs900ms与LMCacheMP Mode为限定/既有工作，未核原slides/core或独立实测，不据活动发布日宣告新突破，暂缓。
  reconsider_after: 2026-11-18
- id: openai-security-sprint-bounty-20261102
  reason: 11-04两篇11-02官方Security正文已读；安全sprint伙伴与bounty范围/奖励可核，但不含足以改变当前学习/实现判断的机制与评测，不强推。https://openai.com/index/preparing-our-next-security-sprint-to-harden-openai/；https://openai.com/index/rewarding-defenders-with-bigger-bug-bounties/。
  reconsider_after: 2026-11-18
- id: openai-lifeval-20261102
  reason: 11-06从实际arXiv列表恢复LifeVal论文2611.06687v1与HTML，原图片文章不再是唯一证据；3800人美国英文WTP调查/148类别为价值代理非真实经济产出，QC/个性化rubric可查；web cache非冻结、过去对话成功可能另处取得答案，完整资产/独立评分待，0–7天观察。
  reconsider_after: 2026-11-09

- id: nvidia-pet-tensorcore-fp32-20261029
  reason: 容量轮换；既有结论：BF16x9特定Blackwell与TF32x3案例；GEMM2.2–2.5x和整MD步1.7x区分，FP32IO不等逐位一致。导数、平滑性/NVE测试只支持被测物理体系，非通用LLM稳定性或独立复现；CUTLASS例27可读。 再进入条件：独立数值/长轨迹验证、底层实现支持与完整应用成本新证据。
  reconsider_after: 2026-11-20

- id: nvidia-gds-diag-20261030
  reason: 容量轮换；既有结论：CLI/Agent skill分工、host/container早停与JSON实际steps、运行时gdscheck视图优先+文件补缺+环境覆盖、显式config隔离已静态核源码。特定替代直连可豁免部分FAIL但保留WARN，exit0非所有模式通过或性能证明。作者mock/容器报告资产非本机或独立GPU验证。 再进入条件：平台/判定语义、完整实机配置矩阵或独立路径/性能验证新证据。
  reconsider_after: 2026-11-20

- id: openai-model-spec-20261029
  reason: 容量轮换；既有结论：10-29规范新增/明确上下文、监督与副作用指导；已读快照相关条款，可转化成长期任务验收条件。公开规范是目标，现有模型未完全体现，不能当所有线上权重/权限机制已更新。 再进入条件：实际模型训练/部署交付、行为测评或公开规范实质修订。
  reconsider_after: 2026-11-20

- id: codex-0166-20261030
  reason: 容量轮换；既有结论：官方API核北京时间10-30正式版；PR57227恢复所有权明确的权限快照/显式覆盖，57839持久化reasoning用量包含标志避免resume/fork双计。作者回归测试可读，未本机复跑，不推断当前桌面版本/模型设置。 再进入条件：权限/恢复正确性新修复、独立长会话测试或版本映射证据。
  reconsider_after: 2026-11-20

- id: flux3-image-klein-20261015
  reason: 容量轮换；既有结论：10-15材料本期补报；5.6B仅图像Transformer，Qwen3VL4B编码器及9B提示扩写另算。16步蒸馏/50步Base与CFG区分，边框非硬mask，模型权重Kommunity/gated条件与代码Apache不同。H100三次预热后1.93/3.87s为作者pipeline测量，未确认包含扩写全链或独立布局/质量比较。 再进入条件：独立同预算多参考/布局质量、量化全链成本或模型/许可/框架实质变化。
  reconsider_after: 2026-11-20

- id: cuda-green-contexts-20261006
  reason: 容量轮换；既有结论：10-06旧文补报；Driver12.4/Runtime13.1并非今天新增。显式context/stream绑定SM+workqueue，保留device级cudaSetDevice；资源寿命跟device非context，非完整安全/带宽隔离。148SM作者8/140划分event计时7us对140us只特定kernel，需同时计bulk吞吐，未独立跑GPU。 再进入条件：独立关键延迟/后台吞吐、资源/版本契约或跨硬件适用变化。
  reconsider_after: 2026-11-20

- id: 2611.06841 / ServerBench
  reason: 11-06实际arXiv→abs，11模型/3部署/22of33系统verified；latency-qualified token value/GPU cost和stateful replay值得观察，作者4.87x不是通用生产收益。完整harness/verifier隔离、强baseline/总试验成本待，0–7天。
  reconsider_after: 2026-11-09

- id: 2611.06858 / CompressionBench
  reason: 11-06实际arXiv→abs，29/36提交通过，PPL优化与generation能力验证分开；挑每任务最好agent非单agent平均，存储/时间预算、全核心与独立验证待，0–7天。
  reconsider_after: 2026-11-09

- id: 2611.06828 / Systolic Linear Attention
  reason: 11-06实际LG→abs，TPU256tile分组decay与fusedsolve，1.6–2.5xlayer/11–24%训练为作者指定配置；exact inversion另口径，完整核心/等预算质量与独立复跑待，0–7天。
  reconsider_after: 2026-11-09

- id: 2611.06147 / SafeStart
  reason: 11-06实际AI→abs，expert reduction的refusal损失与MMLU分开，prefill+前8token全专家保留大部offline加速；9模型仅3显著、889heldout2/3非劣边界保留，完整核心/在线SLO和适应攻击待，0–7天。
  reconsider_after: 2026-11-09

- id: 2611.05926 / Split-KV
  reason: 11-06实际AI→abs，diffusiondrafter训练Q远小于KV、query-sized通信与LPT，64CP效率为作者；不是所有attention/context parallelism通用优势，正文/核心和强baseline待，0–7天。
  reconsider_after: 2026-11-09

- id: hf-phonon-integration-20261105
  reason: 11-05作者/HF技术文完整读：两周前已开放模型，本次复盘ptts多后端与Transformers5.21实现；31mApache/40mNC区分，decoder-only音频tokenizer+预制voice，TTFA榜非所有质量领先。完整核心/设备能耗、中文覆盖与独立自然度待；当前utility中，暂缓。https://huggingface.co/blog/phonon-tts
  reconsider_after: 2026-11-13

- id: allenai-statebench-20261103
  reason: 11-06RSS补漏Ai2作者全文，immutable/reassign/selfupdate/reference四层，matched形式与训练/推理长度区分。direct训练小模型泛化不等pretrained自然任务能力；固定变量与算术precision边界，完整代码/独立实验待。https://huggingface.co/blog/allenai/statebench
  reconsider_after: 2026-11-09

- id: dharma-field-extractor-20261104
  reason: 作者正文读到训练/评测范围，43,384例LoRA+OCR基座、schema/null为作者声明；未完成核心/不可得内部训练集与独立多域质量成本验证，不凭自报超过frontier推荐。https://huggingface.co/blog/Dharma-AI/dharma-field-extractor
  reconsider_after: 2026-11-09

- id: cwe-bench-v2-20261103
  reason: 11-06RSS补漏作者全文：100public91CWE、deterministic程序oracle经人工+LLM面板检查，gated条款/登录非匿名数据全可得；heldout联系获取，程序性不证明oracle完备，完整任务深核/独立公平预算待。https://huggingface.co/blog/cwe-bench
  reconsider_after: 2026-11-09

- id: nvidia-auto-ontology-20261106
  reason: 11-06Trending→官方README：元数据ontology/MCP与SQLeval另仓、NIM+PGV/认证可读，Apache2但当前不接外部贡献；README承诺certification不当已核正确性保证，完整SQL验证/权限核心与独立BIRD强基线待，不按星数推荐。https://github.com/NVIDIA/auto-ontology
  reconsider_after: 2026-11-09

- id: vercel-agent-desktop-20261106
  reason: 11-06Trending→官方README：OSAX tree/CLI+C库、snapshot限定ref与STALE/AMBIGUOUS，非自带模型；源码/平台覆盖和独立动态UI错误率未深核，现有CUA不替换或安装。https://github.com/vercel-labs/agent-desktop
  reconsider_after: 2026-11-09

- id: openai-misc-news-20261103-05
  reason: 11-06官方原文核Pierre待监管收购、GovCloud既有模型渠道、社区infra政策与物理工程案例；后者制造公差仍需人审、BenchCAD新internal模型非API开放。未具备本期精选所需方法/可复现增量，保留低频观察，不当已交付通用能力。
  reconsider_after: 2026-11-20

- id: claude-marketplace-20261104
  reason: 官方11-04全文：25伙伴产品/承诺支出可采购，主要商用渠道，缺当前学习所需独立实现/评测，暂缓；历史cursor尚未接上不推进。https://claude.com/resources/articles/new-agents-and-products-claude-marketplace
  reconsider_after: 2026-11-20

- id: pytorch-cfp-china-20261104
  reason: 11-06官方全文核征稿截至11-10、活动12-12；活动日与技术交付分开，低技术增量不推荐。https://pytorch.org/blog/call-for-proposals-pytorch-day-china-2026/
  reconsider_after: 2026-11-20

- id: nvidia-factory-byte-sre-20261104-05
  reason: 11-06官方原文范围核：每字节五优化主要既有co-design汇总，不把30x/MW归因单项HBM；SREagent读权限/独立sandbox与recommendation分开，FOXearlyaccess与示范非已验证通用工厂收益。完整公开核心/独立结果未闭合，不重复先前归因/恢复精选。
  reconsider_after: 2026-11-13

- id: nvidia-dsxos-20261106-late
  reason: 11-06额外发现UTC11-05T17:00，晚于触发截止46秒；原文配置/认证/运维链路已初读，保留nextday待核AICR/NVCRE/NVSentinel核心与重验触发条件。不可因新聚合文默认为所有驱动升级自动重验；未完成全评，NVIDIA源旧三字段保留防漏。https://developer.nvidia.com/blog/configure-certify-and-operate-kubernetes-gpu-clusters-with-nvidia-dsx-os/
  reconsider_after: 2026-11-07

# Maintenance Notes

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
