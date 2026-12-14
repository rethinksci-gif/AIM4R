---
layout: "default"
title: "AIM4R 研究雷达 · 2026-12-14"
date: "2026-12-14"
lang: "zh"
edition: "research-radar"
issue_status: "published_degraded"
description: "本期精选 2 条，来自 40 条新内容（本轮共采集 44 条）。其中 1 条列入探索栏目。"
picks_count: 2
failed_sources: ["npj Computational Materials", "Nature Communications · Materials science", "Nature Machine Intelligence"]
picks: [{"anchor": "pick-1", "title": "HiMat：分布偏移下的分层新颖性评分", "why": "做主动学习选样、需向标注集外外推时，可看这篇不依赖模型预测的分层新颖性评分与五种采集基线的多轮模拟对照。", "topic": "ai-materials", "topic_name": "AI × 材料与聚合物研发", "track": "main", "source_kind": "preprint", "access": "full_text", "url": "https://arxiv.org/abs/2612.10520v1"}, {"anchor": "pick-2", "title": "RSATB：免对角化算电子观测量", "why": "若你的仿真卡在“把大规模学习型 LCAO 哈密顿量转成可测观测量”这一步，这篇给出的精度界与实测标度数据值得先看一眼。", "topic": "ai-materials", "topic_name": "AI × 材料与聚合物研发", "track": "explore", "source_kind": "preprint", "access": "abstract_or_summary", "url": "https://arxiv.org/abs/2612.18676v1"}]
---

<p class="issue-lede">本期精选 2 条，来自 40 条新内容（本轮共采集 44 条）。其中 1 条列入探索栏目。</p>

<nav class="reading-guide" aria-labelledby="reading-guide-title"><h2 id="reading-guide-title">本期阅读指南</h2><p>按研发问题选择原文；先看证据边界，再决定是否验证。</p><ol><li><a href="#pick-1">HiMat：分布偏移下的分层新颖性评分</a><span class="guide-context">AI × 材料与聚合物研发 · 已读全文</span><p>做主动学习选样、需向标注集外外推时，可看这篇不依赖模型预测的分层新颖性评分与五种采集基线的多轮模拟对照。</p></li><li><a href="#pick-2">RSATB：免对角化算电子观测量</a><span class="guide-context">AI × 材料与聚合物研发 · 仅读到摘要 · 探索栏目</span><p>若你的仿真卡在“把大规模学习型 LCAO 哈密顿量转成可测观测量”这一步，这篇给出的精度界与实测标度数据值得先看一眼。</p></li></ol></nav>

<p class="issue-warning" role="note">注意：本次有 3 个来源采集失败（npj Computational Materials, Nature Communications · Materials science, Nature Machine Intelligence），覆盖可能不完整。</p>

<h2 id="topic-ai-materials">AI × 材料与聚合物研发</h2>

