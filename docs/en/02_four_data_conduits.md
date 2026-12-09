# 02 · Four Interlocking Data Conduits: How Commercial Gravity Crosses Borders

> *Part 2 of LLM Political Economy · [中文版](../zh/02_four_data_conduits.md) · Prev: [01 · Calibrating Threat Intelligence](01_threat_intel_calibration.md) · Next: [03 · Compute–Data Structural Isomorphism](03_compute_data_isomorphism.md)*

![Data Supply-Chain Financial Divergence, Global Expert Pay, and Controlled Audits](../../figures/fig2_data_supply_economics.png)

---

### 1. Why "Did They Steal It?" Asks the Question at the Wrong Altitude

The most naive mental model of 2026 AI post-training pictures two hermetically sealed reservoirs separated by a national border: pristine Western human data on one side, clandestine midnight siphoning on the other.

Open the audited corporate filings, investigative procurement records, platform telemetry, and controlled academic studies from 2024–2026 and that cartoon collapses. Cross-model convergence is not a binary theft switch—it is the joint output of **four interlocking conduits spanning fully legal contracts, gray-market API relays, stratified mainland labeling chains, and globally symmetric crowdwork and LLM-judge incentives.**

---

### 2. Conduit 1: Fully Legal Cross-Border "Piggybacking" (~US$500M/yr in US Data & RL Environments)

The easiest conduit to miss in distillation debates is the one invoiced in broad daylight.

By 2025–2026, the decisive post-training bottleneck had shifted away from cheap commodity Q&A toward two scarce assets: **domain-expert reasoning traces** (software engineering, medicine, finance, STEM PhDs) and **runnable, automatically verifiable reinforcement-learning environments (RL environments)**. Inside the US frontier ecosystem, supply is heavily oligopolized: following Meta's **US$14.35 billion** June 2025 investment in Scale AI (verified via Wilson Sonsini's transaction notice, valuing Scale above $29B) `[T1]`, *Reuters* reported Google accelerating its shift away from Scale toward **Surge AI** and **Mercor** `[T2]`, while *The Information* documented major US labs overlapping across the same core vendors `[T2]`.

That same oligopolistic supplier base also runs a booming, legal cross-border trade. Reporting by *Forbes* (5 August 2026) and synthesis by *ChinaTalk* (*"Piggybacking to the Frontier"*, 11 November 2026) place annual training-data sales from at least **nine US-based data vendors**—including Mercor, Surge AI, Turing, AfterQuery, and Invisible, with varying substantiation—to Chinese AI labs (Alibaba, Tencent, ByteDance, Moonshot, Zhipu, among others) at roughly **US$500 million per year** `[T2]/[T3]`.

Two scope caveats keep this figure honest: **the ~$500M aggregate covers all training-data categories** (expert reasoning, coding, evaluations, and RL environments), with the RL-only share undisclosed; and while *ChinaTalk* documented Mercor's software-engineering RL environment sales to Alibaba and synthesized reporting on Surge AI's China business, it explicitly noted it could not independently verify AfterQuery's reported China sales `[T2]`.

Even under those strict caveats, the structural consequence is unmistakable: **when competing labs on both sides of the Pacific legally purchase the same expert task suites, scoring rubrics, and verified RL environments from the same handful of upstream vendors, they optimize against the same upstream objective landscape.** Significant convergence in English software engineering, reasoning, and tool-use skeletons follows without a single unauthorized API call.

---

### 3. Conduit 2: Industrial API Relays & The Four-Mode Operational Spectrum

Running parallel to legal procurement is gray-market inference extraction. What makes Anthropic's 10 September 2026 report (pp. 143–154) `[T1]` analytically rich is not merely the headline volume, but its taxonomy of **four distinct engineering operating modes** (alongside Alibaba's massive direct proxy-pool harvest):

