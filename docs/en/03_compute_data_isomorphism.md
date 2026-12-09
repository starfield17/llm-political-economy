# 03 · Compute–Data Structural Isomorphism: Why Silicon Smuggling and Token Arbitrage Share One Blueprint

> *Part 3 of LLM Political Economy · [中文版](../zh/03_compute_data_isomorphism.md) · Prev: [02 · Four Interlocking Data Conduits](02_four_data_conduits.md) · Next: [04 · Institutional Risk & The Porous-Wall Paradox](04_porous_wall_paradox.md)*

![Compute Enforcement Timeline and Four-Chain Structural Isomorphism](../../figures/fig3_compute_data_isomorphism.png)

---

### 1. Why GPU Diversion and Model Distillation Belong on the Same Ledger

Semiconductor export controls usually live in hardware trade columns; API distillation and data labeling live in AI research threads. People treat them like separate universes.

Place the US Department of Justice (DOJ) indictments and Bureau of Industry and Security (BIS) rules from late 2025 through 8 December 2026 directly beside Chapter 2's data and API ledgers, and two deep couplings jump off the page: **structural isomorphism in how intermediaries organize**, and **causal feedback in how compute scarcity reshapes data demand.**

---

### 2. The Hard Compute Record: Four DOJ Prosecutions & BIS's Remote Access Rule

Start with primary federal records `[T1]`, preserving the legal distinction between guilty pleas and criminal allegations pending adjudication:

| Case & Release Date | Verified Record (Allegations or Guilty Plea) | Scale | Grade |
| :--- | :--- | :--- | :---: |
| **Janford Realtor LLC** *(20 Nov 2025)* | Four defendants charged with using nominal US buyers and transshipping via Malaysia and Thailand. Prosecutors allege `400` Nvidia A100 GPUs shipped to China (Oct 2024–Jan 2025), while attempted exports of `10` HPE H100 systems and `50` H200 GPUs were disrupted. | `400` A100s shipped; `>US$3.89M` in alleged China wires | `[T1]` |
| **Operation Gatekeeper / Hao Global** *(8 Dec 2025)* | Alan Hao Hsu and Hao Global LLC **pleaded guilty on 10 October 2025** to exporting and attempting to export H100/H200 GPUs via Hong Kong and Southeast Asia using falsified documentation (Oct 2024–May 2025). Benlin Yuan and Fanyue Gong were charged separately. | **≥US$160M** exported & attempted; `>US$50M` in China wires and seized assets/cash | `[T1]` |
| **Earthmade Computer** *(1 Oct 2026)* | Greg Lui charged with diverting restricted GPU servers via Malaysia and Singapore; two Malaysian shipping firms allegedly wired `>US$176M` (Jan–Oct 2024), alongside an invoiced batch of `27` servers at `~US$7.614M`. | **>US$300M** alleged diversion | `[T1]` |
| **Supermicro / Megaspeed** *(19 Mar 2026 initial; **8 Dec 2026 superseding**)* | March release alleges a nominal buyer purchased **~US$2.5B** in US servers (2024–2025), with **at least ~US$510M** diverted to China (late Apr–mid May 2025) using third-country nominal end users and non-functional ***"dummy" servers*** staged at inspection sites. The **8 December 2026** superseding indictment adds Shuwei "Sam" Shao alongside Supermicro co-founder Wally Liaw and Steven Chang (broker Willy Sun pleaded guilty), alleging procurement for Singapore cloud operator **Megaspeed** including a single order exceeding `1,000` servers. | **~US$2.5B** total purchases; **≥US$510M** alleged diversion | `[T1]` |

Investigative reporting adds broader macro context `[T2]`: the *Financial Times* estimated **`>US$1B`** in restricted Nvidia chips entered China over roughly three months in 2025; *Bloomberg* traced Blackwell servers into a Shanghai data center through corporate and financing records; and *Reuters* documented multi-billion-dollar offshore compute leasing in Southeast Asia alongside **`US$13.3B`** in Megaspeed records tied to an Alibaba unit (without establishing the physical location of every server). Denominator discipline applies strictly here too: **physical inflow estimates, server purchase contracts, and rented cloud capacity overlap and must never be summed.**

