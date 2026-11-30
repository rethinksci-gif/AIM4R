---
layout: "default"
title: "AIM4R 研究雷达 · 2026-11-30"
date: "2026-11-30"
lang: "zh"
edition: "research-radar"
issue_status: "published_degraded"
description: "本期精选 1 条，来自 35 条新内容（本轮共采集 37 条）。"
picks_count: 1
failed_sources: ["npj Computational Materials", "Nature Communications · Materials science", "npj Materials Degradation"]
picks: [{"anchor": "pick-1", "title": "MACE 基础势函数模拟 CuZrAl 金属玻璃", "why": "看它用 Cu-Zr-Al 给出 MACE 基础势函数与 EAM 的定量对照，以及小晶胞微调反而损害无序动力学这一反直觉结果。", "topic": "ai-materials", "topic_name": "AI × 材料与聚合物研发", "track": "main", "source_kind": "preprint", "access": "full_text", "url": "https://arxiv.org/abs/2611.34156v1"}]
---

<p class="issue-lede">本期精选 1 条，来自 35 条新内容（本轮共采集 37 条）。</p>

<nav class="reading-guide" aria-labelledby="reading-guide-title"><h2 id="reading-guide-title">本期阅读指南</h2><p>按研发问题选择原文；先看证据边界，再决定是否验证。</p><ol><li><a href="#pick-1">MACE 基础势函数模拟 CuZrAl 金属玻璃</a><span class="guide-context">AI × 材料与聚合物研发 · 已读全文</span><p>看它用 Cu-Zr-Al 给出 MACE 基础势函数与 EAM 的定量对照，以及小晶胞微调反而损害无序动力学这一反直觉结果。</p></li></ol></nav>

<p class="issue-warning" role="note">注意：本次有 3 个来源采集失败（npj Computational Materials, Nature Communications · Materials science, npj Materials Degradation），覆盖可能不完整。</p>

<h2 id="topic-ai-materials">AI × 材料与聚合物研发</h2>