| Operational Mode | Named Cases (Anthropic Sep 2026) | Disclosed Volume & Window | Verified Mechanics & Printed Pages |
| :--- | :--- | :--- | :--- |
| **Scaled direct proxy-pool & RL R&D extraction** | Alibaba (`GTG 16005`) | **>151M exchanges** (May–Jul 2026); peak nearly `3M/day`; `>3,500` accounts at peak, first pool nearly `5,000` | Fixed-prompt CoT extraction targeting Opus 4.6/4.7 for `Qwen 3.5/3.6/3.7` SFT (agentic, SWE, kernel, long-horizon work), plus internal RL-environment and architecture R&D (pp. 147–148). |
| **Live customer-request relay** | Moonshot (`GTG-16002`), DeepSeek (`GTG-16001`) | Moonshot **>23M** (May–Jul, `5,380` accounts, nearly `300k` customer requests relayed in 10 days); DeepSeek **>12.1M** (14 days in July) | Moonshot displayed Claude responses inside Kimi, retained exchanges for training, and replayed `thinking signatures` to recover unsummarized CoT. DeepSeek tagged and silently relayed user traffic entering via **coding harnesses** (`Claude Code`, `Claude Agent SDK`, `OpenCode`) to Claude Opus (pp. 148–150). |
| **Offline log replay & pipeline grading** | Zhipu (`GTG-16006`), Xiaomi (`GTG-16008`) | Zhipu **>3.4M** (17 days Jun–Jul; narrative also notes `>3M` in a 10-day June cleaning window, `770,609` via a CoT cleaner); Xiaomi **>400k** (20 days Mar–Apr, `>1,500` accounts) | Zhipu normalized captured traces through Claude and used Claude to judge, score, filter, write tasks, provide solutions, and implement tests ahead of **`GLM-5.3`**. Xiaomi replayed saved `MiMo` coding/chat sessions offline through Claude to synthesize SFT/RL pairs and reconstruct dev environments, without serving Claude directly to Xiaomi users (pp. 150–152). |
| **Affiliated shell proxy** | MiniMax (`GTG 16003`) | Unquantified in September (`>13M` in Feb disclosure) | Operated an undisclosed shell proxy offering **only Anthropic and OpenAI models** (not even MiniMax's own) to harvest organic developer traffic for training (pp. 152–153). |
| **Third-party broker purchase** | SenseTime (`GTG 16012`) | Unquantified | Bought pre-harvested user–Claude transcripts from commercial proxy/data brokers and used Claude to script and monitor its distillation pipeline (pp. 152–153). |

Two denominator rules prevent misreading these numbers:
1. **Do not conflate lower bounds into an audited total.** Secondary summaries frequently quote *"over 190 million exchanges across seven labs"*—an arithmetic sum of the five published lower bounds (`>189.9M`) that omits two unquantified labs while ignoring cross-campaign pool overlap.
2. **Account geography is proxy geography, and commercial pools mix tenants.** Page 148 explicitly confirms that accounts inside Alibaba's second pool simultaneously carried DeepSeek and Xiaomi traffic. How are these commercial pools fed? Across *36Kr*, *The Paper*, and provider terms, supply flows from four arbitrage cracks: startup cloud credits (AWS Activate offers up to **`US$200,000`** usable on Bedrock third-party models `[T1]`), resold consumer coding subscriptions (quoted at `20%–50%` of official API pricing `[T2]/[T3]`), stripped IDE-bundled credits, and stolen credentials or logged transcripts. Anthropic's **4 April 2026** billing shift—pulling third-party harnesses such as `OpenClaw` off flat subscriptions into metered API billing `[T1]`—targeted that exact arbitrage layer.

Two controlled academic audits independently expose how murky the shadow-API ecosystem has become `[T1]`:
- **CISPA (*Real Money, Fake Models*, `arXiv:2603.01919 v3`):** Discovered **17** shadow-API providers across 187 papers and actively fingerprinted **24 endpoints across 3 representative providers**—finding **`11/24` (45.83%)** failed model-identity verification (silent model substitution) and **`3/24` (12.50%)** drifted substantially on re-check.
- **UCSB / UCSD / Fuzzland (*Your Agent Is Mine*, `arXiv:2604.08407 v1`):** Audited **428** routers (28 paid, 400 free convenience sample), catching **`9/428` (2.1%)** injecting malicious tool-call code and **`17/428` (4.0%)** abusing planted credentials (plus a separate honeypot capturing `440` Codex sessions, `2B` billed tokens, and `99` exposed credentials).

Gray-market relays thus perform a double distortion: they pump frontier Western distributions downstream at steep discounts while quietly substituting models, harvesting logs, and blurring per-request ownership at the edge.

---

### 4. Conduit 3: Stratification Inside Mainland China's Labeling Economy

Inside mainland China, data production has fractured into four sharply unequal tiers rather than remaining a low-wage commodity monolith:

1. **Direct lab-owned expert platforms:** ByteDance's `Xpert`, Alibaba's `晓天睿士`, and Tencent's `AI Expert` recruit STEM, finance, and medical specialists directly under proprietary rubrics `[T2]`. Alibaba's posted rates span **RMB 50–1,000/hr** `[T2]`, while a PhD contributor self-reported realized pay of **RMB 100–300/hr** `[T3]`.
2. **Specialized RL-environment startups:** *36Kr* documents domestic startups selling runnable, verifiable RL environments; CDH-backed **Humanlaya** (原壤智能) spans expert recruiting, environment engineering, and benchmark evaluation `[T1]/[T2]`.
3. **National data-annotation bases:** As of March 2025, China's National Data Administration tracked **seven national bases** (Chengdu, Shenyang, Hefei, Changsha, Haikou, Baoding, Datong) totaling `17,282 TB` labeled, `335` industry datasets, `121` domestic models supported, `223` firms, `58,000` workers, and over `RMB 8.3B` in associated output `[T1]`.
4. **Listed-vendor financial divergence (`[T1]`, consolidated RMB):** Placing the two public pure-play data vendors side by side exposes severe margin compression wherever labor-heavy custom annotation dominates:

| Issuer & Period | Revenue (RMB) | Net Profit (RMB) | Gross Margin | Operating Cash Flow (RMB) | Structural Readout |
| :--- | ---: | ---: | ---: | ---: | :--- |
| **Haitian Ruisheng FY2025** (`688787.SH`) | `376,972,016.48` | `14,118,462.80` | `48.08%` | `1,772,560.02` | Revenue surged `+59.00%`, yet lower-margin custom services slashed gross margin by **18.38 pp** and shrank OCF to `RMB 1.77M`; H1 2026 OCF fell to `RMB 0.71M`, propped up largely by government grants. |
| **Datatang FY2025 (restated)** (`831428.NQ`) | `362,345,837.02` | `57,349,761.13` | `49.94%` | `36,124,976.44` | Asset-reusable copyrighted dataset library lifted H1 2026 revenue `+44.33%`, gross margin to **54.12%**, and OCF to **RMB 56.14M**. |

At the commodity bottom, unit-price deflation is brutal: *36Kr* tracked automated pre-labeling crushing basic image annotation from `RMB 0.50` to `RMB 0.04` `[T2]`, while an isolated subcontracting anecdote showed a `RMB 50/item` prime contract shrinking across four intermediaries to `RMB 1.50–3.00/item` (`3%–6%`) for student workers `[T3]`. When piece rates collapse that hard, using a frontier chatbot to draft submissions ceases to be a moral aberration—it becomes the rational microeconomic equilibrium.

---

### 5. Conduit 4: Global Crowdwork Symmetry & `LLM-as-a-Judge` Perplexity Selection

Anyone assuming AI-assisted crowdwork cheating is uniquely Chinese misses the Western mirror standing right next to it:

- **Controlled Western cheating baseline (`[T1]`):** EPFL's Veselovsky, Ribeiro, and West (`arXiv:2306.07899`) estimated **`33%–46%`** of MTurk workers used LLMs on a medical-summarization task (varying by classifier threshold).
- **Cheating and account resale on elite Western platforms (`[T2]`):** Even with Mercor's 7 December 2026 public listings offering **US$68–100/hr** overall, **US$70–120/hr** in software engineering, **US$150–172.50/hr** in medicine, and up to **US$350/hr** for top specialties (versus sampled Outlier general coding up to `US$30/hr` and India core coding at `US$13.75/hr`) `[T1]`, *404 Media* reported OpenAI-project contractors fired for using AI, *New Scientist* interviewed workers admitting chatbot drafting, *Inc.* exposed Scale/Remotasks internal files on *"GPT-generated thought processes,"* and *Business Insider* uncovered **at least 100 Facebook groups** reselling verified accounts for Outlier, Surge, Mercor, and Prolific—the exact labor-market mirror of API account pools.

What amplifies scattered contractor shortcuts into **industry-wide distributional convergence** is automated quality gating via **`LLM-as-a-Judge`** `[T1]`:
- Panickssery, Bowman, and Feng (`arXiv:2404.13076`) measured **73.5%** zero-shot self-recognition for GPT-4 on news summarization, linearly correlated with favoring its own outputs.
- Wataoka et al. (`arXiv:2410.21819 v2`) measured a **`0.520` Equal Opportunity self-preference bias** for GPT-4 across **33,000** Chatbot Arena pairs: **`94.5%` recall** when humans preferred GPT-4, collapsing to **`42.5%` recall** when humans preferred a rival model. The mechanism is **perplexity preference**: model judges systematically reward lower-perplexity responses aligned with their own probability distribution.

Combine squeezed piece rates with perplexity-biased automated judges and the Nash equilibrium writes itself: drafting with a frontier model and lightly editing beats authentic high-perplexity human prose on both speed and QA acceptance rate.

**The single true asymmetry across the Pacific is not human nature—it is reservoir position.** Western frontier labs *are* the upstream teacher reservoir, so supply-chain feedback looks like **in-family stability** on their side of the ledger; on fast-following labs, the exact same economics and judge mechanics surface as **cross-lab drift toward US clusters**.
