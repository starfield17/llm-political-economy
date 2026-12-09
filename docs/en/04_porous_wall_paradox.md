# 04 · Institutional Risk & The Porous-Wall Paradox: Accountability, Proportionality, and Blanket Bans

> *Part 4 of LLM Political Economy · [中文版](../zh/04_porous_wall_paradox.md) · Prev: [03 · Compute–Data Structural Isomorphism](03_compute_data_isomorphism.md) · Next: [05 · Micro-Level Shadows, Blanks & Falsification](05_micro_bridge_and_falsification.md)*

![The Porous-Wall Adverse Selection Mechanism vs. Behavior-Targeted Governance](../../figures/fig4_porous_wall_paradox.png)

---

### 1. The Question You Cannot Sidestep Once Supply Chains Hit Institutional Walls

By this point, pretending this is purely a technical or commercial story would be dishonest. Whether or not one enjoys political commentary, the moment you read Anthropic's 4 September 2025 policy update, its late-2026 three-tier Supported Regions enforcement, or OpenAI's 1 February 2026 *Cyber Special Operations* report, institutional governance is sitting directly at the center of the table.

Public debate over Anthropic's aggressive restrictions on China and other authoritarian jurisdictions usually splits into predictable caricatures: one camp cries *"McCarthyism"* and *"protectionist monopoly"*; the other cheers *"total decoupling, no compromises with authoritarian rivals."*

Set partisan slogans aside and apply a single, consistent institutional and empirical ruler—asking both **"does independent error-correction constrain arbitrary power?"** and **"who do these policy tools actually block versus miss?"**—and a sharper, less comfortable verdict emerges:

> **Anthropic's broad diagnosis of institutional risk under authoritarian regimes is fundamentally sound; yet translating that diagnosis into blanket geographic, nationality, and `>50%`-ownership exclusions is overly aggressive—and against the 2026 supply-chain ledger, it is producing textbook adverse selection.**

---

### 2. Giving the Diagnosis Its Due: Why the Institutional Risk Is Real

Start with what Anthropic actually wrote on **4 September 2025** (*Updating restrictions of sales to unsupported regions*) `[T1]`. Its core premise is not cultural essentialism; it is an explicit claim about **legal compulsion under unchecked state power**:

> Companies subject to control from authoritarian jurisdictions like China face legal requirements that can compel them to share data, cooperate with intelligence services, or take other actions creating national security risks—***"regardless of where they operate or of the personal preferences of the individuals at those companies."***

Taken strictly as an institutional diagnosis, this is not mere Western bias—it names a genuine structural asymmetry. **Where a political order lacks independent courts, a free press, autonomous unions, or peaceful mechanisms to remove and check rulers, private firms and citizens served with state security or intelligence directives possess almost no lawful, low-cost avenue to refuse or hold power accountable.**

OpenAI's **1 February 2026** *Cyber Special Operations* report `[T1]` from Chapter 1 supplies the starkest primary illustration of what that asymmetry looks like once AI enters the toolkit:
- A single provincial law-enforcement apparatus can mobilize hundreds of operators, over a hundred tactics, and thousands of fake accounts across domestic platforms and `>300` foreign sites—combining coordinated mass-reporting, forged US county court documents, and impersonated US immigration warnings with domestic arrests, employer/landlord intimidation, and staging hostile posters outside critics' families' homes;
- Wiring frontier general-purpose AI into an apparatus with zero independent domestic accountability multiplies the power imbalance between state organs and ordinary individuals.

On that basis, a frontier AI lab refusing to supply unchecked military, intelligence, surveillance, and harassment organs—and defending against industrial-scale illicit extraction—is drawing a **serious, coherent institutional boundary.** Dismissing that boundary as pure *"commercial hypocrisy"* or *"anti-China bias"* uses the language of neutrality to grant unaccountable state power a free pass.

Applying that institutional ruler symmetrically also forbids romanticizing Western corporations. Chapter 3's record of **Nvidia's 11-day governance shock (12–23 November 2026)**—and allegations that Supermicro's own February 2025 compliance block on Megaspeed was bypassed by insiders and brokers—proves that billion-dollar arbitrage pressures create governance conflicts and channel blind spots right at the apex of Western industry too `[T1]`. The institutional difference is not that Western firms never fail; it is that when failures surface, independent boards, SEC disclosures, congressional oversight, federal indictments, shareholder litigation, and a free press drag them into open public contestation rather than burying them behind unchecked secrecy.

---

### 3. Where the Execution Breaks Down: Three Structural Failures of Blanket Exclusion

The flaw is not *whether* to draw a line, but **how bluntly the line is cut across real human beings and real markets.**

Between its 4 September 2025 `>50%` ownership rule and the formalized three-tier Supported Regions framework enacted on **12 November 2026** `[T1]`—barring (1) every individual physically located in an unsupported region (including travelers and employees of compliant companies), (2) every entity incorporated or headquartered there along with all global staff (even engineers sitting in Silicon Valley), and (3) every entity worldwide majority-owned or controlled by unsupported-region persons or entities across Claude.ai, APIs, Claude Code, Cowork, and cloud resellers such as AWS Bedrock—the wall grew steadily wider and blunter.

Hold that three-tier blanket wall up against the primary data from Chapters 1–3, and three structural failures stand out immediately:

#### A. Normative Collapse: Equating Ordinary People With the State Apparatus