To plug the offshore-leasing gap—where labs skip shipping chips and simply rent Southeast Asian clusters remotely—BIS published and implemented its interim final rule *Addressing Remote Access to Advanced Semiconductors* on **19 November 2026** (**`91 FR 74970–74999`**, Document `2026-23529`) `[T1]`:
- Adds destination licensing requirements for specified advanced computing items bound for **Indonesia, Malaysia, Singapore, Thailand, and Brazil**;
- Establishes end-use remote-access controls under **`15 CFR § 744.24`** for single or interconnected data centers exceeding **`12,000,000` aggregate Total Processing Performance (TPP)** serving entities headquartered in, or whose ultimate parent is headquartered in, Macau or Country Group D:5 (with a 90-day transition window for eligible providers).

### Case Study: Megaspeed, Internal Compliance Bypass, and Cross-Jurisdictional Seams

Tracing the primary official record from February 2025 through 8 December 2026 around Singapore cloud operator **Megaspeed International** and its former CEO and controlling stakeholder **Alice Huang (Huang Le / 黄乐)** reveals exactly how paper compliance walls fracture under billion-dollar arbitrage rents:

1. **Internal compliance bypass (Supermicro, February 2025):** Following the December 2026 indictment, Supermicro publicly confirmed it was the unnamed US server manufacturer and stated that Megaspeed had **failed its internal compliance review and been blocked as a direct customer in February 2025** `[T1]/[T2]`. Yet federal prosecutors allege that co-founder Wally Liaw and outside brokers routed billions in hardware around the company's own internal block via shell entities and dummy servers `[T1]`.
2. **The jurisdictional seam (Singapore MHA, February 2025 – 26 February 2026):** Singapore's Police Force (SPF) and Customs launched an independent domestic probe into Megaspeed in **February 2025** over potentially inaccurate server declarations; during a June 2025 US BIS check at Megaspeed where Huang was present, SPF interviewed her and impounded her passport. In **February 2026**, after consulting Singapore's Attorney-General's Chambers (AGC), the Ministry of Home Affairs (MHA) concluded there was **insufficient evidence** to prosecute Huang for server-declaration offenses under Singapore law—and explicitly clarified she was **not investigated for espionage**. Because she knowingly provided inaccurate information downplaying her role in Megaspeed during questioning, police issued a **stern warning**, returned her passport (she departed on **26 February 2026**), and **permanently barred her from re-entering Singapore**, while broader probes into Megaspeed continued `[T1]`. Even a rule-of-law transit hub could not sustain domestic criminal charges on local trade-filing evidence alone; Washington stepped in nine months later via BIS's extraterritorial remote-access rule (19 November) and the SDNY superseding indictment (8 December).
3. **Top-level governance shock (Nvidia, 12–23 November 2026):** On **12 November 2026**—the same day Anthropic's three-tier access rule took effect—Nvidia announced **Jensen Huang's** immediate resignation as President, CEO, and Board Director (naming CFO Colette Kress Interim CEO) following disclosures of personal conduct, including a relationship with Alice Huang amid intense Megaspeed export-control scrutiny `[T1]`. Eleven days later (**23 November 2026**), Nvidia's Board unanimously reinstated Huang after consulting senior US government officials and concluding his return posed no national security risk, returning Kress to CFO `[T1]`, even as congressional hearings, compliance inquiries, and shareholder governance suits continued. Evidentiary restraint matters here: Jensen Huang testified to Congress that he had no knowledge of Megaspeed diverting chips to China, Alice Huang and Megaspeed denied wrongdoing, and Beijing rejected US intelligence allegations. What the verified record unambiguously proves is how billion-dollar arbitrage pressures expose **both corporate channel blind spots and the legal seams between sovereign jurisdictions.**

---

### 3. Structural Isomorphism Across All Four Conduits (Inference)

Lay the four supply chains side by side and one shared architectural skeleton emerges:

