# 05 · Micro-Level Shadows, Unobserved Blanks & Falsification Conditions

> *Part 5 (Epilogue & Verification Checklist) of LLM Political Economy · [中文版](../zh/05_micro_bridge_and_falsification.md) · Prev: [04 · Institutional Risk & The Porous-Wall Paradox](04_porous_wall_paradox.md) · [Overview](../../README.md)*

![Macro Industry Beta Mapped to Micro Fingerprints and Contamination Taxonomy](../../figures/fig5_macro_to_micro_bridge.png)

---

### 1. Projecting Macro Industry Beta onto the Microscope: Cross-Referencing `llm-osteology`

Chapters 1–4 stayed at macro altitude: threat intelligence, ~$500M in legitimate cross-border data sales, 151M-exchange proxy pools, crowdwork and judge perplexity bias, DOJ smuggling prosecutions, and porous-wall adverse selection.

A natural empirical check follows: **when you put actual released frontier models under a microscope, what shadows does this macro industry beta cast—and where does single-model stylometry break down?**

Here we cross-reference our sister empirical repository, [**`llm-osteology`**](https://github.com/starfield17/llm-osteology), which strips away topic words and surface rhetoric to photograph 16–18 frontier models through frozen outside-family 4B reference models (`google/gemma-4-E4B`, etc.) across 4,800 controlled bilingual four-genre passages and 2,699 Kaggle blind passages. Putting both projects on the same table illuminates four striking empirical patterns—and exposes why single-model style fails in **both** directions as a standalone distillation detector:

| Micro Observation (`llm-osteology`) | Macro Supply-Chain Correlate (`llm-political-economy`) | Attribution Lesson |
| :--- | :--- | :--- |
| **`glm-5.3` hugs the Claude cluster:** `43%–52%` of GLM passages route to Claude in Study 1; in Study 2 English L42, Claude remains its nearest non-self neighbor (`0.7186`), holding across both EN and ZH. | Anthropic's Sep 2026 report (pp. 150–151) documents Zhipu (`GTG-16006`, `>3.4M` exchanges) using Claude across cleaning, judging, scoring, filtering, task-writing, and testing ahead of **`GLM-5.3`** `[T1]`. | **Full-pipeline teacher grading/cleaning** leaves deep cross-lingual echoes even in neutral prose—yet stylometry alone still cannot partition illicit extraction from shared rubrics and automated judges. |
| **`deepseek-v4.1-flash` sits far from Claude in neutral prose:** `1.431` cosine distance at Study 2 EN L42, alongside a steep EN→ZH cross-lingual retention drop (`21.0%`). | Anthropic (pp. 149–150) documents DeepSeek (`GTG-16001`, `>12.1M` exchanges) selectively tagging and relaying traffic entering through **coding harnesses** (`Claude Code`, `Claude Agent SDK`, `OpenCode`) `[T1]`. | **Fatal false negative:** when extraction is domain-isolated inside coding/agent harnesses—or scrubbed during post-training—neutral-prose probes read "distant." **Looking different never proves zero distillation.** |
| **`qwen4-max`'s bilingual fracture:** while 14 peers lock together across English and Chinese (Mantel `r = +0.8452`), `qwen4-max`'s neighborhood correlation collapses to **`r = +0.094`**—clustering near GLM/Haiku in English while staying anchored in Qwen in Chinese. | Dual-track supply chains cast a dual-track shadow: deep domestic Chinese corpora, Alibaba's own `晓天睿士` expert platform, and NDA bases on the ZH side, versus Western English RL environments (*ChinaTalk* reports Mercor SWE RL-env sales to Alibaba) and Alibaba's `>151M` Opus agentic/SWE extraction pool on the EN side `[T1]/[T2]`. | **Cross-lingual geometric fracture acts as a supply-chain thermometer:** divergent EN vs. ZH neighborhoods point directly to asymmetric post-training recipes across languages. |
| **The Study 1 "Gemini Island":** `97.5%` within-family retention, with only `0.29%–0.57%` bleed from GPT/Kimi/Qwen into Gemini. | Across 2024–2026, commercial proxy pools, crowdworker shortcuts, and `LLM-as-a-Judge` pipelines overwhelmingly defaulted to **GPT and Claude**; Google GTIG first disclosed `>100k`-prompt commercial distillation against Gemini only in Feb 2026. | **A clean, falsifiable 2027 prediction:** as late-2026 Anthropic/OpenAI lockouts push gray-market traffic toward Gemini 4, rerunning bilingual osteology in 2027 will test directly whether the Gemini Island's walls begin to erode. |

In one sentence: **`llm-osteology` proves why single-model stylometry fails as both a conviction tool (false positives from legal RL envs, judge perplexity bias, and crowdwork shortcuts) and an acquittal tool (false negatives from domain isolation and style scrubbing), while `llm-political-economy` maps the multi-hundred-million-dollar industrial plumbing running underneath.**

---

### 2. Three-Category Contamination Taxonomy

Any serious technical, financial, or policy discussion that lumps every cross-model overlap under the single slur *"stolen distillation"* talks past reality. We separate distributional convergence into three distinct operational categories:

| Category | Operational Definition | What Public Evidence Establishes |
| :--- | :--- | :--- |
| **1. Intentional Distillation** | Active, systematic harvesting and ingestion of a teacher model's outputs or reasoning traces to transfer capability (whether authorized or contract-violating is a separate legal question). | First-party telemetry (Anthropic, OpenAI, GTIG), `AA26-251A`, and SEC Form 424B4 (`5%–7%`) establish coordinated extraction at high confidence; tying harvested exchanges to exact checkpoint ingestion and capability lift still requires internal manifests and ablations. |
| **2. Undisclosed Model-Assisted Labeling** | Workers or subcontractors covertly use frontier models to draft or rewrite outputs sold to buyers as purely human-authored or human-reviewed. | EPFL's controlled MTurk audit (`33%–46%`), worker interviews, Scale/Remotasks anti-spam files, and verified-account resale rings establish recurring prevalence on both sides of the Pacific; exact penetration in accepted production corpora remains unknown. |
| **3. Incidental Distributional Mixing** | Statistical convergence arising without intent to clone a specific teacher—driven by authorized human–AI collaboration, `LLM-as-a-Judge` perplexity selection, shared oligopolistic vendors, and reusable RL environments. | Wataoka et al. and Panickssery et al. confirm systematic judge self-preference and perplexity bias; the `$14.35B` Meta–Scale deal and `~$500M/yr` cross-border vendor trade confirm deep upstream overlap. |

---

### 3. Unobserved Blanks Ledger (What Public Data Still Cannot Tell Us)

Consistent with our [Master Evidence Ledger](../EVIDENCE_LEDGER.md), **nine critical quantities remain unobserved** across all public records through **8 December 2026**. Any commentary claiming precision on these denominators is extrapolating beyond public evidence:

| Unobserved Quantity | Primary Evidence Required to Establish It |
| :--- | :--- |
| **1. Per-lab cross-channel budget allocation** (in-house experts vs. domestic vendors vs. US vendors vs. gray-market APIs) | Comparable purchase orders, internal labor accounting, and audited vendor invoices |
| **2. Per-checkpoint ingestion share & capability lift** | Item-level training manifests, provenance hashes, teacher metadata, and controlled ablations |
| **3. Mainland pure-play vendors' frontier-LLM net revenue & end-to-end margin cascade** | Activity-based accounting linking client billing, prime contractor, subcontractors, and final worker payout on identical accepted items |
| **4. Standardized domestic piece rates for long-CoT & elite English prose** | Settled unit prices tied to rubric difficulty and QA rejection rates |
| **5. True undisclosed AI-assistance rate in accepted Eastern & Western production corpora** | Blind provenance audits over representative accepted training queues |
| **6. Full global API-relay market denominator & cross-case account overlap** | Privacy-preserving cross-provider telemetry linking proxy routing and payment rails |
| **7. Geographic & violation-type breakdown of Anthropic's `5%–7%` policy/terms-violating revenue** | Country-level and violation-category billing disaggregation with explicit allocation rules |
| **8. True share of diverted, leased, and domestic compute in frontier training & its marginal elasticity into RL-env spending** | Verifiable cluster inventories, workload logs, and matched procurement records |
| **9. Buyer mix and pure RL-environment share of US-to-China vendor sales** | Invoice-level vendor and buyer disclosures separating RL environments from general data sales |

---

### 4. Falsification Conditions: What New Evidence Would Overturn This Monograph

A structural analysis becomes dogma the moment it cannot name what would prove it wrong. Four explicit falsification triggers govern this work—if strong primary evidence meets any of them, the corresponding thesis must be revised openly:

1. **Overturning high evidentiary weight on frontier threat intelligence:** If independent third-party audits, litigation discovery, or internal records demonstrate systematic fabrication in Anthropic's September 2026 attribution pools, SEC Form 424B4's `5%–7%` disclosure, or OpenAI's *Cyber Special Operations* OSINT chain—or show widespread misclassification of ordinary commercial routers as targeted lab distillation—Chapter 1's evidentiary calibration must be marked down sharply.
2. **Overturning the porous-wall adverse-selection thesis:** If 2027 follow-up evidence (one year after BIS `15 CFR § 744.24` and Anthropic's 12 November 2026 three-tier formalization) shows that blanket territorial/ownership bans and remote-access rules **materially suppressed** industrial proxy extraction and offshore frontier training—rather than merely rerouting traffic to Gemini or unmonitored nodes—without expanding shadow-API markets, Chapter 4's core critique must be rewritten.
3. **Overturning legitimate upstream overlap as a major convergence driver:** If controlled open-weight Base × Teacher ablations (outlined in `llm-osteology`'s Study 3A roadmap) show that sharing expert task suites and RL environments barely moves hidden-layer or stylistic geometry unless token-level teacher outputs are ingested directly, Chapter 2's weighting of Conduit 1 must be scaled down.
4. **Direct empirical test of the 2027 Gemini Island prediction:** If commercial proxy pools and crowdworkers pivot heavily toward Gemini 4 in late 2026–2027, yet a 2027 neutral-judge bilingual rerun still finds Gemini maintaining `>95%` island retention with `<1%` cross-island bleed, then the Gemini Island is driven primarily by pretraining, architecture, or tokenizer differences rather than supply-chain routing skew.

---

> **Closing Note:** A technological frontier is never a clean red-and-blue line drawn on a map. Under steep capability gradients and asymmetric institutional friction, it behaves like a **porous membrane**. Tracing where the fluid actually passes, who collects the arbitrage rent, and who pays the collateral price is harder than cheering from either side of the wall—and far more useful.