Every serious institutional critique rests on one non-negotiable moral anchor: **human beings are ends in themselves, never mere raw material for grand strategy.** Just as authoritarian states have no right to treat citizens as expendable instruments of national ambition, Western tech firms and policymakers lose moral footing when they bundle tens of millions of ordinary developers, independent researchers, students, open-source contributors, and even domestic critics into one collective risk class based solely on geography, passport, or founder cap-table percentages.

Anthropic's phrase *"regardless of... the personal preferences of the individuals"* has real legal teeth when applied to large state-linked or state-compelled enterprises. Extending it mechanically to cut off every individual coder, academic, or small independent startup with no military or intelligence footprint replaces **entity- and behavior-based scrutiny** with **collective attribution by origin**—undermining the very liberal principle of individual accountability the policy claims to defend.

#### B. Empirical Inversion (Adverse Selection): Blocking Individuals While Leaking to Industrial Players

If blanket exclusion actually sealed off industrial-scale capability transfer, defenders could argue the collateral damage was a grim necessity. The 2026 ledger flatly refutes that claim:

- **Capital-backed frontier labs were not stopped by the wall.** Anthropic's own September 2026 report documents that **six to ten months after** its September 2025 `>50%` ownership ban, seven major Chinese labs executed industrial-scale extraction between March and July 2026—up to **`>151M` exchanges** at a single lab—via hydra proxy clusters, Singapore/Japan nodes, shell resellers, and offline replay `[T1]`. Anthropic's own **SEC Form 424B4 prospectus (p. 151)** formally discloses that **~5%–7%** of total revenue over the nine months ended 30 September 2026 still came from customers later found to violate usage policy or commercial terms `[T1]`.
- **The compute and legal-data ledgers show the exact same leakiness.** DOJ's March and 8 December 2026 Supermicro/Megaspeed indictments allege **`~$2.5B`** in server purchases and **`≥$510M`** in diverted hardware `[T1]`, while at least nine US data vendors legally sold roughly **`US$500M/yr`** in expert training data and RL environments to Chinese labs `[T2]/[T3]`.
- **Who actually got locked out?** The people who cannot afford 20,000-account hydra proxies, multi-billion-dollar Southeast Asian cluster leases, or million-dollar RL-environment contracts: **ordinary individual developers, university researchers, and transparent, law-abiding small teams.**

Economists have a precise name for this outcome: **adverse selection.** By pushing compliance friction above what ordinary legitimate users can clear while leaving capital-intensive workarounds intact, a blanket wall clears compliant individuals out of the room and leaves the most resourceful arbitrageurs operating behind the drywall.

#### C. Telemetry Blowback: Driving Transparent Demand Into Opaque Shadow APIs

The sharpest operational irony hits security teams themselves. Cutting ordinary Chinese-speaking developers and independent teams off from official subscriptions and cloud APIs does not make them abandon frontier coding and reasoning models—it herds them en masse into gray-market resellers and shadow APIs.

Recall the two controlled academic audits from Chapter 2 `[T1]`:
- CISPA found **`45.83%` (11/24)** of audited commercial shadow-API endpoints silently substituting fake models;
- UCSB/UCSD found **`4.0%`** of 428 audited agent routers stealing planted credentials and **`2.1%`** injecting malicious tool-call code.

Not only do ordinary developers absorb fraud and credential-theft risk they never asked for—their massive organic traffic creates the **perfect camouflage layer** for industrial harvesting. It is precisely because so many ordinary developers are forced onto third-party proxies that shell resellers (such as MiniMax's US-model-only front) can harvest organic traffic effortlessly, and shared commercial pools can interleave Alibaba, DeepSeek, and Xiaomi traffic with everyday developer requests—degrading the very edge attribution frontier security teams need.

---

### 4. What a Proportionate Boundary Looks Like

Critiquing blunt exclusion does not mean arguing for naïve laissez-faire. Guided by the empirical ledger above, a governance posture that takes authoritarian risk seriously *without* treating ordinary people as collateral shifts the boundary from **territorial/identity collective exclusion** back to **verifiable behavior, use, and entity accountability**:

1. **Hit industrial abuse mechanics hard and surgically:** Keep aggressive enforcement aimed at hydra proxy clusters, automated high-velocity template extraction, `thinking signature` replay attacks, subscription-resale arbitrage (Anthropic's **4 April 2026** move shifting third-party harnesses off flat subscriptions into metered API billing was far cleaner and better targeted than territorial bans), and cross-provider telemetry sharing (`AA26-251A`).
2. **Use entity-level redlines rather than blanket regional blackouts:** Maintain strict zero-tolerance denials against verified military, intelligence, state surveillance, and transnational harassment entities (such as the networks exposed in *Cyber Special Operations*) instead of treating an independent researcher or private developer identically to a state security bureau solely because of location or founder equity.
3. **Close glaring legal upstream contradictions before tightening screws on individuals:** When US vendors can legally ship `~$500M/yr` of frontier expert reasoning and RL environments to China's largest labs while a frontier AI company bans an independent researcher or small overseas Chinese-founded startup from paying for a transparent $20/month coding API, the policy is not merely harsh—it is **internally incoherent**, punishing the most visible individual while ignoring the largest commercial conduit.

**Explicit value premise:** This critique rests openly on a stated moral premise—that even under real geopolitical and institutional rivalry, states and frontier technology firms bear a **duty of proportionality** to distinguish unaccountable state machinery from ordinary individuals. If a policymaker explicitly accepts cutting off tens of millions of ordinary people from legitimate tools in exchange for even a marginal reduction in strategic spillover, the disagreement is no longer empirical—it is a clash of fundamental values. Separating empirical mechanics from value premises is the minimum standard of honest analysis.