| Supply Chain | Scarce Frontier Input | Intermediary Buffer Layer | Strongest Public Evidence | Primary Unobserved Blank |
| :--- | :--- | :--- | :--- | :--- |
| **Restricted Compute** | Frontier GPUs / HBM or cluster runtime | Brokers, nominal end users, offshore cloud leases, dummy servers | DOJ cases (`$160M`, `$300M`, `~$2.5B / $510M`) + BIS `91 FR 74970` | Installed diverted fleet inside China; specific training jobs |
| **Frontier API Relays** | Authenticated frontier inference & CoT | Cloud-credit aggregators, hydra pools, shell proxies, transcript brokers | Anthropic/OpenAI/GTIG telemetry, `AA26-251A`, SEC 424B4 (`5%–7%`), CISPA & UCSB audits | Full relay-market denominator; legitimate vs. training split; checkpoint ingestion |
| **Mainland Data Procurement** | Expert reasoning, rubrics & verifiable RL tasks | Lab-owned platforms, listed vendors, RL startups, 7 NDA bases, multi-tier subcontractors | Haitian Ruisheng & Datatang filings, NDA 7-base metrics, trade reporting | Item-level margin cascade; undetected AI-assisted drafting share |
| **Western Expert Procurement** | Verified domain experts & reusable RL environments | Scale/Outlier, Surge, Mercor oligopoly platforms | EPFL baseline, posted hourly pay, `$14.35B` Meta deal, cheating & account resale, `~$500M` China trade reporting | Per-lab vendor concentration; accepted-item provenance; cross-border invoices |

The commercial physics behind this isomorphism is simple: **wherever steep scarcity meets a regulatory or terms-of-service wall, intermediaries evolve a standardized job—physically and legally decoupling the nominal counterparty from the ultimate beneficiary.**

Compute brokers interpose Malaysian and Singaporean shell firms between US server OEMs and Chinese data centers. API relay pools interpose Singapore/Japan nodes and 20,000 fraudulent accounts between frontier endpoints and downstream consumers. Multi-tier annotation chains interpose four layers of subcontractors between lab buyers and students drafting answers with chatbots. Western verified-account resale rings use 100+ Facebook groups to turn KYC-verified human identity into a tradable shell.

When enforcement closes one channel—tightening physical inspections or pulling third-party coding harnesses off flat consumer subscriptions—constrained capital does not evaporate. Like fluid under pressure, it flows into the lowest-resistance adjacent channel: offshore leasing, shared proxy pools, and fully legal cross-border RL-environment contracts.

---

### 4. Causal Feedback From Compute Scarcity to External Trajectories (Hypothesis)

Beyond structural isomorphism sits a tighter economic coupling (flagged explicitly as an **unquantified causal hypothesis** under our evidence rules):

In the 2025–2026 reasoning and agentic-RL era, frontier capability gains rely heavily on two inputs: **massive reinforcement-learning rollout compute** and **high-signal verifiable environments / reasoning trajectories**. Those two inputs trade off asymmetrically:
- Discovering long-horizon software-engineering, kernel, or multi-step reasoning policies from scratch via pure RL burns vast inference compute and HBM bandwidth;
- When export controls, smuggling premiums, and offshore-leasing friction raise the effective unit price of frontier GPU/HBM hours, every wasted rollout becomes sharply more expensive;
- Consequently, **buying pre-validated RL environments and expert trajectories legally from US vendors** (~$500M/yr) and **harvesting teacher CoT traces or automated grading via gray-market APIs** (Anthropic's offline replay and cleaning cases) execute the exact same economic substitution: **trading external, pre-distilled high-density signal for scarce domestic trial-and-error compute.**

Reporting by *Reuters* and *ChinaTalk* independently points to this exact incentive `[T2]`. Public records cannot measure the marginal elasticity—how many extra RL environments or API exchanges a given lab buys for every 10% jump in compute cost. Still, placing both ledgers on the same desk makes one policy reality impossible to ignore: **tightening the compute wall directly raises osmotic pressure on the data and API walls.** Treating hardware export controls and API/data governance as independent policy silos guarantees leaks.