<article class="pick" id="pick-1" data-track="main">
<p class="pick-badges"><span class="badge" data-kind="kind" data-value="preprint">预印本</span><span class="badge" data-kind="access" data-value="full_text">已读全文</span><span class="badge" data-kind="review" data-value="preprint">未经同行评审</span></p>
<h3>HiMat：分布偏移下的分层新颖性评分</h3>
<p class="pick-why"><span class="label">为什么值得读</span>做主动学习选样、需向标注集外外推时，可看这篇不依赖模型预测的分层新颖性评分与五种采集基线的多轮模拟对照。</p>
<p class="pick-actions"><a class="read-original" href="https://arxiv.org/abs/2612.10520v1">阅读原文 ↗</a><a class="read-fulltext" href="https://arxiv.org/html/2612.10520">已读全文版本 ↗</a><span class="pick-meta">arXiv · Uncertainty, shift &amp; provenance in materials/process data · 发布 12月7日 · 收录 12月14日</span></p>
<div class="pick-body">
<h4 data-block="advance">新增进展</h4>
<p>对照的采集基线依赖模型不确定度或有限新颖性判据；HiMat 用无标签结构计算组成、晶体原型与 SOAP 局部几何三层信号，按权重几何平均成采集分数，并在每轮用更新后的标注集重算。</p>
<h4 data-block="evidence">关键证据</h4>
<p>四套晶体数据集（4,764、18,928、45,229、1,578 个）做 20% 初始标注、20% 留出测试、60% 候选池划分，5 折、初始轮后 4 轮模拟；backbone 为 ALIGNN、CrystalFramer、SODNet，对照 DER、Deep Ensemble、MC Dropout、Conformal Prediction 与 FUSION，预印本且仅模拟验证。报告称 HiMat 每轮测试误差最低，mp-20 时序泛化差距在若干轮约为最强基线一半，supercon3d 一轮后回收 87.5% 的留出高 Tc 超导体（基线 15% 至 51%）；五种几何指纹中 SOAP 每轮 MAE 最低。</p>
<h4 data-block="boundaries">适用边界</h4>
<p>仅模拟，未报告合成或湿实验验证；未报告真实部署、四数据集外体系、批次/供应商/仪器变异，也未见独立复现。记录未列出三层权重的具体取值与敏感性分析。</p>
<h4 data-block="next_step">下一步</h4>
<p>先读 §4.1 实验设置核对划分、backbone 与五类基线，再查三层权重取值。编辑建议：固定同一初始标注集和候选池，与一个不确定性基线并跑，按留出批次或供应商分组的测试 MAE 与高性能候选回收率比较。</p>
</div>
<details class="pick-evidence"><summary>证据记录</summary><p class="evidence-hint">字段与摘录保留原文语言，按来源报告填写。</p><dl><dt>材料体系</dt><dd lang="en">inorganic crystals (matbench_dielectric), perovskite structures (matbench_perovskites), Materials Project crystals (mp-20), and superconductor crystals (supercon3d); representations include composition, crystallographic prototype (space group/Wyckoff), and SOAP local atomic environment geometry</dd><dt>数据规模</dt><dd lang="en">matbench_dielectric: 4,764 inorganic crystals; matbench_perovskites: 18,928 perovskite structures; mp-20: 45,229 crystals; supercon3d: 1,578 crystals; 5 folds per dataset; R=4 active learning rounds after initial round 0</dd><dt>批次/批号</dt><dd class="missing">未报告</dd><dt>条件</dt><dd lang="en">Explicit out-of-distribution splits with 20% initial labeled set, 20% held-out test set, and 60% candidate pool; dataset-specific ordering/grouping for splits; 5 folds per dataset; R=4 active learning rounds after initial round 0; per-dataset batch size B_r=floor(|P^(0)|/R) for rounds r=1,...,R-1; backbones ALIGNN, CrystalFramer, and SODNet; fine-tuning from previous-round checkpoint; 20% of labeled set held out for early stopping; regression normalizer refitted each round</dd><dt>比较基线</dt><dd lang="en">DER; Deep Ensemble (5 independent models); MC Dropout (T=30 stochastic forward passes); Conformal Prediction (alpha=0.1); FUSION</dd><dt>验证方法</dt><dd lang="en">Multi-round active-learning discovery simulations on four datasets under explicit out-of-distribution splits, with 5 folds and mean MAE^(r) reported across folds; comparison against baseline acquisition strategies on a held-out test set; additional experiment replacing the SOAP fingerprint with ACSF, Coulomb, Ewald, and Sine fingerprints</dd><dt>验证环境</dt><dd>仿真</dd><dt>独立复现</dt><dd class="missing">未报告</dd><dt>事件日期</dt><dd class="missing">未知</dd></dl><p class="evidence-sub">原文摘录</p><ol class="quotes"><li><q lang="en">In this work, we propose HiMat, a model-agnostic informativeness scoring method that quantifies hierarchical material novelty through composition, prototype, and geometry signals computed directly from unlabeled structures.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Across datasets and baselines, HiMat achieves the lowest test error at every round.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">On mp-20, it maintains the smallest temporal generalization gap across all rounds, reducing the gap to roughly half that of the strongest baseline in several rounds.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">On supercon3d, it recovers 87.5% of held-out high-temperature superconductors after a single round, compared with 15% to 51% for baseline methods.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">These results demonstrate that hierarchical novelty provides more effective guidance for discovering materials beyond the current labeled distribution than acquisition strategies based on limited novelty criteria.</q> <span class="quote-loc" lang="en">— abstract</span></li></ol><p class="check-note">自动检查（引用一致性，不是事实核验）：5 条摘录可在已读文本中定位。</p></details>
</article>

<h2 id="explore">探索栏目</h2>

<p class="track-note">研究价值较高、但离工业应用尚远的内容。</p>

