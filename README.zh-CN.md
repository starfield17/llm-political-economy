# LLM Political Economy · 大模型政治经济学

**多孔前沿：2026 前沿 AI 的供应链、算力套利与制度边界**

> [English README](README.md) · [一手证据总账（EN）](docs/EVIDENCE_LEDGER.md) · 姊妹实证仓库：[`llm-osteology`](https://github.com/starfield17/llm-osteology)  
> 证据截止日期：**2026 年 12 月 8 日** · 完整双语专著 PDF：[English PDF](paper/llm_political_economy_en.pdf) · [简体中文 PDF](paper/llm_political_economy_zh.pdf)

---

### 30 秒 TL;DR

- **行业 Beta，而非单模型捉贼**：2026 年前沿模型的趋同，是合法 `~US$5 亿/年` 美系专家数据与 RL 环境贸易、灰色亿级 API 代理号池（Anthropic 9 月披露七家实验室四类模式）、中美对称的众包作弊 + `LLM-as-a-Judge` 困惑度筛选均衡、以及 GPU 走私中间商网络共同织出的宏观流体。
- **威胁情报 ≠ 产品公关（但必须严守分类红线）**：OpenAI *Cyber Special Operations*（如实披露 `<0.3%` 自然触达率与外部 OSINT 核验）+ Anthropic SEC Form 424B4（`5%–7%` 违规客户营收占比）+ `AA26-251A` 证明安全团队遥测值得高权重采信；同时必须像 Google GTIG 一样，把“商业实验室追赶”与“国家执法/情报行动”严格分开。
- **算力与数据的结构同构**：DOJ 四大 GPU 走私起诉案（`≥$1.6 亿`、`>$3 亿`、`~$25 亿 / ≥$5.1 亿`）、Supermicro 内部拉黑仍遭绕过、新加坡 MHA 对黄乐严厉警告与永久禁入、Nvidia 11 月 12–23 日 11 天治理震荡及 BIS `15 CFR § 744.24` 远程访问新规，共同说明在十亿美元级租金梯度与跨司法缝隙下，硬件与 API 中间商长着同一副骨架，且算力稀缺会倒逼需求转向外部 CoT 与 RL 环境。
- **多孔高墙的逆向筛选悖论**：以制度纠错为尺子，Anthropic 防范威权监控与执法骚扰的大方向站得住脚；但按地域、国籍与 `>50%` 股权一刀切封禁正在产生倒挂——**资本充足的大玩家照样靠代理池、东南亚租赁与合法美系供应商绕过，最先挨打并被逼进 `45.83%` 假模型率影子 API 的，反而是守规矩的普通开发者与独立研究者。**
- **微观对照与可证伪红线**：反向对接姊妹仓库 [`llm-osteology`](https://github.com/starfield17/llm-osteology)（`glm-5.3` ↔ Claude、`deepseek-v4.1-flash` 编程脚手架假阴性、`qwen4-max` 双语撕裂 `r = +0.094` + 2027 年 Gemini 孤岛检验），严格拆开已核证事实、结构推断、价值前提、9 项未观测空白与 4 条推翻条件。

![多孔高墙的逆向筛选机制与精准治理对照](figures/fig4_porous_wall_paradox.png)

---

### 为什么要写这本小书

买宽基指数的人，不需要去查成分股每一家下游工厂的出库单；他真正要看清的，是资金往哪儿流、产能瓶颈卡在哪儿、制度边界又把套利压进了哪条缝隙。这份仓库把视线从“单模型文风捉贼”抬高到 **2024–2026 年前沿 AI 的算力、数据、API 与制度账本**：不写情绪化的阵营宣判，也不接受“国情特殊所以免检”或“身份连坐理所当然”的懒惰叙事。每一条关键数字均标注 `[T1]` / `[T2]` / `[T3]` 证据等级，并完整保留了未观测空白与反证清单。

---

### 阅读路线（五篇正文 + 证据总账）

| 篇章 | 核心议题 | 中文 | English |
| :--- | :--- | :--- | :--- |
| **01** | **怎么读懂威胁情报**：OpenAI *Cyber Special Operations* 取证标尺、Anthropic 154 页报告、SEC 424B4 与分类红线 | [01 · 威胁情报的认识论校准](docs/zh/01_threat_intel_calibration.md) | [01 · Calibrating Threat Intelligence](docs/en/01_threat_intel_calibration.md) |
| **02** | **四条纠缠的数据管道**：~5 亿美元合法美系采购、七家实验室四类 API 运作光谱、影子 API 审计与中美对称的众包/裁判均衡 | [02 · 四条纠缠的数据管道](docs/zh/02_four_data_conduits.md) | [02 · Four Interlocking Data Conduits](docs/en/02_four_data_conduits.md) |
| **03** | **算力走私与数据套利的结构同构**：DOJ 四大起诉案、BIS `15 CFR § 744.24` 远程访问新规与稀缺传导机制 | [03 · 算力与数据的结构同构](docs/zh/03_compute_data_isomorphism.md) | [03 · Compute–Data Structural Isomorphism](docs/en/03_compute_data_isomorphism.md) |
| **04** | **多孔高墙的悖论**：为什么 Anthropic 对威权风险的大方向有理，但按地域/股权一刀切的手段正在制造逆向筛选 | [04 · 制度风险与多孔高墙的悖论](docs/zh/04_porous_wall_paradox.md) | [04 · Institutional Risk & The Porous-Wall Paradox](docs/en/04_porous_wall_paradox.md) |
| **05** | **落在微观指纹上的残影与反证账册**：反向对照 [`llm-osteology`](https://github.com/starfield17/llm-osteology) 的实测现象、三类污染分类法、未观测空白与推翻条件 | [05 · 微观残影、空白账册与反证条件](docs/zh/05_micro_bridge_and_falsification.md) | [05 · Micro-Level Shadows, Blanks & Falsification](docs/en/05_micro_bridge_and_falsification.md) |
| **账册** | **61 条一手/二手核验来源总表**（`[A1]`–`[W12]` + `[G1]` + `[J13]`–`[J15]`） | — | [Master Evidence Ledger](docs/EVIDENCE_LEDGER.md) |

> **番外随笔（Opinion · 非实证账本，不编入主专著 PDF）**：主线之外对 2026 前沿 AI 舆论场典型话语部落的个人病理观察，见 [番外 · 反实证部落：AI 舆论场里的赛博工业党与西方 Tankie](docs/essays/ai_discourse_tribes.zh-CN.md)。

---

### 核心定量坐标速览

| 维度 | 已核实核心数字 | 证据等级 | 对应篇章 |
| :--- | :--- | :---: | :--- |
| **Anthropic 9 月报告（154 页）** | 7 家中国实验室工业级抽取：阿里 `>1.51 亿`、月之暗面 `>2,300 万`、DeepSeek `>1,210 万`、智谱 `>340 万`、小米 `>40 万`（另两家未量化；共享号池存在重叠） | `[T1]` | 第 01、02 篇 |
| **SEC Form 424B4 招股书（第 151 页）** | 截至 2026 年 9 月 30 日九个月总营收中，约 **5%–7%** 来自事后查明违反使用政策或商业条款的客户 | `[T1]` | 第 01、04 篇 |
| **OpenAI *Cyber Special Operations*** | 省内宣称 `300` 名操作员、`>100` 种战术、`>300` 个海外平台；欧美 `>50,000` 条帖文中仅 `<150` 条（`<0.3%`）超 300 次互动；本地用 `DeepSeek-R1`/`Qwen2.5`，润色仍回流 ChatGPT | `[T1]` | 第 01、04 篇 |
| **合法美系对华训练数据贸易** | 至少 `9` 家美国数据商对华年售约 **US$5 亿**（含专家推理、代码、评测与 RL 环境全品类，RL 单项占比未披露） | `[T2]/[T3]` | 第 02、04 篇 |
| **影子 API 与中转路由受控审计** | CISPA：`11/24`（**45.83%**）端点未通过模型指纹校验；UCSB/UCSD：`428` 个路由中 **4.0%** 盗用凭证、**2.1%** 注入恶意代码 | `[T1]` | 第 02、04 篇 |
| **LLM-as-a-Judge 困惑度自偏好** | Wataoka 等（33,000 条 Arena 对话）：GPT-4 裁判等机会偏差 **0.520**（人类偏好 GPT-4 时召回 `94.5%`，偏好对手时仅 `42.5%`） | `[T1]` | 第 02 篇 |
| **国内上市数据商财报剪刀差** | 海天瑞声 FY25 营收 `+59%` 至 `3.77 亿`、毛利率骤降 `18.38 pp` 至 `48.08%`、经营现金流仅 `177 万`；数据堂重述净利 `5,735 万`、26H1 毛利率 `54.12%`、现金流 `5,614 万` | `[T1]` | 第 02 篇 |
| **DOJ 算力执法、Megaspeed 震荡与 BIS 新规** | 四案：`400` A100（Janford）、`≥$1.6 亿`（Gatekeeper 认罪）、`>$3 亿`（Earthmade）、`~$25 亿/$5.1 亿`（Supermicro/Megaspeed 12 月替代起诉）；新加坡 MHA 对黄乐严厉警告并永久禁入（2026/02/26）；Nvidia CEO 11/12 卸任与 11/23 复职；BIS `91 FR 74970`（五国 + `12M TPP`） | `[T1]` | 第 03、04 篇 |

---

### 证据分级约定

- **`[T1]` 一手材料与受控研究**：SEC / 上交所 / 新三板法定披露、美国联邦公报规则、司法部（DOJ）起诉与认罪记录、政府安全公告、平台一手威胁情报、官方招聘挂牌价及受控学术审计。`[T1]` 标示的是来源类型而非免检真理：起诉书在判决前属指控，厂商报告基于第一方遥测，受控研究受其样本框架约束。
- **`[T2]` 调查与财经报道**：基于原始文件、公司记录或多方交叉访谈的严肃报道（*Reuters*、*FT*、*Bloomberg*、*Forbes*、*ChinaTalk*、*The Information*、*Business Insider*、*36Kr* 等）。
- **`[T3]` 行业估算与个案线索**：市场参与者口径、未经成交账本核实的报价指南与单一转包个案，只用来框定经济量级，绝不当作全行业均值。

### 复现图表与双语 PDF

```bash
# 使用冻结的一手核验数据重绘全部 5 张图版
python scripts/plot_figures.py

# 使用 XeLaTeX + biber 一键编译中英文两本专著 PDF
make -C paper all
```
