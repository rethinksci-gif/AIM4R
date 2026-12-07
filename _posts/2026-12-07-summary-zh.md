---
layout: "default"
title: "AIM4R 研究雷达 · 2026-12-07"
date: "2026-12-07"
lang: "zh"
edition: "research-radar"
issue_status: "published_degraded"
description: "本期精选 2 条，来自 37 条新内容（本轮共采集 41 条）。其中 1 条列入探索栏目。"
picks_count: 2
failed_sources: ["npj Computational Materials", "Nature Communications · Materials science", "npj Materials Degradation"]
picks: [{"anchor": "pick-1", "title": "LLM闭环筛选含氟电解液添加剂", "why": "想知道LLM闭环筛选能否真的产出可用的高压锂金属电解液添加剂，这篇预印本给出了扣式电池与软包电池的实测对比。", "topic": "ai-materials", "topic_name": "AI × 材料与聚合物研发", "track": "main", "source_kind": "preprint", "access": "full_text", "url": "https://arxiv.org/abs/2611.40689v1"}, {"anchor": "pick-2", "title": "Mg-Ir-H 凸包判定依赖参考相集", "why": "读它：用凸包能差或 MLIP 判断稳定性时，Mg-Ir-H 案例显示缺失参考相即可翻转判定，并对照了实验合成记录。", "topic": "data-trust", "topic_name": "数据上下文、验证与可信决策", "track": "explore", "source_kind": "preprint", "access": "abstract_or_summary", "url": "https://arxiv.org/abs/2611.39233v1"}]
---

<p class="issue-lede">本期精选 2 条，来自 37 条新内容（本轮共采集 41 条）。其中 1 条列入探索栏目。</p>

<nav class="reading-guide" aria-labelledby="reading-guide-title"><h2 id="reading-guide-title">本期阅读指南</h2><p>按研发问题选择原文；先看证据边界，再决定是否验证。</p><ol><li><a href="#pick-1">LLM闭环筛选含氟电解液添加剂</a><span class="guide-context">AI × 材料与聚合物研发 · 已读全文</span><p>想知道LLM闭环筛选能否真的产出可用的高压锂金属电解液添加剂，这篇预印本给出了扣式电池与软包电池的实测对比。</p></li><li><a href="#pick-2">Mg-Ir-H 凸包判定依赖参考相集</a><span class="guide-context">数据上下文、验证与可信决策 · 仅读到摘要 · 探索栏目</span><p>读它：用凸包能差或 MLIP 判断稳定性时，Mg-Ir-H 案例显示缺失参考相即可翻转判定，并对照了实验合成记录。</p></li></ol></nav>

<p class="issue-warning" role="note">注意：本次有 3 个来源采集失败（npj Computational Materials, Nature Communications · Materials science, npj Materials Degradation），覆盖可能不完整。</p>

<h2 id="topic-ai-materials">AI × 材料与聚合物研发</h2>