<article class="pick" id="pick-2" data-track="explore">
<p class="pick-badges"><span class="badge" data-kind="kind" data-value="preprint">预印本</span><span class="badge" data-kind="access" data-value="abstract_or_summary">仅读到摘要</span><span class="badge" data-kind="review" data-value="preprint">未经同行评审</span></p>
<h3>RSATB：免对角化算电子观测量</h3>
<p class="pick-why"><span class="label">为什么值得读</span>若你的仿真卡在“把大规模学习型 LCAO 哈密顿量转成可测观测量”这一步，这篇给出的精度界与实测标度数据值得先看一眼。</p>
<p class="pick-actions"><a class="read-original" href="https://arxiv.org/abs/2612.18676v1">阅读原文 ↗</a><span class="pick-meta">arXiv · AI for materials &amp; polymers · 发布 12月11日 · 收录 12月14日</span></p>
<div class="pick-body">
<h4 data-block="advance">新增进展</h4>
<p>RSATB 不走对角化：它先构造可复用的图局部逆重叠因子来加速随机传播中反复出现的度量运算，并给出稀疏、周期、度量一致的物理速度算符表示，再配合随机 Chebyshev 与分布式稀疏线性代数，统一输出总 DOS、实空间密度、局域谱和线性响应观测量。其比较对象是对角化参考解；摘要未报告与其他免对角化方法的横向比较。</p>
<h4 data-block="evidence">关键证据</h4>
<p>仅读到摘要，属预印本，未见同行评审，验证为纯数值仿真。在金刚石、硅、铝三个体系上，总 DOS 相对对角化参考的误差低于 1%，所有观测量误差低于 10%；实测计算量随原子数按 N^1.01 标度，最大算到 1.31×10^7 个轨道。对孪三层石墨烯超莫尔的 5.92 百万轨道学习型哈密顿量，解析出平带谱重随能量的重新分布，但该案例未给误差指标。</p>
<h4 data-block="significance">研发意义</h4>
<p>编辑推断：若你的流程是先用机器学习哈密顿量生成大体系 LCAO 算符、再回头算谱与局域响应，瓶颈正是“算符到观测量”这一段，N^1.01 的实测标度说明成本随体系近似线性增长。但该标度只在作者自己的实现与硬件上测得，迁移前需确认你的重叠矩阵稀疏结构与速度算符的基组定义与之相符。</p>
<h4 data-block="boundaries">适用边界</h4>
<p>验证只比对对角化参考，未使用实验谱或测量数据。摘要未报告逐观测量的具体误差、加速倍数、内存占用，也未做跨代码或跨学习模型的对比，且无独立复现；“未报告”不等于“未做”。迁移风险在于逆重叠因子的构造开销与重叠矩阵条件数，在你的基组上是否仍可接受尚不清楚。</p>
<h4 data-block="next_step">下一步</h4>
<p>编辑建议：先读摘要中给出误差界与 N^1.01 标度的两句，再向作者索取 5.92 百万轨道案例的误差指标。自查可挑一个仍能直接对角化的中等超胞，用同一哈密顿量比较总 DOS 与局域谱，先定下可接受误差，再上大规模体系。</p>
</div>
<details class="pick-evidence"><summary>证据记录</summary><p class="evidence-hint">字段与摘录保留原文语言，按来源报告填写。</p><dl><dt>材料体系</dt><dd lang="en">Non-orthogonal LCAO Hamiltonians; machine-learned electronic-structure Hamiltonians; diamond, silicon and aluminium; a learned Hamiltonian of a twisted-trilayer-graphene supermoiré (455,140 atoms)</dd><dt>数据规模</dt><dd lang="en">Benchmarked up to 1,004,760 atoms (1.31×10^7 orbitals); applied to a learned 5.92-million-orbital Hamiltonian of a 455,140-atom twisted-trilayer-graphene supermoiré</dd><dt>批次/批号</dt><dd class="missing">未报告</dd><dt>条件</dt><dd lang="en">Non-orthogonal LCAO/linear-combination-of-atomic-orbitals operators treated without diagonalization; sparse, periodic, metric-consistent velocity operator representation; graph-local inverse-overlap factor reused across stochastic propagation; stochastic Chebyshev evaluation with distributed sparse linear algebra; applied to total DOS, real-space densities, local spectroscopy and linear-response observables</dd><dt>比较基线</dt><dd lang="en">Diagonalization references</dd><dt>验证方法</dt><dd lang="en">Comparison of RSATB observables against diagonalization references for diamond, silicon and aluminium; no experimental or field validation described in the supplied text</dd><dt>验证环境</dt><dd>仿真</dd><dt>独立复现</dt><dd class="missing">未报告</dd><dt>事件日期</dt><dd class="missing">未知</dd></dl><p class="evidence-sub">原文摘录</p><ol class="quotes"><li><q lang="en">Here we introduce RSATB, a diagonalization-free framework for general observable extraction from non-orthogonal LCAO Hamiltonians.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">First, RSATB constructs a reusable graph-local inverse-overlap factor that substantially accelerates repeated metric operations during stochastic propagation.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Across diamond, silicon and aluminium, RSATB reproduces diagonalization references with errors below 1\% for total DOS and below 10\% across all observables.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Measured computation follows $N^{1.01}$ scaling to 1,004,760 atoms ($1.31\times10^7$ orbitals).</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Applied to a learned 5.92-million-orbital Hamiltonian of a 455,140-atom twisted-trilayer-graphene supermoiré, RSATB resolves the energy-dependent redistribution of flat-band spectral weight, linking atomistic reconstruction to spatially resolved spectroscopy.</q> <span class="quote-loc" lang="en">— abstract</span></li></ol><p class="check-note">自动检查（引用一致性，不是事实核验）：5 条摘录可在已读文本中定位。</p></details>
</article>