<article class="pick" id="pick-1" data-track="main">
<p class="pick-badges"><span class="badge" data-kind="kind" data-value="preprint">预印本</span><span class="badge" data-kind="access" data-value="full_text">已读全文</span><span class="badge" data-kind="review" data-value="preprint">未经同行评审</span></p>
<h3>MACE 基础势函数模拟 CuZrAl 金属玻璃</h3>
<p class="pick-why"><span class="label">为什么值得读</span>看它用 Cu-Zr-Al 给出 MACE 基础势函数与 EAM 的定量对照，以及小晶胞微调反而损害无序动力学这一反直觉结果。</p>
<p class="pick-actions"><a class="read-original" href="https://arxiv.org/abs/2611.34156v1">阅读原文 ↗</a><a class="read-fulltext" href="https://arxiv.org/html/2611.34156">已读全文版本 ↗</a><span class="pick-meta">arXiv · AI for materials &amp; polymers · 发布 11月25日 · 收录 11月30日</span></p>
<div class="pick-body">
<h4 data-block="advance">新增进展</h4>
<p>把按单一成分拟合的 Mendelev Cu-Zr EAM 势换成 OMAT 预训练的 MACE 基础势函数，在同一套 MD 淬火流程下比较能量、力、应力、结构与弹性，并把评测从参考成分 Cu0.46Zr0.46Al0.08 扩展到三元良玻璃形成区。同时比较两条微调路线：LJ 代理模型热力学采样与 ASSYST 小晶胞自动化数据生成。</p>
<h4 data-block="evidence">关键证据</h4>
<p>全文已读，属预印本，验证全部为模拟（VASP 6.5.1 PBE、LAMMPS）。在 MD 淬火对静态 DFT 的基准中，预训练 MACE-OMAT 保持约 1.9 meV/atom 与 81.0 meV/Å，LJ 微调为 1.6 meV/atom 与 80.1 meV/Å，应力误差由 3.9 降到 1.2 meV/Å³，弹性评分由 0.53 改善到 0.40。ASSYST 微调反而退化到 4.1 meV/atom 与 109.9 meV/Å，而 EAM 在成分迁移测试中为 9.1 meV/atom 与 214.7 meV/Å，综合评分 NES=2.54（MACE 家族 0.40–0.53）；体模量平均绝对误差 6.6 GPa（6%），但 G 与 E 分别高估 31% 与 27%。</p>
<h4 data-block="significance">研发意义</h4>
<p>文中报告淬火间散布远小于成分引起的模量变化，这是把模量用于成分筛选的前提。编辑推断：若要跨成分筛选金属玻璃弹性性质，可先用预训练基础势函数扫描趋势，但剪切相关的 G、E 需先校正该系统性偏差再用于定量判据。</p>
<h4 data-block="boundaries">适用边界</h4>
<p>结论限于 Cu-Zr-Al 一个合金家族与 MACE 一个架构，PBE 级别，冷却速率与观测窗口远离实验；g(r) 比较未引入实验结构参照，只说明各 MACE 变体相互一致，也没有独立复现。剪切量的偏差部分归因于样品小与快淬，DFT 本身相对实验也有偏移，构成可达一致度的下限。</p>
<h4 data-block="next_step">下一步</h4>
<p>先读“2.1.1 MD quenching - benchmark”看能量、力、应力与 g(r) 的主对照，再读“3 Discussion”取汇总数字与作者自陈的限制。编辑建议的小验证：在自己关心的三元成分上，用预训练 MACE-OMAT 与现有 EAM 各跑同一淬火流程，留出部分成分做泛化测试，比较能量与力 RMSE 及 G、E 偏差。</p>
</div>
<details class="pick-evidence"><summary>证据记录</summary><p class="evidence-hint">字段与摘录保留原文语言，按来源报告填写。</p><dl><dt>材料体系</dt><dd lang="en">Cu-Zr-Al metallic glass at reference composition Cu0.46Zr0.46Al0.08 and across the good glass-forming ability region; MACE foundation models pre-trained on OMAT, MPtrj and MPtrj+sAlex; MACE-OMAT-LJ and MACE-OMAT-ASSYST fine-tuned variants; classical EAM potential (Mendelev Cu-Zr) baseline.</dd><dt>数据规模</dt><dd lang="en">Not reported in supplied text for total dataset size; reported: four pre-trained MACE foundation models, two fine-tuned MACE-OMAT variants, and an EAM baseline fitted to a few hundred DFT configurations of 96–128 atoms at a single composition.</dd><dt>批次/批号</dt><dd lang="en">Multiple pre-training corpora and fine-tuning datasets were used (OMAT, MPtrj, MPtrj+sAlex, LJ-surrogate, ASSYST); quench-to-quench scatter is reported, but the number of batches, lots, suppliers or instruments is not reported.</dd><dt>条件</dt><dd lang="en">MD quenching trajectories with static DFT evaluation of energy, forces and stresses; total and partial radial distribution functions; isotropic elastic constants (E, B, G, ν); simple shear; constant-pressure heat capacity across the glass transition; VASP 6.5.1 with PBE and no spin polarization; LAMMPS 10 Sep 2025 with ML-IAP; cooling rates and observation windows far from experiment.</dd><dt>比较基线</dt><dd lang="en">Classical EAM potential (Mendelev Cu-Zr) as baseline; DFT and experimental baselines for structural, elastic, mechanical and thermal properties.</dd><dt>验证方法</dt><dd lang="en">Systematic comparison against a classical EAM potential by analyzing MD quenching trajectories; validation of structural, elastic, mechanical and thermal properties against DFT and experimental baselines; zero-shot held-out splits and fine-tuning protocols; compositional generalization across the ternary good-GFA region.</dd><dt>验证环境</dt><dd>仿真</dd><dt>独立复现</dt><dd class="missing">未报告</dd><dt>事件日期</dt><dd class="missing">未知</dd></dl><p class="evidence-sub">原文摘录</p><ol class="quotes"><li><q lang="en">Here we demonstrate that foundation potentials are ready to describe structural disorder—reproducing the structure, quenching dynamics, and mechanical and thermal properties of the amorphous state at near first-principles accuracy—using the prototypical Cu-Zr-Al MG as a rigorous benchmark.</q> <span class="quote-loc" lang="en">— Abstract</span></li><li><q lang="en">The foundation models, particularly the pre-trained MACE-OMAT and its LJ-fine-tuned variant (MACE-OMAT-LJ), demonstrate exceptional predictive accuracy out-of-the-box.</q> <span class="quote-loc" lang="en">— 2.1.1 MD quenching - benchmark</span></li><li><q lang="en">fine-tuning on target MG structures derived from LJ surrogate models yields only modest improvements over the pre-trained baseline, whereas specialization on the automated small-cell database (ASSYST) proves detrimental for capturing disordered dynamics.</q> <span class="quote-loc" lang="en">— Abstract</span></li><li><q lang="en">Finally, as MD-quenching tests show, it does not transfer in composition (9.1 meV/atom, 214.7 meV/Å), which is what disqualifies it for screening applications.</q> <span class="quote-loc" lang="en">— 3 Discussion</span></li><li><q lang="en">Our results indicate that pre-training coverage is a key factor in whether a machine-learned potential can describe structural disorder—at least for the architecture examined here—more so than the amount of system-specific data it is shown afterwards.</q> <span class="quote-loc" lang="en">— 3 Discussion</span></li></ol><p class="check-note">自动检查（引用一致性，不是事实核验）：5 条摘录可在已读文本中定位。</p></details>
</article>