<article class="pick" id="pick-1" data-track="main">
<p class="pick-badges"><span class="badge" data-kind="kind" data-value="preprint">预印本</span><span class="badge" data-kind="access" data-value="full_text">已读全文</span><span class="badge" data-kind="review" data-value="preprint">未经同行评审</span></p>
<h3>LLM闭环筛选含氟电解液添加剂</h3>
<p class="pick-why"><span class="label">为什么值得读</span>想知道LLM闭环筛选能否真的产出可用的高压锂金属电解液添加剂，这篇预印本给出了扣式电池与软包电池的实测对比。</p>
<p class="pick-actions"><a class="read-original" href="https://arxiv.org/abs/2611.40689v1">阅读原文 ↗</a><a class="read-fulltext" href="https://arxiv.org/html/2611.40689">已读全文版本 ↗</a><span class="pick-meta">arXiv · Autonomous experiments &amp; experiment design · 发布 11月30日 · 收录 12月7日</span></p>
<div class="pick-body">
<h4 data-block="advance">新增进展</h4>
<p>FLEX让五个LLM在由文献挖掘的822个含氟分子扩展出的24,327个候选空间中排序并说明理由，专家挑选其中少数分子做实验，结果以提示词形式回灌，不重新训练模型。与消融提示词相比，完整反馈提示词使专家对新候选池的测试优先级评分略升（3.12对2.98），解释也更可操作。文中未与贝叶斯优化或主动学习平台做正面对照。</p>
<h4 data-block="evidence">关键证据</h4>
<p>全文可读，属预印本、未经同行评审，验证为实验室规模，未见独立复现。五个LLM对21,131个具完整DFT描述符的分子分212批排序；九种添加剂在1、3、5 wt%下测试，每个条件三只独立电池，但只报告一只代表性电池。两种环状酸酐在4.7 V下80循环后容量保持至少78.9%，基础电解液BE为11.3%（BE约65循环后骤降），软包电池26循环后保持92%以上。九种添加剂中，全电池容量保持率与氧化漏电流的相关性（Spearman rho=-0.83）强于与锂沉积/剥离可逆性的相关性（rho=0.50）。</p>
<h4 data-block="significance">研发意义</h4>
<p>对添加剂筛选来说，可用的启示是先用多端点测试（库仑效率、极化、浮充电流、R80）来取舍，不能只看单一库仑效率：P034提高CE却漏电流、全电池衰减，F062不提高CE却稳定循环，单指标会误判。编辑推断：把浮充电流当前置过滤，或可减少进入全电池的候选数，但这需在其他盐/溶剂体系复现该相关性后才成立。</p>
<h4 data-block="boundaries">适用边界</h4>
<p>仅有单实验室数据，未涉及添加剂批次间差异或跨供应商验证，也没有超出80个扣式循环与26个软包循环的长期数据；专家评分者含部分作者，未经完全独立的外部专家复核；候选空间源自文献，结构族分布不均。</p>
<h4 data-block="next_step">下一步</h4>
<p>建议先读结果2.3节的多端点对比。可向作者索取三只平行电池的逐只一致性数据与不同供应商批次结果；若自行验证，编辑建议在自有基础电解液中设BE对照、按批次分组盲测R80与浮充电流。</p>
</div>
<details class="pick-evidence"><summary>证据记录</summary><p class="evidence-hint">字段与摘录保留原文语言，按来源报告填写。</p><dl><dt>材料体系</dt><dd lang="en">Fluorinated electrolyte additives in a base electrolyte of 1.0 M LiPF6 in EC/EMC/DMC (1:1:1 by volume), tested with LiNi0.8Co0.1Mn0.1O2 cathodes and lithium-metal anodes; named additives include P031, P034, P016, F012, F026, F027, F034, F062 and F064</dd><dt>数据规模</dt><dd lang="en">822 unique fluorinated molecules mined from literature; 24,327 fluorinated molecules in the expanded library; 21,131 library molecules with complete DFT descriptors screened by five LLMs; nine additives tested at 1, 3 and 5 wt%; three independent cells per condition; five experts; each model completed all 212 batches</dd><dt>批次/批号</dt><dd lang="en">Multiple additive suppliers were used; the screening library was divided into fixed batches of at most 100 molecules; each model completed all 212 batches; three independent cells were tested per condition; additive lot numbers: not reported</dd><dt>条件</dt><dd lang="en">CR2032 coin cells with Celgard 2500 separators and 40 microlitres of electrolyte, tested at 28 degrees C unless otherwise stated; full-cell capacity retention after 80 cycles at 4.7 V; pouch-cell cycling for 26 cycles; NCM811 loading 9.2 mg cm-2 and nominal areal capacity 1.63 mAh cm-2; DFT geometry optimisation and frequency analysis at B3LYP-D3(BJ)/6-311+G(d,p) with SMD acetone, with single points at B3LYP-D3(BJ)/def2-TZVP</dd><dt>比较基线</dt><dd lang="en">Base electrolyte BE (1.0 M LiPF6 in EC/EMC/DMC, 1:1:1 by volume); ablated Feedback prompts (FP-No hypotheses, FP-Cases only, FP-Positive case only) for explanation ratings</dd><dt>验证方法</dt><dd lang="en">Experimental confirmation in lithium plating/stripping, full coin cells and pouch cells; three independent cells per condition with one representative cell reported; expert ratings of screening explanations with model identities concealed; feedback was returned without retraining</dd><dt>验证环境</dt><dd>实验室</dd><dt>独立复现</dt><dd class="missing">未报告</dd><dt>事件日期</dt><dd class="missing">未知</dd></dl><p class="evidence-sub">原文摘录</p><ol class="quotes"><li><q lang="en">Here we present FLEX, an expert-guided closed loop in which large language models (LLMs) select candidates and explain their choices.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Literature-mined fluorinated molecules seeded a space expanded to 24,327 candidates; five LLMs screened it, experts chose molecules to test, and results fed back without retraining.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Feedback redirected selection and made explanations more actionable, as rated by experts.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Among nine additives, two cyclic anhydrides improved lithium reversibility, protected both electrodes and retained at least 78.9% capacity after 80 cycles at 4.7 V, versus 11.3% for the base electrolyte, and over 92% after 26 pouch-cell cycles.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Mechanism analysis linked lithium reversibility more closely to Li+-coordinated reduction potentials than to LUMO energies and distilled two design routes.</q> <span class="quote-loc" lang="en">— abstract</span></li></ol><p class="check-note">自动检查（引用一致性，不是事实核验）：5 条摘录可在已读文本中定位。</p></details>
</article>

<h2 id="explore">探索栏目</h2>

<p class="track-note">研究价值较高、但离工业应用尚远的内容。</p>

