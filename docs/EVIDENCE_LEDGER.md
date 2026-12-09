# LLM Political Economy — Master Evidence Ledger

> *Primary-source reference dossier for [LLM Political Economy](../README.md) · [中文总览](../README.zh-CN.md) · Sister empirical repo: [`llm-osteology`](https://github.com/starfield17/llm-osteology) · Evidence cutoff: **8 December 2026***

## Scope & Evidence Standard

This dossier compiles primary-source public evidence across four interlocking layers of the 2024–2026 frontier AI ecosystem: mainland Chinese data labeling and synthetic-data production, cross-border API relays and distillation campaigns, restricted compute diversion and offshore leasing, and Western expert-data vendors.

Its unit of analysis is **industry beta**, not single-model prosecution. Just as evaluating a broad market index focuses on capital flows, structural bottlenecks, and unit economics rather than auditing every constituent's private ledger, supply-chain analysis establishes the **direction, scale, and commercial mechanics** of cross-model distributional flow. **Single-model attribution**—proving how much of a specific released checkpoint's corpus came from any given source or how much capability lift each input delivered—remains unobservable from outside without item-level training manifests, run logs, and controlled ablations.

Every empirical claim below carries a three-tier source grade:
- **`[T1]` Primary & controlled evidence**: securities filings (SEC, SSE, NEEQ), Federal Register rules, US Department of Justice (DOJ) indictments and plea records, government cybersecurity advisories, first-party provider threat-intelligence reports, first-party job listings, and controlled empirical studies (arXiv / peer-reviewed). The grade classifies the *source type*, not an uncontested verdict: indictments record criminal allegations until adjudicated, provider reports reflect first-party telemetry, and empirical audits measure their stated samples.
- **`[T2]` Investigative & financial journalism**: major-outlet reporting grounded in documents, corporate records, or multi-source interviews (*Reuters*, *Financial Times*, *Bloomberg*, *Forbes*, *The Information*, *ChinaTalk*, *Business Insider*, *404 Media*, *New Scientist*, *Inc.*, *36Kr*, *The Paper*).
- **`[T3]` Industry estimates & isolated accounts**: market-participant estimates, quoted price guides without transaction ledgers, or single-case anecdotes useful for bounding economics rather than asserting industry-wide averages.

Analytical inferences and missing denominators are marked explicitly throughout.

---

## 1. Platform Telemetry & Threat Intelligence: Direct Verification of Anthropic's September 2026 Report

`[T1]` On **10 September 2026**, Anthropic published *Detecting and countering misuse of AI: September 2026* (`154` printed pages), covering disruptions across seven harm areas from December 2025 through August 2026 (p. 3). In the dedicated chapter *"Illicit distillation and scaled abuse"* (pp. 143–154), Anthropic reports identifying and disrupting industrial-scale distillation campaigns attributed with high confidence to **seven China-based AI labs** since its February 2026 disclosure. The chapter states that all seven campaigns targeted generally available models (primarily Opus-class models) and reports no observed attempts against Mythos 5 or Mythos Preview—while the report overview separately notes one illicit-distillation case as an exception to its general Fable/Mythos-class statement [A1].

Each row below preserves the exact unit, qualifier, and time window printed in the primary PDF:

| Lab & Case ID | Observed Volume & Window | Disclosed Account Scope | Verified Activity & Printed Pages |
| :--- | :--- | :--- | :--- |
| **`[T1]` Alibaba (Qwen / Tongyi Lab)** · `GTG 16005` | **Over 151M exchanges** (May–July 2026); peak **nearly 3M exchanges/day** | **>3,500** fraudulent accounts at peak; first of two main pools held **nearly 5,000** accounts (total unique accounts undisclosed) | Fixed-prompt CoT extraction targeting Opus 4.6 and 4.7 for SFT (`Qwen 3.5 / 3.6 / 3.7`), focused on agentic tasks, software engineering, kernel development, and long-horizon work. Claude was also used to help build internal **RL environments** and model-architecture R&D. Some second-pool accounts simultaneously carried DeepSeek and Xiaomi traffic. *(pp. 147–148)* [A1] |
| **`[T1]` Moonshot AI (月之暗面 / Kimi)** · `GTG-16002` | **Over 23M exchanges** (May–July 2026); one 10-day window relayed **almost 300,000** customer requests (mostly to Opus) | **5,380** fraudulent accounts in the proxy network (mostly routed via Singapore and Japan) | Live customer-request relay displaying Claude outputs under the Kimi interface, retaining exchanges for training, and running cross-session `thinking signature` replay attacks to recover unsummarized CoT traces. *(pp. 148–149)* [A1] |
| **`[T1]` DeepSeek (深度求索)** · `GTG-16001` | **Over 12.1M exchanges** over **14 days in July 2026** | Undisclosed (shared-pool overlap noted with Alibaba's second pool) | Tagged and silently relayed selected user traffic entering through third-party or Anthropic **coding harnesses** (`Claude Code`, `Claude Agent SDK`, `OpenCode`) to Claude Opus, combined with cross-session replay extraction of CoT traces for training. *(pp. 149–150)* [A1] |
| **`[T1]` Zhipu (智谱 / Z.ai)** · `GTG-16006` | **Over 3.4M exchanges** over **17 days in June–July 2026**; narrative separately notes **>3M** in a 10-day June window (largely cleaning), with **770,609** passing through a CoT-extraction cleaner | **273** fraudulent accounts in the described 10-day Opus 4.8 run | Replayed captured Claude reasoning back through Claude to clean/normalize transcripts; used Claude to **judge, score, and filter training data, write tasks, provide solutions, and implement tests** ahead of **`GLM-5.3`**. Separately probed `Fable`'s cyber capabilities before pivoting to `Opus 4.6` and another US frontier model. *(pp. 150–151)* [A1] |
| **`[T1]` Xiaomi (小米 / MiMo)** · `GTG-16008` | **Over 400,000 exchanges** over **20 days in March–April 2026** (`>400k requests`) | **>1,500** proxy-routed accounts | Saved live `MiMo` coding/chat sessions (often via `OpenClaw` / `OpenCode` and US/EU third-party routers) and replayed them offline through Claude to synthesize SFT/RL pairs, reconstruct dev environments, and judge answer quality. No indication Claude responses were served directly to Xiaomi users. *(pp. 151–152)* [A1] |
| **`[T1]` SenseTime (商汤)** · `GTG 16012` | Undisclosed | Undisclosed | Purchased pre-harvested user-Claude transcripts from third-party proxy/data vendors and used Claude to script and monitor its distillation pipeline. *(pp. 152–153)* [A1] |
| **`[T1]` MiniMax** · `GTG 16003` | Undisclosed in September | Undisclosed in September | Operated an undisclosed shell-company proxy service offering **only Anthropic and OpenAI models** (no Chinese models, not even MiniMax's own), which Anthropic assesses was built to harvest user exchanges for training. *(pp. 152–153)* [A1] |

### Operating-Mode Spectrum & Scope Notes

Rather than a single uniform playbook, the primary cases span **four distinct operational modes** (alongside Alibaba's large-scale direct proxy-pool collection):
1. **Live customer relay** (`Moonshot`, `DeepSeek`, pp. 148–150): silently forwarding selected production queries to Claude, returning Claude outputs to users, and retaining transcripts/CoT traces for training.
2. **Offline log replay & pipeline grading** (`Xiaomi`, `Zhipu`, pp. 150–152): replaying stored user sessions or captured traces through Claude to clean, synthesize, score, and filter SFT/RL corpora.
3. **Affiliated shell proxy** (`MiniMax`, pp. 152–153): running a front access-reseller exclusively for US frontier models to harvest organic developer traffic.
4. **Third-party broker purchase** (`SenseTime`, pp. 152–153): buying pre-harvested Claude transcripts logged by commercial proxy/routing intermediaries.

**Attribution & denominator hygiene.** `[T1]` Anthropic attributes campaigns via account metadata, proxy-network clustering, irregular velocity/load-balancing patterns, recognizable product/session headers, and recurring prompt/extraction templates—building on its February 2026 disclosure's discussion of IP correlation, shared payment rails, and industry-partner corroboration (pp. 147–154) [A1], [A2]. Two scope rules prevent double-counting:
- **Do not collapse distinct windows into a single audited total.** Secondary summaries often cite *"over 190 million exchanges across seven labs"*, which is an arithmetic sum of the five published lower bounds (`>189.9M`), leaving two labs unquantified and potential shared-pool overlap unresolved. Page 145's unnamed `>12,000`-variant extraction experiment, February's disclosures, and Zhipu's 10-day cleaner sub-counts each carry distinct scopes.
- **Account geography is proxy geography, and pools mix tenants.** Page 148 explicitly confirms that accounts in Alibaba's second pool also carried DeepSeek and Xiaomi traffic—direct primary proof that shared commercial proxy networks blur per-request ownership at the edge.

### Corroborating Disclosures & Financial Filings (2026)

| Source & Date | Verified Scope & Evidentiary Weight |
| :--- | :--- |
| **`[T1]` Google GTIG** *(Feb 2026)* | Documented commercially motivated adversarial distillation against Gemini, including a campaign exceeding **100,000 prompts**, analytically separated from state-linked cyber operations. [A3] |
| **`[T1]` Anthropic** *(23 Feb 2026)* | Disclosed **>16M exchanges** across **~24,000 fraudulent accounts** in three earlier campaigns: DeepSeek (`>150k`), Moonshot (`>3.4M`), and MiniMax (`>13M`), including a single *"hydra cluster"* proxy network managing **>20,000** accounts simultaneously. [A2] |
| **`[T1]` NSA / FBI / CISA `AA26-251A`** *(8 Sep 2026)* | Joint US security advisory assessing that China-based AI firms conduct industrial-scale distillation across providers and cloud infrastructure via *"transfer stations"* and account pools, urging cross-provider telemetry correlation. Provides independent cross-provider corroboration without auditing Anthropic's per-lab counts. [A4] |
| **`[T1]` OpenAI** *(Sep & Nov 2026)* | Disclosed a coordinated reasoning-extraction campaign starting **1 July**, peaking **24–25 July** (`16,000` relevant requests from `>4,000` users), tied to a `>15,000`-user cluster disrupted by **28 July**. Linked a core cluster to individuals associated with Moonshot while explicitly stating common control across the full cluster was unestablished. Separately reported weekly anti-distillation enforcement spanning **thousands to tens of thousands of accounts** (Nov 2026). [A5], [A6] |
| **`[T1]` OpenAI *Cyber Special Operations*** *(1 Feb 2026)* | Banned a ChatGPT account linked to an individual associated with Chinese law enforcement who asked ChatGPT to polish status reports on *"cyber special operations"* (网络特战) and attempted to plan a 6-element covert influence operation against Japanese Prime Minister Sanae Takaichi (refused by ChatGPT; 5 of 6 elements executed without ChatGPT). Reports claimed `300` operators in one province, `>100` tactics, `>300` foreign platforms, and local experiments with `DeepSeek-R1`, `Qwen2.5`, and `YOLOv8`. OpenAI corroborated rare hashtags (`#右翼共生者` → `#右翼の共生者`), `revealscum.com` ("精日展览馆"), overlapping X accounts targeting Teacher Li / Safeguard Defenders, fake-obituary harassment of Jie Lijian, X restriction + impersonators targeting Hui Bo, and five Bluesky impersonators created 5 Dec 2024—while explicitly separating unverified claims and reporting low organic reach (`<150` of `>50,000` posts across `>200` Western platforms passed `300` shares/comments; YouTube max `4` views; Pixiv max `108` views). [A7] |
| **`[T1]` Anthropic Supported Regions / Ownership Rule** *(4 Sep 2025; formalized Nov 2026)* | Expanded regional restrictions to prohibit companies or organizations **>50% owned, directly or indirectly**, by entities headquartered in unsupported regions (including China) regardless of where they operate globally—citing legal compulsion to cooperate with authoritarian intelligence services *"regardless of where they operate or of the personal preferences of the individuals at those companies."* Formalized across three tiers (physical presence, HQ/incorporation + global staff, majority ownership/control) in late 2026 across direct products and cloud partners. [G1] |
| **`[T1]` Anthropic SEC Form 424B4 Prospectus** *(p. 151)* & **`[T2]` FT** *(15 Oct 2026)* | The *Financial Times* reported that Anthropic told prospective IPO investors **5%–7%** of revenue stemmed from distillation. Anthropic's final Form 424B4 prospectus (p. 151, MD&A revenue discussion) formally estimates that **approximately 5%–7% of total revenue for the nine months ended 30 September 2026** came from customers later found to violate usage policy **or commercial terms** (a category that includes distillation traffic alongside other violations, with no China-only or lab-level split). [A8], [A9] |

---

## 2. Mainland China's AI Data-Labeling & Synthetic-Data Chain

Mainland China's post-training data economy has stratified into four operational tiers—and single procurement programs frequently combine direct lab hiring with external vendors:

| Tier | Representative Entities & Verified Scope |
| :--- | :--- |
| **1. Lab-run expert platforms** | `[T2]` ByteDance `Xpert`, Alibaba `Xiaotian Ruishi` (晓天睿士), and Tencent `AI Expert` bypass multi-layer subcontracting to recruit STEM/finance/medical specialists directly under lab-authored rubrics. [D1] |
| **2. Listed & established data vendors** | `[T1]` **Haitian Ruisheng** (海天瑞声, `688787.SH`) and **Datatang** (数据堂, `831428.NQ`) publish audited financials. Datatang markets RLHF response-ranking and scoring; Haitian reports expanding model-assisted pre-labeling and hybrid human-machine QC. [D2], [D3], [D4], [D6] |
| **3. Specialist RL-environment startups** | `[T2]` *36Kr* documents an emerging vendor tier selling executable **RL environments** with verifiable automated feedback rather than per-item labels. `[T1]` **Humanlaya** (原壤智能) is a named example backed by CDH across expert sourcing, environment engineering, and benchmarks. [D7], [D13] |
| **4. Regional bases & crowdsourcing** | `[T1]` The National Data Administration (NDA) tracks **seven national labeling bases** (Chengdu, Shenyang, Hefei, Changsha, Haikou, Baoding, Datong). As of March 2025, NDA ecosystem statistics reported **17,282 TB** labeled, **335** industry datasets, **121** domestic models supported, **223** firms, **58,000** workers, and **>RMB 8.3B** in related output. [D8] |

### Listed-Vendor Financial Reality (`[T1]`, Consolidated, RMB)

| Issuer & Period | Revenue (RMB) | Attributable Net Profit (RMB) | Gross Margin | Net Operating Cash Flow (RMB) |
| :--- | ---: | ---: | ---: | ---: |
| **Haitian Ruisheng FY2025** [D2] | 376,972,016.48 | 14,118,462.80 | 48.08% | 1,772,560.02 |
| **Haitian Ruisheng H1 2026** [D3] | 191,880,874.16 | 9,772,856.69 | 49.10% | 709,205.57 |
| **Datatang FY2025 (restated)** [D4] | 362,345,837.02 | 57,349,761.13 | 49.94% | 36,124,976.44 |
| **Datatang H1 2026** [D5] | 180,323,485.50 | 33,127,861.38 | 54.12% | 56,143,770.53 |

`[T1]` These audited filings illustrate the margin split between labor-heavy custom services and reusable datasets:
- **Haitian Ruisheng's** FY2025 revenue surged **+59.00%** (`RMB 219.36M` domestic / `RMB 157.61M` overseas; top five customers `46.20%`; speech `150.34M`, CV `147.86M`, NLP `51.13M`, training-data application services `27.64M`), yet its consolidated gross margin dropped **18.38 percentage points** to `48.08%` as lower-margin custom services expanded, compressing operating cash flow to `RMB 1.77M`. H1 2026 revenue grew `+22.45%`, with operating cash flow supported primarily by special-purpose government grants [D2], [D3].
- **Datatang's** restated FY2025 filing (`RMB 57.35M` net profit, superseding an earlier `RMB 57.74M` pre-restatement figure) splits contract revenue across basic data resources (`159.44M`), basic data production (`166.10M`), and other services (`36.77M`); H1 2026 revenue rose `+44.33%` with gross margin reaching `54.12%` and operating cash flow `RMB 56.14M` [D4], [D5], [D9]. Neither issuer breaks out frontier-LLM-only revenue.

### Price Dispersion & Automated-Judge Selection Bias

Public records confirm extreme skill-price convexity without exposing an audited end-to-end client-to-worker margin bridge on identical tasks:

| Layer / Metric | Public Observation & Scope Limit |
| :--- | :--- |
| **Commodity annotation pay** | `[T2]` *36Kr* documented image-labeling piece rates compressing from **RMB 0.50 down to RMB 0.04** under pre-labeling automation. [D10] |
| **Domestic expert pay** | `[T2]` Recruiting coverage cites Alibaba expert postings spanning **RMB 50–1,000/hour**; `[T3]` a participating PhD contributor reported realized pay of **RMB 100–300/hour**. Headline caps, realized worker pay, and client bill rates are distinct units. [D1] |
| **Indicative buyer-side guide** | `[T3]` Secondary Chinese trade summaries attribute indicative ranges to a Baidu AI Cloud procurement guide: **RMB 50–300** (SFT), **RMB 500–2,000** (preference ranking), **RMB 1,000–3,000** (user trajectories), and **RMB 5,000–10,000** (complex agent workflows). Treat as unverified indicative ranges; the underlying guide was not independently retrievable alongside transaction records. [D11] |
| **Extreme low-end subcontracting** | `[T3]` One widely circulated industry anecdote describes a **RMB 50/item** prime order shrinking through four layers to **RMB 1.50–3.00/item** (`3%–6%`) for student workers. Illustrates low-end margin dissipation only; establishes no industry-wide take rate. [D12] |

**`LLM-as-a-Judge` as a silent selection filter.** `[T1]` Controlled academic audits show why model-based QA can amplify cross-model convergence even without explicit instructions to copy a competitor: Panickssery, Bowman, and Feng (`arXiv:2404.13076`) found that GPT-4 recognizes its own generations zero-shot at **73.5%** on news summarization and that self-recognition correlates linearly with self-favoring scores [P1]; Wataoka et al. (`arXiv:2410.21819`) measured a **0.520 Equal Opportunity self-preference bias** for GPT-4 across 33,000 Chatbot Arena pairs (`94.5%` recall on human-preferred GPT-4 answers vs. `42.5%` on other models) driven by **perplexity preference**—LLM judges systematically over-score lower-perplexity responses matching their own probability distribution, regardless of author [P2]. Wherever an annotation pipeline uses frontier models as automated gatekeepers, human contributors who draft with frontier models and lightly edit face a structural pass-rate advantage over authentic high-perplexity human prose.

---

## 3. Cross-Border API Relays (中转站) & Shadow-API Forensics

Commercial relays sell unified domestic access to restricted overseas models across five reported upstream channels (exact market shares are unobserved):

| Upstream Inventory Channel | Verified Evidence & Boundary |
| :--- | :--- |
| **Authorized cloud / enterprise resale** | `[T1]` Cloud platforms (Bedrock, Vertex, Azure) distribute third-party models under commercial terms; `[T2]` reporting distinguishes authorized gateways from unauthorized resellers. [R1], [R2] |
| **Startup credit diversion** | `[T1]` AWS Activate offers **up to US$200,000** in startup credits eligible for third-party foundation models on Amazon Bedrock; `[T2]` *36Kr* reports shell-entity diversion of subsidized credits into resale. [R1], [R3] |
| **Pooled coding plans & consumer subscriptions** | `[T2]` *36Kr* and *The Paper* document bundling flat-rate developer/consumer plans into metered API resale; `[T3]` contributor reporting cites offers at **20%–50% of official API pricing**, though delivered model identity and net margin are unaudited. [R2], [R3] |
| **Repackaged coding-tool entitlements** | `[T2]` *36Kr* describes unauthorized extraction of inference allowances bundled inside third-party IDE/coding tools. [R3] |
| **Fraudulent accounts, model substitution & transcript resale** | `[T1]` Anthropic documents stolen/fraudulent credentials and proxy operators logging and reselling user transcripts; controlled endpoint audits independently confirm silent model substitution. [A1], [A2], [P3] |

*Pricing inference:* Any relay sustainably quoting deep discounts below official metered rates requires a non-equivalent input—subsidized credits, pooled flat-rate subscriptions, fraudulent credentials, silent substitution to cheaper models, or secondary monetization of logged prompts.

### Controlled Shadow-API Security Audits (`[T1]`)

| Study | Verified Sample & Findings |
| :--- | :--- |
| **CISPA**, *Real Money, Fake Models* (`arXiv:2603.01919 v3`, §§3–5, Table 3) [P3] | Discovery scan identified **17 shadow API providers** cited across **187 published papers**. The active fingerprint audit tested **3 representative providers across 24 endpoints**: **11/24 (45.83%)** failed model-identity verification, and **3/24 (12.50%)** showed large distributional divergence on secondary checks. *(Hygiene note: secondary Chinese summaries frequently conflate the 17 discovered providers with the 3-provider / 24-endpoint active audit sample.)* |
| **UCSB / UCSD / Fuzzland**, *Your Agent Is Mine* (`arXiv:2604.08407 v1`) [P4] | Tested **428 routers** (`28` paid + `400` free convenience sample): **9/428 (2.1%)** injected malicious code into agent tool calls and **17/428 (4.0%)** exploited researcher-planted credentials. A separate decoy experiment captured **440 Codex sessions**, **2B billed tokens**, and **99 exposed credentials** (distinct denominator from the 428-router audit). |

**2026 enforcement tightening.** `[T2]` On **4 April 2026**, Anthropic separated eligible third-party harness traffic (including OpenClaw) from flat-rate Claude subscription allowances into distinct metered billing, reinforcing its subscription-vs-API billing boundary (`[T1]`) [R4], [R5]. Separately, a contributor article in *The Paper* reported tighter January OAuth checks and a May 2026 Shanghai police detention (37 days before release on bail) of a relay operator known as `西瓜的皮`—graded `[T3]` pending an official police or court record [R2].

---

## 4. Compute Smuggling & Offshore Leasing: Structural Isomorphism & Causal Feedback

### US Department of Justice Enforcement Records (`[T1]`)

| Case & Release Date | Official Alleged / Adjudicated Scope |
| :--- | :--- |
| **Janford Realtor LLC** *(20 Nov 2025)* [J1] | Charged four defendants with using a nominal US buyer and transshipment through Malaysia and Thailand: **400 A100 GPUs** allegedly exported to China (Oct 2024–Jan 2025); disrupted attempts involving **10 HPE H100 systems** and **50 H200 GPUs**; **>US$3.89M** in alleged PRC wires. |
| **Operation Gatekeeper / Hao Global** *(8 Dec 2025)* [J2] | Alan Hao Hsu and Hao Global LLC **pleaded guilty on 10 October 2025** over at least **US$160M** in exported and attempted H100/H200 shipments (Oct 2024–May 2025) using falsified documentation via Hong Kong and Southeast Asia (`>US$50M` in PRC wires; `>US$50M` in seized assets/cash). Separate charges announced against Benlin Yuan and Fanyue Gong. |
| **Earthmade Computer** *(1 Oct 2026)* [J3] | Charged Greg Lui over alleged diversion of **>US$300M** in restricted GPU servers via Malaysia and Singapore, including **>US$176M** wired from two Malaysian shipping firms (Jan–Oct 2024) and one documented 27-server tranche invoiced at `~US$7.614M`. |
| **Supermicro / Megaspeed** *(19 Mar & 8 Dec 2026)* [J4], [J5], [J6] | March charging release alleges a nominal buyer acquired **~US$2.5B** in US servers (2024–2025), with **at least ~US$510M** diverted to China (late Apr–mid May 2025) using third-country end users and non-functional *"dummy"* servers staged at inspection sites. The **8 December 2026** superseding indictment adds Shuwei "Sam" Shao alongside Supermicro co-founder Wally Liaw and Steven Chang (broker Willy Sun pleaded guilty), alleging procurement for Singapore cloud operator **Megaspeed** including an order request exceeding **1,000 servers**. |

**Black-market trade, offshore leasing & BIS closure.** `[T2]` The *Financial Times* estimated **>US$1B** in restricted Nvidia chips entered China over roughly three months in 2025 [J7]; *Bloomberg* traced Blackwell servers to a Shanghai data-center project via corporate/financing records [J9]; and *Reuters* reported widespread offshore compute leasing in Southeast Asia plus **US$13.3B** in contracts/transactions inside internal Megaspeed records involving an Alibaba subsidiary (noting records did not establish the physical destination of all hardware) [J8], [J12]. *(Do not sum physical imports, contracted server values, and leased cloud capacity—they measure overlapping, non-additive objects.)*

`[T1]` On **19 November 2026**, BIS published and made effective the interim final rule *Addressing Remote Access to Advanced Semiconductors* (**91 FR 74970–74999**, FR Doc. **2026-23529**), adding destination license requirements for covered advanced-computing items to **Indonesia, Malaysia, Singapore, Thailand, and Brazil**, and creating a remote-access end-use control at **15 CFR § 744.24**—triggered above **12,000,000 aggregate total processing performance (TPP)** at one or linked data centers for firms headquartered (directly or via ultimate parent) in Macau or Country Group D:5, with a 90-day transition window for qualifying providers [J10].

**Megaspeed jurisdictional seam & Nvidia leadership shock (`[T1]`).** Following February 2025 independent probes by the Singapore Police Force (SPF) and Singapore Customs into Megaspeed International Pte Ltd—including a June 2025 interview and passport impoundment of former CEO/controlling stakeholder **Alice Huang (Huang Le / 黄乐)** during a US BIS site check—Singapore's Ministry of Home Affairs (MHA), after consulting the Attorney-General's Chambers (AGC) in February 2026, concluded evidence was **insufficient** to sustain domestic criminal charges over server declarations and clarified she was **not investigated for espionage**, while issuing a **stern warning** for knowingly downplaying her role and **permanently barring her from re-entering Singapore** after her departure on **26 February 2026** [J15]. Supermicro separately stated after the December 2026 superseding indictment that Megaspeed had failed its internal compliance checks and been blocked as a direct customer in **February 2025** (`[T2]`). On **12 November 2026**, Nvidia announced CEO **Jensen Huang's** immediate resignation (naming CFO Colette Kress Interim CEO) following disclosures of personal conduct including a relationship with Alice Huang amid Megaspeed scrutiny [J13]; on **23 November 2026**, Nvidia's Board unanimously reinstated Huang after consulting senior US officials and concluding his return posed no national security risk [J14], while congressional hearings and governance probes continued (Huang testified he had no knowledge of Megaspeed chip diversion; Alice Huang and Megaspeed denied wrongdoing).

### Structural Isomorphism & Causal Feedback Loop

- **Structural isomorphism *(inference)*:** Across compute, APIs, and data labeling, access friction does not eliminate inelastic demand—it creates an arbitrage wedge monetized by multi-tier intermediaries that decouple the supplier's nominal counterparty from the ultimate consumer. Hardware chains obscure *machine destination*; API relays obscure *caller identity*; subcontracted annotation obscures *example provenance*; expert platforms mediate *human authenticity*. Whenever regulators close a physical or contractual chokepoint, flow migrates upward to a lighter, harder-to-audit abstraction layer: **physical chips → offshore cloud leasing → pooled API tokens → legally traded RL environments**.
- **Causal feedback loop *(hypothesis)*:** Beyond mere analogy, compute/HBM scarcity and post-training data sourcing are economically linked. Inference-heavy RL rollouts and exploratory task calibration are compute-intensive. When export curbs raise the effective cost of Frontier-GPU and HBM bandwidth (`[T2]` *Reuters*, *ChinaTalk* [J11], [W8]), buying externally validated RL environments or harvesting frontier teacher trajectories substitutes high-leverage external signal for expensive trial-and-error rollouts. Public records establish the routes and economic incentives, though not the exact marginal elasticity of any individual lab's decision.

---

## 5. The Western Expert-Data Mirror & the ~$500M US-to-China Bridge

Supply-chain contamination and vendor concentration are global structural phenomena, not uniquely Chinese ones:

| Observation | Verified Evidence & Scope |
| :--- | :--- |
| **Controlled crowdwork cheating baseline** | `[T1]` Veselovsky, Ribeiro, and West (EPFL, `arXiv:2306.07899`) estimated **33%–46%** LLM use on an Amazon Mechanical Turk medical-summarization task across classifier thresholds. Task-specific benchmark; generalization to high-wage expert networks is unmeasured. [P5] |
| **Documented AI-assisted cheating on Western platforms** | `[T2]` *404 Media* reported OpenAI-project contractors fired for using AI; *New Scientist* interviewed training workers admitting chatbot use; *Inc.* documented internal Scale/Remotasks anti-spam files on *"GPT-generated thought processes."* Establishes recurring occurrence, not accepted-dataset prevalence. [W1], [W2], [W3] |
| **Verified-account resale markets** | `[T2]` *Business Insider* identified **at least 100 Facebook groups** trading genuine or fake accounts for Outlier, Surge, Mercor, and Prolific (all platforms prohibit resale)—mirroring API account pools wherever verified access carries rent. [W4] |
| **Oligopoly concentration & Meta–Scale shock** | `[T1]` In June 2025, Meta invested **US$14.35B** (per Scale transaction counsel Wilson Sonsini; valuation `>US$29B`) for a reported **49%** non-voting stake in Scale AI and recruited CEO Alexandr Wang; `[T2]` *Reuters* reported Google (Scale's largest customer) moved to sever ties, accelerating procurement shifts toward Surge AI and Mercor. `[T2]` *The Information* documented major labs sharing Scale and Surge simultaneously; `[T1]` Outlier advertises **900,000+** contributors. [W5], [W6], [W7], [W11] |
| **Live Western expert pay** | `[T1]` Mercor's **7 December 2026** snapshot lists typical advertised ranges of **US$68–100/hr** overall, **US$70–120/hr** in software engineering, and **US$150–172.50/hr** in medicine (specialist highs to **US$350/hr**). Sampled Outlier coding listings advertise up to **US$30/hr** for general inbound coding and **US$13.75/hr** average for core coding in India. [W10], [W11] |

### The ~$500M Legitimate US-to-China "Piggybacking" Channel

`[T3]` An industry estimate reported by *Forbes* (5 August 2026) and synthesized by *ChinaTalk* (*"Piggybacking to the Frontier"*, 11 November 2026) places annual sales from US data vendors to Chinese AI labs at **roughly US$500 million/year**—covering **all training-data categories** (expert reasoning, coding, evaluations, and RL environments), with the RL-only fraction undisclosed [W8], [W9]. `[T2]` *ChinaTalk* identified **nine US vendors** with varying substantiation, reporting evidence of Mercor software-engineering RL environment sales to Alibaba and attributing reported Surge AI ties to Chinese labs across *ChinaTalk*, *Forbes*, and *SemiAnalysis* (while explicitly noting it could not independently verify AfterQuery's reported China sales) [W8], [W9], [W12].

**Why this matters for model osteology:** Even under **zero** unauthorized API scraping, Western and Chinese labs purchasing validated tasks, rubrics, and RL environments from the same oligopolistic US expert networks share upstream optimization targets—creating a completely legal conduit for behavioral convergence, especially in English-heavy coding, reasoning, and prose.

---

## 6. Unified Comparison & Three-Category Contamination Taxonomy

### Four-Layer Supply-Chain Comparison

| Supply Chain | Scarce / Controlled Input | Intermediary & Transfer Mechanism | Strongest Public Evidence | Primary Unobserved Gap |
| :--- | :--- | :--- | :--- | :--- |
| **Restricted compute** | Frontier GPUs / HBM or execution time on them | Brokers, nominal end users, offshore cloud operators; transfers custody or leases remote capacity | `[T1]` DOJ indictments/pleas (`$160M`, `$300M`, `~$2.5B`/`$510M`); BIS `91 FR 74970` [J1], [J2], [J4], [J10] | Total diverted installed base & exact training-run workload allocation |
| **Frontier API relays** | Authenticated access to frontier inference | Cloud aggregators, proxy *"hydra clusters"*, shell proxies, transcript brokers | `[T1]` Anthropic/OpenAI/GTIG telemetry, CISA `AA26-251A`, SEC 424B4 (`5%–7%`), CISPA & UCSB audits [A1], [A2], [A9], [P3], [P4] | Full relay-market denominator, legitimate-vs-training split, checkpoint ingestion |
| **Mainland Chinese data sourcing** | Specialist reasoning, labels, verifiable RL tasks | Lab expert platforms, listed vendors, RL startups, 7 NDA bases, regional subcontractors | `[T1]` Audited filings (Haitian, Datatang), NDA base stats; `[T2]` expert/RL-startup coverage [D1], [D2], [D4], [D7], [D8] | Audited client→worker per-item margin bridge & undetected AI-assist rate |
| **Western expert-data sourcing** | Verified domain experts & reusable RL environments | Oligopoly platforms (`Scale/Outlier`, `Surge`, `Mercor`, etc.) licensing labor or validated tasks | `[T1]` EPFL benchmark, live pay rates, `$14.35B` Meta deal; `[T2]` cheating/account-resale & China-sales reporting [P5], [W4], [W5], [W8], [W10] | Per-lab vendor concentration, accepted-item provenance, cross-border invoice breakdown |

### Three-Category Contamination Taxonomy

| Category | Operational Definition | What Public Evidence Supports |
| :--- | :--- | :--- |
| **1. Intentional distillation** | Deliberate harvesting and ingestion of teacher-model outputs or reasoning traces to transfer capability (authorization is a separate legal dimension). | `[T1]` High-confidence provider telemetry of coordinated extraction and selective training-use attribution [A1], [A5]. Checkpoint-level proof still requires linking harvested exchanges to training manifests. |
| **2. Undeclared model-assisted annotation** | Human contributors secretly use a frontier model to produce work sold as human-authored or human-graded. | `[T1]` Task-specific MTurk audit (`33%–46%`) [P5]; `[T2]` whistleblower, enforcement, and internal anti-spam reporting [W1], [W2], [W3]. Accepted-corpus prevalence remains unmeasured. |
| **3. Incidental distributional mixing** | Legitimate hybrid human-AI workflows, `LLM-as-a-Judge` filtering, and shared upstream vendors/RL environments push multiple labs toward overlapping distributions without explicit teacher-cloning intent. | `[T1]` Controlled self-preference / perplexity-bias experiments [P1], [P2]; `[T2]` shared oligopoly vendors and cross-border RL-environment sales [W7], [W8]. |

*Bottom line for stylometric / osteological inference:* Behavioral proximity in prose or hidden-state geometry is compatible with **all three** contamination categories as well as convergent RLHF and shared public corpora—and conversely, domain-isolated distillation (e.g., targeting coding harnesses) or post-training style scrubbing can leave neutral prose far from the teacher.

---

## 7. Unobserved Blanks Ledger

Any external claim asserting precise lab-level percentages on the quantities below exceeds what public records can verify:

| Unobserved Quantity | Evidence Required to Establish It |
| :--- | :--- |
| **Per-lab budget split** (in-house vs. domestic outsourced vs. cross-border US vendor vs. gray API) | Comparable purchase orders, internal labor accounting, and audited vendor invoices. |
| **Checkpoint-level data ingestion & capability lift** | Training manifests, item provenance hashes, teacher metadata, and controlled ablations. |
| **Mainland vendor frontier-LLM revenue & end-to-end take rate** | Activity-level cost accounting linking client, prime, subcontractor, and worker settlements on identical accepted items. |
| **Standardized domestic piece rates for long CoT & English prestige prose** | Contracted accepted-item pricing paired with rubric difficulty and QA rejection rates. |
| **True accepted-dataset incidence of undeclared AI assistance** (China or West) | Representative blinded provenance audits on accepted production queues. |
| **Full relay-market denominator & cross-case account overlap** | Privacy-preserving cross-provider linkage of telemetry, proxy routing, and payment rails. |
| **Geographic & violation-type breakdown of Anthropic's `5%–7%` revenue slice** | Country- and violation-category billing ledgers with an explicit allocation rule. |
| **Exact share of frontier training on diverted/leased/domestic compute & marginal causal effect on RL buying** | Verified cluster inventories and workload logs linked to procurement decisions. |
| **Cross-border US vendor sales by buyer & RL-only share** | Invoice-level vendor/buyer disclosures separating RL environments from general data sales. |

---

## 8. Verified References

### Primary & Official Sources (`[T1]`)

| ID | Source & Exact Locator |
| :--- | :--- |
| **A1** | [Anthropic, *Detecting and countering misuse of AI: September 2026*][A1] (10 Sep 2026). Printed pp. 3 and 143–154; [Publisher PDF](https://assets.claude.com/e50be2e51e7695dc4b1366a37a245a597377d3b5.pdf#page=143). |
| **A2–A4** | [Anthropic 23 Feb 2026 disclosure][A2]; [Google GTIG Feb 2026 AI Threat Tracker][A3] (*"Adversarial Distillation"*); [NSA release][A4] on joint NSA/FBI/CISA advisory [AA26-251A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-251a) (8 Sep 2026). |
| **A5–A7** | [OpenAI, *Disrupting a coordinated model-distillation campaign*][A5]; [OpenAI, *Combatting adversarial distillation*][A6] (20 Nov 2026); [OpenAI, *Cyber Special Operations*][A7] (1 Feb 2026). |
| **G1** | [Anthropic, *Updating restrictions of sales to unsupported regions*][G1] (4 Sep 2025). |
| **A9** | [Anthropic PBC, Form 424B4 Final Prospectus][A9], p. 151 (MD&A revenue discussion). |
| **D2–D6, D8–D9, D13** | [Haitian Ruisheng FY2025 Annual Report][D2]; [Haitian Ruisheng H1 2026 Report][D3]; [Datatang FY2025 Restated Accounts][D4] & [operating cash flow note](https://xinsanban.eastmoney.com/Article/NoticeContent?id=AN202606171823637218&pageIndex=22); [Datatang H1 2026 Report][D5] & [cash flow continuation](https://xinsanban.eastmoney.com/Article/NoticeContent?id=AN202608271828548712&pageIndex=3); [Datatang LLM Services][D6]; [NDA Seven Bases Release][D8] (Mar 2025); [Datatang Original FY2025 Report][D9] (superseded where restated); [CDH Humanlaya Announcement][D13]. |
| **P1–P5** | [Panickssery et al., `arXiv:2404.13076`][P1]; [Wataoka et al., `arXiv:2410.21819v2`][P2]; [CISPA, `arXiv:2603.01919v3`][P3] (§§3–5, Table 3); [UCSB/UCSD/Fuzzland, `arXiv:2604.08407v1`][P4]; [Veselovsky et al., `arXiv:2306.07899`][P5] (§3). |
| **R1, R5** | [AWS Activate Credits][R1]; [Anthropic Help Center on Separate API Billing][R5]. |
| **J1–J6, J10, J13–J15** | DOJ releases: [Janford Realtor][J1], [Operation Gatekeeper][J2], [Earthmade Computer][J3], [Mar 2026 Supermicro/Megaspeed][J4], [Dec 2026 Superseding Release][J5], and [*United States v. Liaw et al.* Superseding Indictment PDF][J6]; [BIS Interim Final Rule `91 FR 74970–74999`][J10] (19 Nov 2026); [Nvidia CEO Transition Release][J13] (12 Nov 2026); [Nvidia Board Reinstatement Release][J14] (23 Nov 2026); [Singapore MHA Statement on Alice Huang & Megaspeed][J15] (2026). |
| **W5, W10–W11** | [Scale AI Meta Investment Announcement][W5] & [Wilson Sonsini Transaction Notice ($14.35B)](https://www.wsgr.com/print/v2/content/49050063/Wilson-Sonsini-Advises-Scale-AI-on-%2414.35-Billion-Investment-from-Meta.pdf); [Mercor Dec 2026 Pay Analysis][W10]; [Outlier Coding Listings][W11] & [India Coding Listing](https://app.outlier.ai/opportunities/4486931005). |

### Investigative Journalism & Industry Estimate Sources (`[T2]` / `[T3]`)

- **Investor briefing & mainland labeling**: [A8], [D1], [D7], [D10], [D11], [D12].
- **API relays & subscription billing shifts**: [R2], [R3], [R4].
- **Hardware diversion, offshore leasing & chip-curb distillation reporting**: [J7], [J8], [J9], [J11], [J12].
- **Western cheating audits, account resale, buyer shifts & US-to-China sales**: [W1], [W2], [W3], [W4], [W6], [W7], [W8], [W9], [W12].

[A1]: https://www.anthropic.com/threat-intelligence-report-september-2026 "Anthropic, Detecting and countering misuse of AI, September 2026"
[A2]: https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks "Anthropic, Detecting and preventing distillation attacks"
[A3]: https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use "Google Threat Intelligence Group, February 2026 AI Threat Tracker"
[A4]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4592113/nsa-and-others-warn-china-based-ai-companies-are-distilling-us-frontier-ai-mode/ "NSA release on AA26-251A"
[A5]: https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/ "OpenAI, Disrupting a coordinated model-distillation campaign"
[A6]: https://openai.com/index/combatting-adversarial-distillation/ "OpenAI, Combatting adversarial distillation"
[A7]: https://openai.com/index/disrupting-malicious-uses-of-ai-cyber-special-operations/ "OpenAI, Cyber Special Operations, 1 February 2026"
[G1]: https://www.anthropic.com/news/updating-restrictions-of-sales-to-unsupported-regions "Anthropic, Updating restrictions of sales to unsupported regions, 4 September 2025"
[A8]: https://www.ft.com/content/11632d03-358c-454b-af95-d06d4072932b "Financial Times, 15 October investor briefing"
[A9]: https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm "Anthropic final prospectus"
[D1]: https://www.36kr.com/p/3581070113528196 "36Kr, reporting on expert recruitment"
[D2]: https://static.cninfo.com.cn/finalpage/2026-04-24/1225168273.PDF "Haitian Ruisheng FY2025 annual report, issuer filing"
[D3]: https://money.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=12548716&stockid=688787 "Haitian Ruisheng H1 2026 report, issuer filing mirrored by Sina"
[D4]: https://xinsanban.eastmoney.com/Article/NoticeContent?id=AN202606171823637218&pageIndex=19 "Datatang corrected FY2025 accounts, issuer filing mirrored by Eastmoney"
[D5]: https://xinsanban.eastmoney.com/Article/NoticeContent?id=AN202608271828548712&pageIndex=2 "Datatang H1 2026 report, issuer filing mirrored by Eastmoney"
[D6]: https://www.datatang.com/largemodel "Datatang multimodal LLM services"
[D7]: https://36kr.com/p/3982918974995205 "36Kr, RL-environment vendor reporting"
[D8]: https://www.nda.gov.cn/sjj/swdt/mtsy/0319/20250319192107709714390_pc.html "NDA-hosted CCTV account of seven bases"
[D9]: https://xinsanban.eastmoney.com/Article/NoticeContent?id=AN202604291821753233 "Datatang original FY2025 report, issuer filing mirrored by Eastmoney"
[D10]: https://m.36kr.com/p/2465907389323145 "36Kr, commodity annotation rates"
[D11]: https://cloud.baidu.com/article/11244736 "Baidu AI Cloud guide (unverified directly)"
[D12]: https://m.sohu.com/a/1104930670_122074763 "Sohu, repost cited for the isolated subcontracting anecdote"
[D13]: https://media.qimingpian.cn/2026/09/09/b0252a2d46e0fe0457ba285a75f61dee.html "CDH Family, Humanlaya investment announcement"
[P1]: https://arxiv.org/abs/2404.13076 "LLM Evaluators Recognize and Favor Their Own Generations"
[P2]: https://arxiv.org/abs/2410.21819v2 "Self-Preference Bias in LLM-as-a-Judge"
[P3]: https://arxiv.org/html/2603.01919v3 "Real Money, Fake Models"
[P4]: https://arxiv.org/html/2604.08407v1 "Your Agent Is Mine"
[P5]: https://arxiv.org/abs/2306.07899 "Artificial Artificial Artificial Intelligence"
[R1]: https://aws.amazon.com/startups/credits/ "AWS Activate Credits"
[R2]: https://www.thepaper.cn/newsDetail_forward_33514302 "The Paper contributor report on relay economics and enforcement"
[R3]: https://36kr.com/p/3858424614163715 "36Kr relay reporting"
[R4]: https://www.theregister.com/software/2026/04/06/anthropic-closes-door-on-subscription-use-of-openclaw/5222854 "The Register, April billing change with Anthropic statement"
[R5]: https://support.claude.com/en/articles/9876003-why-is-claude-api-usage-billed-separately-from-my-paid-claude-plan "Anthropic help center on separate API billing"
[J1]: https://www.justice.gov/opa/pr/us-citizens-and-chinese-nationals-arrested-exporting-artificial-intelligence-technology "DOJ, Janford Realtor"
[J2]: https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network "DOJ, Operation Gatekeeper"
[J3]: https://www.justice.gov/usao-cdca/pr/san-gabriel-man-arrested-federal-charges-alleging-he-smuggled-china-more-300-million "DOJ, Earthmade Computer"
[J4]: https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence "DOJ, March initial charging release"
[J5]: https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china "DOJ, December superseding indictment release"
[J6]: https://www.justice.gov/opa/media/1476076/dl?inline= "United States v. Liaw et al., superseding indictment"
[J7]: https://www.ft.com/content/6f806f6e-61c1-4b8d-9694-90d7328a7b54 "Financial Times, July 2025 chip diversion investigation"
[J8]: https://finance.yahoo.com/news/explainer-china-got-access-nvidias-193901126.html "Reuters, physical and remote compute access"
[J9]: https://www.bloomberg.com/news/articles/2026-11-27/nvidia-blackwell-chips-turn-up-at-china-site-tied-to-alice-huang "Bloomberg, Blackwell equipment at Shanghai data center"
[J10]: https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm "91 FR 74970, Addressing Remote Access to Advanced Semiconductors"
[J11]: https://www.investing.com/news/economy-news/exclusivechina-taps-us-ai-models-train-homegrown-rivals-chip-curbs-bite-5031568 "Reuters, Chinese model distillation and chip curbs"
[J12]: https://www.investing.com/news/economy-news/exclusivemegaspeed-records-reveal-13-billion-in-nvidia-deals-with-alibaba-unit-inspurlinked-supplier-5057640 "Reuters, Megaspeed records, 1 December 2026"
[J13]: https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-CEO-Transition/ "Nvidia, CEO transition press release, 12 November 2026"
[J14]: https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director "Nvidia, Board reinstates Jensen Huang press release, 23 November 2026"
[J15]: https://www.mha.gov.sg/media-room/newsroom/singapore-investigations-into-alice-huang-huang-le-and-megaspeed-international-pte-ltd/ "Singapore Ministry of Home Affairs, investigations into Alice Huang and Megaspeed International"
[W1]: https://www.404media.co/people-training-openais-ai-fired-for-using-ai-to-train-the-ai/ "404 Media, contractor removals"
[W2]: https://www.newscientist.com/article/2531050-people-training-new-ai-models-admit-they-just-get-chatbots-to-do-it/ "New Scientist, worker accounts of chatbot use"
[W3]: https://www.inc.com/sam-blum/exclusive-scale-ais-spam-security-woes-while-serving-google/91205895 "Inc., Scale AI quality-control investigation"
[W4]: https://www.businessinsider.com/ai-training-account-selling-market-scam-scale-surge-mercor-facebook-2025-12 "Business Insider, AI training account resale"
[W5]: https://scale.com/blog/scale-ai-announces-next-phase-of-company-evolution "Scale AI, Meta investment announcement"
[W6]: https://www.investing.com/news/stock-market-news/exclusivegoogle-scale-ais-largest-customer-plans-split-after-meta-deal-sources-say-4095811 "Reuters, Google plans split with Scale AI"
[W7]: https://www.theinformation.com/articles/little-known-startup-surged-past-scale-ai-without-investors "The Information, Surge AI and overlapping customers"
[W8]: https://www.chinatalk.media/p/the-us-is-selling-rl-environments "ChinaTalk, Piggybacking to the Frontier"
[W9]: https://www.forbes.com/sites/annatong/2026/08/05/silicon-valleys-other-china-problem-its-training-their-ai/ "Anna Tong, Forbes investigation on data suppliers"
[W10]: https://www.mercor.com/resources/experts/remote-ai-training-projects/ "Mercor, December 2026 job listings and pay analysis"
[W11]: https://app.outlier.ai/opportunities?category=pod%3Acoder "Outlier coding listings and network count"
[W12]: https://newsletter.semianalysis.com/p/rl-environments-and-rl-for-science "SemiAnalysis, RL environments and RL for science, 6 January 2026"
