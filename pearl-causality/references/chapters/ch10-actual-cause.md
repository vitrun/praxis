# Pearl《Causality》(2nd ed.) · 第 10 章 + 尾声

## 第 10 章 · 实际原因（The Actual Cause）

> 原书 pp.309–330（PDF pp.331–352）· 单事件因果：but-for 在两处失效，改用 sustenance / 因果束判"这一次是不是它"

### 1. 这一章解决什么问题

给定已发生的场景，判"$X=x$ 是否 $Y=y$ 的实际原因"（法律的 cause in fact）。问的不是"$X$ 是否提高 $Y$ 的概率"（ch09 的 PN/PS），而是"这一次是不是它"。必要性不够：两把火都能烧房，只有先到的算；行刑队两人同射都算原因却都不必要。充分性也不够：下毒与打穿水壶都足以致死，只有后者算。故须兼用必要、充分，并看中介过程。

### 2. 核心形式化

| 名称（英文） | 陈述 | 条件 / 备注 | 页 |
|---|---|---|---|
| PN / PS（Definition 9.2.1/9.2.2） | PN：$Y_{x'}(u)=y'$ 而 $X(u)=x,Y(u)=y$；PS：在 $X(u')=x',Y(u')=y'$ 的世界里 $Y_x(u')=y$ | PS 须到"$x,y$ 都缺席"的世界做实验 ⇒ 与 $u$ 的证据无关 | p.316 |
| 持续（Definition 10.2.1，sustenance，(10.5)） | (i) $X(u)=x$；(ii) $Y(u)=y$；(iii) 一切 $w$：$Y_{xw}(u)=y$；(iv) 某 $x'\neq x$ 与某 $w'$：$Y_{x'w'}(u)=y'\neq y$ | (iii) $x$ 单独足以维持 $y$；(iv) 换掉 $x$ 至少一个 $w'$ 使其失效；合起来 = 某设定下既必要又充分 | p.317 |
| 因果束（Definition 10.3.1，causal beam） | 在 $U=u$ 上把 $f_i(pa_i,u)$ 投影为 $f_i^u(s)$：$pa_i$ 分持续集 $S$ 与 $\bar S$，取 $W\subseteq\bar S$ 令 $f_i$ 对 $s$ 敏感，$f_i^u(s)=f_i(s,\bar S_w(u),u)$ | $\bar S$ 不得与其他变量的持续集相交 | pp.318–319 |
| 自然束（Definition 10.3.2） | 上式取 $W=\varnothing$ | 全冻结在实际值，不引入反实际设定 | p.319 |
| 实际原因（Definition 10.3.3） | 存在自然束 $M_u$：(10.8) $Y_x=y$，(10.9) 某 $x'\neq x$ 使 $Y_{x'}\neq y$ | (10.8) 即 $Y_x(u)=y$，由 $X(u)=x,Y(u)=y$ 蕴含；(10.9) 才是否决权 | p.319 |
| 贡献原因（Definition 10.3.4，contributory） | 有束满足 (10.8)(10.9)，但无自然束满足 | 必须动到反实际设定 | p.319 |
| 实际原因的概率（Definition 10.3.5，(10.11)） | $P(\mathrm{caused}(x,y\mid e))=P(U_x\cap U_e)/P(U_e)$ | $U_x$ 为判定成立的状态集；逐 $u$ 判后按 $P(u\mid e)$ 加权 | p.320 |
| 实际因果（Definition 10.4.2，Halpern–Pearl 2005） | AC1 $X(u)=x,Y(u)=y$；AC2 有划分 $(Z,W)$、$X\subseteq Z$ 与 $x',w'$：(a) $Y_{x'w'}\neq y$，(b) $X$ 复位后，即使 $w'$ 下、即使 $Z$ 部分按 $z^*$ 复位仍 $Y=y$；AC3 原因集合 $X$ 最小（无真子集满足 AC1–AC2） | 修订处：放宽 contingency 集，只要求 $Y$ 不变，不要求中间机制不变 | p.330 |

### 3. 关键推导骨架

1. **(iii) 为何要配 (10.9)**：(iii) 只保证局部敏感，排除不了另有 $s''$ 也使 $f_i^u(s'')=V_i(u)$，故 (10.8) 不保证"既必要又充分"，须 (10.9) 钉住（p.320）。
2. **$W$ 的纪律**：若让 $X$ 自身进 contingency 集（$W=\{X\},w'=0$），沙漠旅行者的 $p$ 会被判成原因，与本场景相反；beam 就是把 $W$ 限成最小破坏（pp.317–318）。
3. **过度决定只到 contributory**：$E=A_1\vee A_2$ 固定任一为真则 $E$ 对另一成平凡函数 ⇒ 无自然束；取 $W=\{A_2\}$ 置假后 $E$ 才敏感（pp.320–321）。
4. **先发制人靠剔除/保留**：$(x^*,t^*)$ 处南邻父取 $g$、不属任何极小持续集，剔除 ⇒ 依赖 A；$(x^*,t^*+1)$ 处中间父取 $b$、单独足以维持"已烧毁"，必须留 ⇒ 与 B 无关（pp.326–327）。

### 4. 怎么用

1. 写机制，把实际情形落成 $U=u$；写不出 $f_i$ 就只能停在 PN/PS。先算 $Y_x(u)$ 与 $Y_{x'}(u)$ 试 but-for，只在无第二因时可用。
2. 造自然束（按 $u$ 投影掉平凡的父）：$Y_x=y$ 且 $Y_{x'}\neq y$ ⇒ actual cause。
3. 投影成平凡函数时造因果束：把冗余父设成反实际值再测 (10.9)；过 ⇒ contributory cause，不过 ⇒ 不是原因。
4. 要概率则遍 $U$ 后按 (10.11) 加权；证据收缩 $U_e$（"无氰化物"排除 $u=0$，$P=100\%$）。
5. 效应为集合：(10.8) 对每个 $Y_i$ 成立、(10.9) 改为 $Y_x\Rightarrow\neg E$；$X$ 为集合还要求极小性（p.320）。

### 5. 边界与失效条件

- **$W$ 无唯一选法**，书中明写"should be made with caution"（p.317）；这是 10.4 修订的动因。
- **增益只在多层模型**：单机制内任何等价布尔写法给同一判定（p.320）。
- **时间先发制人超出静态模型**：静态写"任一火足以烧毁"会把 B 也判成 contributory；Hall 的抑制反馈写法违反唯一解假设（pp.325–326）。
- **sustenance 不替代 production**：火柴—氧气两者都过 sustenance，氧仍是坏解释，因它在"没划火柴"的 $u'$ 里生不出火；何时用哪面归给"解释的语用目标"，留作 future investigation（pp.327–328）。
- **(10.11) 只加权**：$P(u)$ 是外生先验；修订版还须排除"不合理 contingency"（Halpern 2008 的 normality，p.330）。

### 6. 原书例子

- **两开关（Figure 10.1，p.311）**：开关 1 接通即断开开关 2；都开时直觉判 1 为原因而它并不必要，PN/PS 看不见这不对称。
- **沙漠旅行者（Example 10.1.1，p.312）**：$c=px',\;d=x,\;y=c\vee d$ ⇒ $y=x\vee px'\equiv x\vee p$；逻辑等价、结构不等价。
- **行刑队（Figure 9.1，p.313）**：各 $PS=1,PN=0$，两人皆 contributory；quasi-dependence 只是直觉，beam 是其形式化。
- **两种布尔式（p.321；(10.12)(10.13) pp.321–322）**：$xz\vee rh\vee t$ 全真时 $x$ 仅 contributory（需 $W=\{r',t'\}$），$R=T=\text{false}$ 时是 actual cause；$xz'\vee x'z\vee xh'$ 全真时 $\bar S$ 空，$x$ 与 $H$ 都是 actual cause。同图不同 $u$，判定不同。
- **两把火（pp.325–327）**：只认先到的 A；"加速"不能当定义原则（两火都没改变"房主次日没吃成早饭"）。
- **投票机（Example 10.4.1，p.329）**：加 $M=V_1+V_2$ 后 $V_2$ 不能标 inactive，旧 beam 失效 ⇒ 须放宽 contingency 集。

### 7. 常见误读

1. **"实际原因 = 反事实依赖"**：先发与过度决定两侧都是反例；作者主张 sustenance "should replace the 'but for' test"（p.327）。
2. **"PS 高即原因"**：PS 不看场景，沙漠旅行者里 $p$ 的 PS 也高（p.316）。
3. **"INUS 够用"**：$D=A\vee B$ 代入 $A=C$ 得 $D=C\vee B$，$A$ 消失（p.315）。
4. **"$W$ 取大更保险"**：反了，过大的 $W$ 把非原因变成原因（pp.317–318）。

## 尾声 · 因果的艺术与科学（The Art and Science of Cause and Effect）

> 原书 pp.401–428（PDF pp.423–450）· 1996 年 UCLA 公开讲座：因果为何被逐出科学、凭什么样的语言可以请回来

### 1. 这一部分解决什么问题

物理学家与统计学家天天在用的词，为什么在两者的形式语言里都找不到位置？讲座谈三件事：各学科卡在哪里（历史诊断）、什么样的表述能消掉这些困难（图 + 方程 + 干预即手术）、这套表述能做什么（随机实验、政策分析、吸烟—癌症、Simpson 悖论）。

### 2. 主张与理由

**(a) 诊断：因果被逐出，原因是语言里没有它，不是它难测。** 伽利略两条箴言（描述先于解释、描述用方程）使"为什么"退居其次（p.404）→ 休谟把因果降为恒常连接加心理习惯，"鸡叫"与"日出"遂无法排除（p.406）→ 罗素 1913："in advanced sciences, the word 'cause' never occurs"，因果律"like the monarchy, is surviving … only because it is erroneously supposed to do no harm"（p.407）→ 皮尔逊 1911 称因果为"fetish"、以列联表替代（pp.410–411）→ 统计学只剩随机实验一条合法路径（p.411）。判决句："the word cause is not in the vocabulary of probability theory"，"mud does not cause rain" 根本写不出（p.412）；没有表达概念的语言，就长不出围绕它的科学活动（p.413）。他否掉"因果比相关难测"这条解释，斥为"too simplistic"（pp.412–413）。

**(b) 解法三条**（p.414）：因果 = 干预下行为的摘要；方程加图作语言；干预 = 对方程的手术。立足点是"代数等价 ≠ 图等价"：$Y=2X,\;Z=Y+1$ 与 $X=Y/2,\;Y=Z-1$ 等价，但置 $Y=0$ 时前者删 $Y=2X$ 得 $Z=1$，后者删 $Y=Z-1$ 得 $X=0$ 而 $Z$ 不受约束；化成 $2X-2Y+Z-1=0$ 后手术无从下手（pp.416–417）。定义随之落地（原话）："$Y$ is a cause of $Z$ if we can change $Z$ by manipulating $Y$, namely, if after surgically removing the equation for $Y$, the solution for $Z$ will depend on the new value we substitute for $Y$"（p.417）。

**(c) "没有模型就没有因果"（此标签是概括，非原话）**：1) 方程对称，$f=ma$ 可写成任意等价形式，"力引起加速度"而非反之，这个不对称不在方程里（p.408）；2) 谈方向须先划界，一块标 in、其余作 boundary conditions——"If you wish to include the entire universe in the model, causality disappears because interventions disappear — the manipulator and the manipulated lose their distinction"（p.420）；3) 划界决定方向：Descartes 手—眼图取"物体"为焦点则手运动改变光线角度，取"脑"为焦点则光线引起手运动（p.420）。⇒ 方向来自 circumscription 与内生/外生之分，不来自数据；"删哪条方程"只存在于图里，无图则手术在数学上无意义（p.417）。准确版：无模型则无法定义干预，故无法定义方向——不是"无模型则无相关性"。

**(d) 工具**：do 演算三规则（标准形式，p.423）——Rule 1 忽略观测 $P(y\mid do(x),z,w)=P(y\mid do(x),w)$，若 $G_{\bar X}$ 中 $Y\perp Z\mid X,W$；Rule 2 动作/观测互换（条件为 $G_{\bar X\underline Z}$ 中的同一独立）；Rule 3 忽略动作（条件为 $G_{\bar X\bar Z(W)}$）。类比：已有"看的代数"（$P(\text{rain}\mid\text{wet})$ 可算），缺"做的代数"（$P(\text{rain}\mid do(\text{wet}))=P(\text{rain})$ 无规则可推）（pp.421–424）。两例：吸烟—癌症（两模型分别断言 $P(c\mid do(s))=P(c\mid s)$ 与 $=P(c)$，合并后不可算，补测焦油 $T$ 后可算，靠 Rule 2/3 消 $do$，pp.423–425）；调整问题（不含 $X$ 后代 → 删非祖先 → 删 $X$ 发出弧 → 连共子父 → 去箭头 → 看 $X,Y$ 是否断开，pp.426–427）。

**(e) 机器学习"只做曲线拟合"的批评：本讲里没有这句话。** 全篇检索无 curve fitting、machine learning 字样。最接近的三处原话：(i) 经济学家"allowed algorithmic convenience to suppress the diagrammatic representation, together with its benefits"（p.415）；(ii) "Such predictions cannot be made on the basis of algebraic or correlational analysis"（p.415）；(iii) 对"只描述正常条件的对称方程"的批评——拟合得了正常情形，答不了手术后的情形（pp.416–417）。把 ML 概括为 curve fitting 是本书其他处的措辞，本讲不据此立论；本讲批的是"只做关联/只做方程拟合"的方法论。

### 3. 边界与失效

- **自我定位**：这是"a sort of pocket calculator, an abacus"，"does not solve all the problems of causality"（p.427）；图是给定的（"Given: causal graph"，p.426），图怎么来只说"makes the first riddle less formidable"，未给算法（p.414）。
- **推导依赖未获共识的假设**：吸烟例自认模型过于简化，并明说这不解争论（p.425）。
- **两级而非三级**：讲稿只给 seeing / doing 两级对照；association / intervention / counterfactual 的三级分层是本书导论口径（见 ch01 §1，p.38），不能当作本讲原话；讲稿也不用"因果革命"旗号，其论证形式是"被逐出 → 因语言缺失 → 补语言 → 问题可算"。
- **史学上属修辞性叙述**：把回避主要归因于语言缺失是他为立论作的选择，他先列出又否掉了"因果更难测"这条竞争解释（pp.412–413）。