<article class="pick" id="pick-2" data-track="explore">
<p class="pick-badges"><span class="badge" data-kind="kind" data-value="preprint">预印本</span><span class="badge" data-kind="access" data-value="abstract_or_summary">仅读到摘要</span><span class="badge" data-kind="review" data-value="preprint">未经同行评审</span></p>
<h3>Mg-Ir-H 凸包判定依赖参考相集</h3>
<p class="pick-why"><span class="label">为什么值得读</span>读它：用凸包能差或 MLIP 判断稳定性时，Mg-Ir-H 案例显示缺失参考相即可翻转判定，并对照了实验合成记录。</p>
<p class="pick-actions"><a class="read-original" href="https://arxiv.org/abs/2611.39233v1">阅读原文 ↗</a><span class="pick-meta">arXiv · AI for materials &amp; polymers · 发布 11月29日 · 收录 12月7日</span></p>
<div class="pick-body">
<h4 data-block="advance">新增进展</h4>
<p>此前凸包能差常被当作化合物自身属性；作者重建 Mg-Ir-H 凸包，量化参考相集的影响，并指出报告稳定的研究把两个能单独翻转符号的相放在自己的凸包上，却未命名最大的两个。这是对既有凸包流程的审计，不是新势函数。</p>
<h4 data-block="evidence">关键证据</h4>
<p>仅读到摘要，预印本，未经同行评审。重建 1342 条 Mg-Ir-H 条目：212 个缺失组成中 4 个单独翻转符号；数据库持有的 4 个已合成氢化物距凸包 9.1 meV/atom 以内、3 个在 0.4 以内，从未合成的化合物则远七倍；十个决定性相重算得 89.75，对比数据库的 85.49 meV/atom；三个机器学习势把该化合物放在各自凸包上。验证为对照实验合成记录、两个命名留出案例和预注册数值的混合设置，独立复现未报告。</p>
<h4 data-block="significance">研发意义</h4>
<p>编辑推断：做氢化物筛选时，近凸包候选的稳定性结论应连同参考相集一起报告；否则补充一个缺失相就可能把稳定判为不稳定。</p>
<h4 data-block="boundaries">适用边界</h4>
<p>摘要未给出参考相集完整清单和凸包计算细节，也未报告独立复现；摘要未报告 Mg2IrH6 的实验合成或确认。2002 年合成的氢化物在三个数据库中均缺失，两个留出案例的具体表现未展开。</p>
<h4 data-block="next_step">下一步</h4>
<p>编辑建议：向作者索要十个决定性相与两个留出案例的清单；再用自己的凸包流程取一组近凸包候选，加入一个遗漏参考相后重算，记录判定翻转比例，基线为原相集下的凸包能差。</p>
</div>
<details class="pick-evidence"><summary>证据记录</summary><p class="evidence-hint">字段与摘录保留原文语言，按来源报告填写。</p><dl><dt>材料体系</dt><dd lang="en">Mg-Ir-H chemistry; cubic Mg2IrH6; synthesised hydrides, including a hydride made in 2002</dd><dt>数据规模</dt><dd lang="en">1342 entries; 212 absent compositions; ten decisive phases; four synthesised hydrides; three databases; three machine-learning potentials; two held-out cases</dd><dt>批次/批号</dt><dd lang="en">not reported; three studies, three databases, and three machine-learning potentials are referenced</dd><dt>条件</dt><dd lang="en">ambient pressure for the predicted superconductor; convex-hull construction from 1342 Mg-Ir-H entries; recomputation of ten decisive phases against pre-registered numbers; two held-out cases</dd><dt>比较基线</dt><dd lang="en">the database hull and its 85.49 meV/atom value; pre-registered numbers; the three prior studies&#x27; phase sets; the laboratory record</dd><dt>验证方法</dt><dd lang="en">Comparison against the laboratory record of synthesised hydrides; testing on two named held-out cases; recomputation against pre-registered numbers; checking whether three machine-learning potentials place the compound on their own hull</dd><dt>验证环境</dt><dd>混合</dd><dt>独立复现</dt><dd class="missing">未报告</dd><dt>事件日期</dt><dd class="missing">未知</dd></dl><p class="evidence-sub">原文摘录</p><ol class="quotes"><li><q lang="en">The energy above the convex hull is reported as a property of a compound. It is a property of the compound, and the phase set it was compared against, which the number does not show.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">three studies disagree on whether cubic Mg2IrH6, a predicted ambient-pressure superconductor, is thermodynamically stable.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Rebuilding the Mg-Ir-H hull from 1342 entries, only four of 212 absent compositions flip the sign alone; the study reporting stability held two of them on its own hull and names the two largest nowhere.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">The asymmetry has a structural reason: one added phase overturns a stable verdict, no single removal an unstable one.</q> <span class="quote-loc" lang="en">— abstract</span></li><li><q lang="en">Against the laboratory record, the four synthesised hydrides the database holds lie within 9.1 meV/atom of the hull and three within 0.4, the compound never made is seven times further, a hydride made in 2002 is absent from all three databases holding this chemistry</q> <span class="quote-loc" lang="en">— abstract</span></li></ol><p class="check-note">自动检查（引用一致性，不是事实核验）：5 条摘录可在已读文本中定位。</p></details>
</article>
