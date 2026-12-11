---
name: pearl-causality
description: "Structural causal inference workflow and audit protocol based on Judea Pearl's Causality (2nd ed., 2009). Use when formulating causal estimands, drawing DAGs, choosing back-door/front-door adjustment sets, deriving do-calculus identification or bounds, auditing mediation (CDE/NDE/NIE), noncompliance/IV (ITT/CACE), counterfactuals, PN/PS/PNS attribution, actual cause, Simpson's paradox, or linear SEM causal claims (因果图、后门、前门、do 演算、反事实、中介、工具变量、混杂)."
---

# Pearl《Causality》· 结构因果推断与审查规程

> 基于 Judea Pearl, *Causality: Models, Reasoning, and Inference*, 2nd ed., Cambridge University Press, 2009（正文 pp.1–398，尾声 pp.401–428）。本技能将全书压缩为「判据 + 流程 + 边界」，重在结构识别与因果审查。

## 路由与按需加载

| 任务类型 | 先读哪个文件 |
|---|---|
| 一般因果分析 / 选判据 | 用下方**三级阶梯 + 九步流程 + 判据表**直接推进 |
| 核对标准公式与图手术 | [references/cheatsheet.md](references/cheatsheet.md)（公式以本文件为准） |
| 按步骤执行某类分析（选调整集 / 写五件套结论等） | [references/patterns.md](references/patterns.md)（配方 P1–P16） |
| 审查一份因果结论 / 排查隐蔽偏差 | 下方**八条纪律** + [references/pitfalls.md](references/pitfalls.md)（24 条陷阱） |
| 查原书术语定义与页码 | [references/glossary.md](references/glossary.md) |
| 深查某章定理、推导与原书反例 | 按下方索引读 `references/chapters/chXX-*.md` |

主题涉及具体定理或边界时，先读对应 `references/` 文件再作答，不要凭记忆补写公式。

## 一句话骨架

因果推断不是纯靠数据“发现”因果，而是：**先显式写下结构假设（图 + 方程）→ 用数据检验可检验蕴含（d-分离、零偏相关、工具不等式等；可否证图但通常不能唯一证实）→ 判断目标量在假设下是否可识别 → 写出只含观测量的估计式或界 → 最后做有限样本估计与敏感度分析**。

## 一 · 三级阶梯（先定问句层级）

| 层级 | 问句 | 数学对象 | 所需知识 | 数据能单独回答吗 |
|---|---|---|---|---|
| 1 关联 Seeing | 看到 $X$，$Y$ 会怎样 | $P(y\mid x)$ | 联合分布 | 能 |
| 2 干预 Doing | 强制 $X=x$，$Y$ 会怎样 | $P(y\mid do(x))$ | 因果图 / 结构假设 | **不能**，除非无未阻断后门路径或已随机化 |
| 3 反事实 Imagining | 已发生 $y$，若当初 $x'$ 会怎样 | $P(y_{x'}\mid e)$ | 函数关系 + 外生分布（或额外机制假设） | **不能**，一般需结构模型，否则只能给界 |

## 二 · 九步流程

1. **写目标量**：层级 + 处理 + 结果 + 人群与条件（例：$P(y\mid do(x))$、CACE、$P(y_{x'}\mid x,y)$、PN）。
2. **画可争辩的图**：实箭头 = 直接因果，双箭头（$\leftrightarrow$）= 未观测共同原因；标清时间序与每条边的理由。
3. **标观测面与检验蕴含**：区分可测/未测节点；列出图蕴含的独立性或不等式约束，先看数据是否直接否证该图。
4. **试后门**：找满足后门准则（Def 3.3.1, p.79）的调整集 $Z$（若无未阻断后门，$Z=\varnothing$）。
5. **试前门**：混杂不可测，但中介 $Z$ 满足前门三条且 $P(x,z)>0$（Def 3.3.3, p.82）。
6. **试 do-演算**：按 R1–R3 在对应手术子图上机械改写（Thm 3.4.1, p.85），见 [references/cheatsheet.md](references/cheatsheet.md)。
7. **确认不可识别**：可先用 **Tian–Pearl（Thm 3.6.1, p.105，充分条件；对单变量 $X$ 识别 $P_x(v)$ 时充要）** 辅助判断；要**确认不可识别**，须用 **Shpitser–Pearl ID 算法 / hedge 准则**（§3.6）并构造两个同图、同观测分布但效应不同的反例模型。
8. **能识别 ⇒ 写估计式**：只含观测分布的表达式（调整公式 / 前门公式 / g-formula）；不可识别则给界或说明需补测什么。
9. **按五件套交付**：目标量 + 假设清单 + 识别式/界 + 有限样本与正性检查 + 敏感度与可推翻条件（见 P16）。

## 三 · 判据选择表

| 目标量 | 首选判据 | 次选 | 都不行时 |
|---|---|---|---|
| $P(y\mid do(x))$ 总效应 | 后门调整（Thm 3.3.2, p.79） | 前门调整（Thm 3.3.4, p.83） | do-演算（Thm 3.4.1）/ Tian–Pearl 充分判据（Thm 3.6.1）→ ID 算法 / hedge 完备判据（§3.6）→ 报不可识别或给界 |
| 条件动作/计划 $P(y\mid do(X{=}g(z)))$ | 条件动作恒等式（§4.2，归约到 $P(y\mid do(x),z)$，需 $Z$ 非 $X$ 后代） | 序列后门（Thm 4.4.1, §4.4） | do-演算 / G-识别 |
| 直接 / 间接效应 | 受控直接效应 CDE（Def 4.5.1, p.127；Thm 4.5.3）；NDE/NIE 与中介公式（(4.11)–(4.18), pp.131–132） | 线性系统路径系数分解（ch05） | 敏感度分析，报界或声明不可分 |
| 反事实 $P(y_x\mid e)$ | 三步法：反推 → 手术 → 前推（Thm 7.1.7） | 孪生网络（§7.1.4） | 线性闭式（§7.2.1 / 式 11.28）；否则给界 |
| 归因 PN / PS / PNS | 外生 + 单调（Thm 9.2.14, p.291） | 实验 + 观测联合 + 单调（Thm 9.2.15, p.293） | 查 Table 9.3 报界或不可识别 |
| 实际原因（个案追责） | 因果束（Def 10.3.3, p.319）/ HP 版（Def 10.4.2, p.330） | 概率化实际原因（Def 10.3.5） | **but-for 对单事件是充分条件但非必要**（先发制人/过度决定下失效），不可当定义 |
| 不依从试验 | ITT（无排除限制也可估） | 单调性下 CACE/LATE 或 IV 锐界/自然界（§8.2） | 报告区间与不依从率，不把 CACE 当 ATE |
| 数据定向（因果发现） | IC / PC + 马尔可夫等价类（ch02） | IC\* / FCI / PAG（允许隐变量） | 只报等价类，不对无向边强行定向 |
| 线性 SEM 路径系数 | 单门准则（Thm 5.3.1, pp.150–151）/ 工具变量与秩条件（§5.3） | 后门线性版（Thm 5.3.2, p.152） | 报不可识别并列出缺失约束 |

## 四 · 八条审查纪律

1. **图是假设，不是真理**：每条边（及缺边）必须有实质理由；漏画双箭头会制造虚假可识别性，且常逃过数据检验。
2. **do ≠ see**：$P(y\mid x)=P(y\mid do(x))$ 在 $X$ 与 $Y$ 间**无未阻断后门路径**（即空集满足后门准则，或 $X$ 已随机化）时成立；并非只有 $X$ 是根节点才成立，其余情形必须经识别式调整。
3. **调整集取决于目标量与图结构，不是越大越好**：估**总效应**时，默认避开 $X\to Y$ 的中介（吃掉间接效应）、会打开新路径的碰撞点、以及因果路径上或其后代的 $X$ 后代；但不可机械一刀切（如受控直接效应需干预中介，碰撞点若同步阻断新开路径或属后门祖先需逐路径核验）。
4. **可识别 ≠ 估得准**：识别是总体（无限样本）性质；落地估计还须核查正性（共同支撑）、重叠度与测量误差。
5. **反事实依赖不可单靠数据检验的机制假设**：任意两个同样拟合观测分布的模型都可能给出不同反事实（§7.2.2），必须显式声明函数形式或单调性假设。
6. **不可识别要证明，不要硬估**：手工推导失败不等于不可识别；须借 ID/hedge 判据或同分布反例模型确认不可识别，并据此给出界或补测方案。
7. **先问“对谁”**：ATE、ATT/ETT、CACE、PN/PS 面向不同人群与条件，报效应必须带目标人群与边界。
8. **区分否证与证实**：数据能检验模型蕴含的独立性与不等式从而**否证**错误图，但观测等价类内不同图共享同一分布，数据不能单独“证明”因果图正确。

## 五 · 症状 → 查阅路由

| 症状 | 病根 | 去读 |
|---|---|---|
| 控制“所有相关变量”后效应变号/放大 | 碰撞点偏差 / 过度控制 | [ch06](references/chapters/ch06-simpsons-paradox-confoundings.md)、[ch03](references/chapters/ch03-identification-do-calculus.md)、[pitfalls.md](references/pitfalls.md) |
| 想用倾向得分/匹配解决未测混杂 | PS 只降维不去混杂 | [ch11](references/chapters/ch11-reflections.md)（§11.3.5）、[ch03](references/chapters/ch03-identification-do-calculus.md) |
| 混杂测不到 | 前门 / do-演算 / IV 界 | [ch03](references/chapters/ch03-identification-do-calculus.md)、[ch08](references/chapters/ch08-bounds-noncompliance.md) |
| 拆解直接/间接效应 | CDE vs NDE/NIE、中介混杂 | [ch04](references/chapters/ch04-actions-plans-direct-effects.md)、[ch11](references/chapters/ch11-reflections.md) |
| 责任归因 / 个案反事实 | PN/PS/PNS 与实际原因 | [ch09](references/chapters/ch09-probability-of-causation.md)、[ch10](references/chapters/ch10-actual-cause.md)、[ch08](references/chapters/ch08-bounds-noncompliance.md) |
| 试验存在不依从 | ITT / CACE / 锐界与自然界 | [ch08](references/chapters/ch08-bounds-noncompliance.md) |
| Simpson 悖论：整体与分层相反 | 混杂 vs 中介 vs 碰撞点 | [ch06](references/chapters/ch06-simpsons-paradox-confoundings.md) |
| 仅凭观测数据定向 | 等价类 / IC / IC\* | [ch02](references/chapters/ch02-inferred-causation.md) |
| 线性 SEM 系数能否作因果解释 | 单门准则 / 外生性 / 等价模型 | [ch05](references/chapters/ch05-structural-models-sem.md)、[ch11](references/chapters/ch11-reflections.md) |
| 预测模型 AUC 高但一干预就失效 | 阶梯混淆：关联 ≠ 干预 | [ch01](references/chapters/ch01-graphs-and-causal-models.md)、[ch07](references/chapters/ch07-counterfactuals.md) |

## 六 · 章节与边界

- 章节笔记位于 `references/chapters/`：`ch01` 图与因果模型、`ch02` 因果发现、`ch03` 识别与 do-演算、`ch04` 计划与直接效应、`ch05` 线性 SEM、`ch06` Simpson 悖论与混杂、`ch07` 结构反事实、`ch08` 不依从与界、`ch09` 归因概率、`ch10` 实际原因（含尾声）、`ch11` 读者问答补丁。
- **适用边界**：本技能覆盖 Pearl 结构因果模型下的**问题形式化、可识别性推导、界与结论审查**；不替代现代有限样本估计与准实验设计手册（如 DiD、RDD、合成控制、Double ML / TMLE），除非用于审查它们背后的 DAG 与识别假设。现实中的部分依从、多版本处理、个体间干扰（溢出）超出完美干预假设，须显式建模。
