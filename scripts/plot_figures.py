"""Render the five print figures from the frozen LLM Political Economy evidence."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
from matplotlib import font_manager
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT / "data/verified_metrics.json").read_text())
LEDGER = (ROOT / "docs/EVIDENCE_LEDGER.md").read_text()
NAVY, TEAL, RUST, AMBER, SLATE = "#1B365D", "#0F766E", "#C2410C", "#D97706", "#475569"
PAPER, WASH, RULE = "#FCFBF8", "#F1F5F9", "#CBD5E1"
INK = "#172438"
plt.rcParams["text.parse_math"] = False
plt.rcParams["font.family"] = (
    "Inter" if any(f.name == "Inter" for f in font_manager.fontManager.ttflist)
    else "DejaVu Sans"
)


def evidence(fragment):
    """Keep exceptions to the JSON anchored to the ledger's exact wording."""
    if fragment not in LEDGER:
        raise ValueError(f"Missing frozen ledger evidence: {fragment}")
    return fragment


class Plate:
    def __init__(self, number, title, subtitle):
        self.fig = plt.figure(figsize=(10, 12), facecolor=PAPER)
        self.ax = self.fig.add_axes([0, 0, 1, 1], xlim=(0, 100), ylim=(120, 0))
        self.ax.set_axis_off()
        self.labels = []
        self.line(5, 5, 95, 5, NAVY, 2)
        self.t(5, 7, f"LLM POLITICAL ECONOMY  /  FIGURE {number:02}", 13, NAVY, True)
        self.t(5, 11, title, 28, NAVY, True)
        self.t(5, 17.8, subtitle, 14, SLATE)

    def t(self, x, y, s, size=14, color=INK, bold=False, align="left", mid=False):
        label = self.ax.text(x, y, s, fontsize=size * 0.9, color=color, weight="bold" if bold else "normal",
                             ha=align, va="center" if mid else "top", linespacing=1.32, zorder=4)
        self.labels.append(label)

    def line(self, x, y, xx, yy, color=RULE, lw=0.8, style="-"):
        self.ax.plot((x, xx), (y, yy), color=color, lw=lw, linestyle=style, zorder=2)

    def box(self, x, y, w, h, color=WASH, edge="none"):
        self.ax.add_patch(Rectangle((x, y), w, h, fc=color, ec=edge, lw=0.8, zorder=1))

    def dots(self, x, y, color, size=28):
        self.ax.scatter(*np.broadcast_arrays(x, y), s=size, c=color, zorder=3, linewidths=0)

    def arrow(self, x, y, xx, yy, color=SLATE, dashed=False):
        self.ax.add_patch(FancyArrowPatch((x, y), (xx, yy), arrowstyle="-|>", mutation_scale=14,
                                         lw=1.1, color=color, linestyle="--" if dashed else "-",
                                         shrinkA=0, shrinkB=0, zorder=3))

    def panel(self, y, letter, title, tag=""):
        self.line(5, y, 95, y)
        self.box(5, y+1.4, 3.2, 3.2, NAVY)
        self.t(6.6, y+3, letter, 14, "white", True, "center", True)
        self.t(9.6, y+1.5, title, 19, NAVY, True)
        if tag:
            self.t(95, y+2, tag, 11.5, SLATE, align="right")

    def footer(self, first, second):
        self.line(5, 111, 95, 111, NAVY)
        self.t(5, 112.5, first, 11.5, SLATE)
        self.t(5, 115, second, 11.5, SLATE)

    def save(self, name):
        self.fig.set_dpi(300)
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        bounds = []
        for label in self.labels:
            bbox = label.get_window_extent(renderer)
            if not (0 <= bbox.x0 <= bbox.x1 <= self.fig.bbox.width
                    and 0 <= bbox.y0 <= bbox.y1 <= self.fig.bbox.height):
                raise ValueError(f"Clipped text in {name}: {label.get_text()}")
            for prior, prior_bbox in bounds:
                if bbox.intersection(bbox, prior_bbox) is not None:
                    raise ValueError(f"Overlapping text in {name}: {prior.get_text()} {prior_bbox.bounds} / {label.get_text()} {bbox.bounds}")
            bounds.append((label, bbox))
        self.fig.savefig(ROOT / "figures" / f"{name}.png", dpi=300, facecolor=PAPER)
        plt.close(self.fig)


def threat():
    p = Plate(1, "Scale and impact in threat intelligence",
              "Provider disclosures separate measured traffic, operator claims and observed outcomes.")
    p.panel(22, "A", "Anthropic’s September campaign disclosures", "[T1] A1, A9")
    p.t(6, 28, "LAB", 11, SLATE, True)
    p.t(29, 28, "EXCHANGES (MILLIONS, LOG SCALE)", 11, SLATE, True)
    p.t(62, 28, "REPORTED OPERATING MODE", 11, SLATE, True)

    def axis(value):
        return 29 + 27 * np.log10(value / .3) / np.log10(200 / .3)

    for tick in (.3, 1, 3, 10, 30, 100):
        p.line(axis(tick), 31, axis(tick), 48.5)
        p.t(axis(tick), 49, f"{tick:g}", 10, SLATE, align="center")
    for index, item in enumerate(M["anthropic_sept_2026_campaigns"]):
        y = 32.5 + index * 3.35 if index < 5 else 53 + (index-5)*3.35
        value = item["exchanges_min_millions"]
        p.t(6, y, item["lab"] + (" *" if item["shared_pool"] else ""), 13, NAVY, True, mid=True)
        if value is None:
            p.t(29, y, "Undisclosed in Sep", 12, SLATE, mid=True)
        else:
            p.line(axis(.3), y, axis(value), y, TEAL, 3)
            p.dots(axis(value), y, TEAL)
            p.t(axis(value)+1, y, f">{value:g}M", 11.5, TEAL, True, mid=True)
        p.t(62, y, item["mode"], 12, mid=True)
    sec = M["sec_424b4_revenue_share"]
    p.box(5, 59.5, 90, 7.2)
    p.t(7, 60.5, f"{sec['low_pct']:g}%–{sec['high_pct']:g}%", 24, NAVY, True)
    p.t(25, 60.6, "SEC 424B4  /  Share of Anthropic revenue, nine months ended 30 Sep 2026", 13, NAVY, True)
    p.t(25, 63.5, "Customers later found in violation of usage policy or terms. Includes non-distillation violations.", 11.5, SLATE)
    p.panel(69.5, "B", "OpenAI’s Cyber Special Operations case", "[T1] A7 · FEB 2026")
    op = M["openai_cyber_special_ops_2026"]
    p.box(5, 76, 44, 18, WASH)
    p.box(51, 76, 44, 18, "#EAF4F1")
    p.t(7, 77.1, "REPORTED OPERATIONAL SCALE", 11.5, SLATE, True)
    p.t(53, 77.1, "OBSERVED ORGANIC LIFT", 11.5, TEAL, True)
    p.t(7, 80, f">{op['western_posts_claimed_min']:,}", 24, NAVY, True)
    p.t(53, 80, f"<{op['engagement_rate_upper_bound_pct']:g}%", 24, TEAL, True)
    p.t(7, 86, f"posts across >{op['western_platforms_subset_min']} Western platforms", 13)
    p.t(53, 86, f"<{op['posts_over_300_engagements_max']} posts crossed 300 engagements", 13)
    p.t(7, 89, f"Operator claims: {op['province_operators_claimed']} staff in one province\nand >{op['tactics_claimed_min']} tactics", 12, SLATE)
    p.t(53, 89, f"Maximum views: YouTube {op['youtube_max_views']} · Pixiv {op['pixiv_max_views']}", 12, SLATE)
    p.t(5, 96, "HYBRID WORKFLOW DESCRIBED IN OPERATOR LOGS", 11.5, SLATE, True)
    p.box(5, 99, 43, 7.5)
    p.box(52, 99, 43, 7.5)
    p.t(7, 99.8, "Local open-weights bulk", 14, NAVY, True)
    p.t(7, 102.7, " / ".join(op["local_models_claimed"][:2]), 12)
    p.arrow(48.4, 102.8, 51.6, 102.8)
    p.t(54, 99.8, "US frontier ceiling", 14, NAVY, True)
    p.t(54, 102.7, "ChatGPT for polishing", 12)
    p.footer("* Shared-pool overlap makes the plotted campaign lower bounds unsuitable for aggregation.",
             "OpenAI distinguished operator claims from its corroboration. SEC scope has no China-only or lab breakdown.")
    p.save("fig1_threat_intel_landscape")


def supply():
    p = Plate(2, "The economics of data supply",
              "Listed-vendor filings, posted expert rates and controlled audits measure different units.")
    p.panel(21, "A", "Mainland listed vendors diverge", "[T1] D2–D5")
    p.t(6, 27, "●  Haitian Ruisheng", 12, TEAL, True)
    p.t(31, 27, "●  Datatang", 12, RUST, True)
    p.t(95, 27, "FY2025 Datatang figures are restated", 11, SLATE, align="right")
    rows = M["mainland_listed_vendors_rmb_millions"]
    for left, (title, key, maxval, minval) in zip((5, 36, 67), [
        ("Revenue · RMB M", "revenue_m", 420, 0),
        ("Gross margin · %", "gross_margin_pct", 57, 46),
        ("Operating cash flow · RMB M", "ocf_m", 63, 0),
    ]):
        p.box(left, 30.5, 28, 18)
        p.t(left+1, 30.8, title, 12.5, NAVY, True)
        p.t(left+7, 46.1, "FY2025", 10.5, SLATE, align="center")
        p.t(left+21, 46.1, "H1 2026", 10.5, SLATE, align="center")
        for start, color in [(0, TEAL), (2, RUST)]:
            vals = [rows[start][key], rows[start+1][key]]
            ys = [43.1 - (value-minval)/(maxval-minval)*7.3 for value in vals]
            p.line(left+7, ys[0], left+21, ys[1], color, 1.7)
            p.dots([left+7, left+21], ys, color)
            for dx, value, y in zip((7, 21), vals, ys):
                side = -3.05 if (start == 2 or key == "revenue_m") else .55
                if key == "revenue_m" and start == 2:
                    side = .65
                p.t(left+dx, y+side, f"{value:.2f}", 10.5, color, True, "center")
    p.panel(50, "B", "Global expert pay spans a wide range", "[T1] W10–W11 · [T2] D1 · [T3] SELF-REPORT")
    labels = ["Outlier India", "Outlier General", "CN lab direct", "CN PhD", "Mercor overall",
              "Mercor software engineering", "Mercor medical", "Mercor specialty ceiling"]
    start, scale = 35, 47/350
    for tick in (0, 50, 100, 150, 200, 250, 300, 350):
        x = start + tick * scale
        p.line(x, 56, x, 75)
        p.t(x, 75.5, str(tick), 9.5, SLATE, align="center")
    p.t(90, 75.5, "USD/hr", 10.5, SLATE)
    for i, (label, data) in enumerate(zip(labels, M["expert_pay_dispersion_usd_hr"][1:])):
        y = 57+i*2.35
        low, high = data["low"], data["high"]
        color = {"T1": NAVY, "T2": TEAL, "T3": RUST}[data["grade"]]
        p.t(6, y, f"{label}  [{data['grade']}]", 11.5, color, mid=True)
        left, right = start + low*scale, start + high*scale
        p.line(left, y, right, y, color, 2.6, "--" if i == 7 else "-")
        p.dots([right] if i == 7 else [left, right], y, color)
        value = f"${high:g}" if high == low or i == 7 else f"${low:g}–{high:g}"
        p.t(95, y, ("≈" if i in (2, 3) else "") + value, 11.5, color, True, "right", True)
    p.panel(79, "C", "Controlled audits expose distinct failure modes", "[T1] P2–P5")
    labels = ["EPFL · MTurk workers using LLMs", "CISPA · failed model identity",
              "CISPA · major re-check drift", "UCSB/UCSD · credential abuse",
              "UCSB/UCSD · malicious tool code", "Wataoka · recall, GPT-4 preferred",
              "Wataoka · recall, rival preferred"]
    chart_x, chart_w = 39, 40
    for tick in (0, 25, 50, 75, 100):
        x = chart_x + chart_w*tick/100
        p.line(x, 85, x, 104)
        p.t(x, 104.5, f"{tick}%", 9.5, SLATE, align="center")
    for i, (label, row) in enumerate(zip(labels, M["controlled_audits_pct"])):
        y = 86.6 + i*2.55
        val = row["value_pct"]
        color = TEAL if i in (0, 5, 6) else RUST
        p.t(6, y, label, 11.5, mid=True)
        p.box(chart_x, y-.52, chart_w*val/100, 1.04, color)
        if "high_pct" in row:
            high = row["high_pct"]
            p.box(chart_x+chart_w*val/100, y-.52, chart_w*(high-val)/100, 1.04, "#A7CFC7")
            info = f"{val:g}%–{high:g}%"
        elif "numerator" in row:
            fmt = ".2f" if i in (1, 2) else ".1f"
            info = f"{val:{fmt}}%  ({row['numerator']}/{row['denominator']})"
        else:
            info = f"{val:.1f}%"
        p.t(95, y, info, 11.5, color, True, "right", True)
    native = M["expert_pay_dispersion_usd_hr"][3]["native"]
    gap = evidence("0.520")
    p.t(95, 107.5, f"GPT-4 equal-opportunity gap: {gap}", 11.5, TEAL, True, "right")
    judge_sample = M["controlled_audits_pct"][-2]["sample"]
    p.footer(f"CN lab direct: {native}. Listed rates and practitioner self-reports cover different populations.",
             f"FY and H1 are reported periods. Wataoka sample: {judge_sample}. Audit denominators differ.")
    p.save("fig2_data_supply_economics")


def timeline():
    p = Plate(3, "Compute and data share a structure",
              "Enforcement and access changes expose intermediary layers across four supply chains.")
    p.panel(21, "A", "Escalation across policy and markets", "[T1] OFFICIAL  ·  [T3] TRADE ESTIMATE")
    labels = ["Meta–Scale AI investment", "Anthropic >50% ownership rule", "DOJ · Janford Realtor",
              "DOJ · Operation Gatekeeper", "OpenAI · Cyber Special Operations",
              "Singapore MHA · Alice Huang",
              "DOJ · Supermicro / Megaspeed", "Anthropic · third-party harness billing",
              "US-to-China legal data and RL trade", "NSA / FBI / CISA + Anthropic reports",
              "DOJ · Earthmade Computer", "Anthropic 3-tier & Nvidia CEO shock",
              "BIS · remote-access export rule", "DOJ · Supermicro / Megaspeed superseding"]
    rows = M["doj_and_regulatory_timeline"]
    notes = ["Investment announcement", "Unsupported-region majority ownership", "China wires",
             "Exported and attempted · guilty plea", "China law-enforcement influence case",
             "Stern warning · permanent re-entry ban",
             "Initial charges · diverted", "Third-party harnesses move to metered API",
             "All training-data categories", "AA26-251A + September distillation report",
             "Alleged diversion", "Nov 12 resign → Nov 23 board reinstatement",
             "91 FR 74970 / 15 CFR § 744.24", "Server purchases / diverted"]
    for i, before, after in [(0, "$", "B"), (2, ">$", "M"), (3, "≥$", "M"),
                             (6, "≥$", "M"), (8, "≈$", "M/yr"), (10, ">$", "M")]:
        value = rows[i]["usd_millions"] / (1000 if i == 0 else 1)
        notes[i] = f"{before}{value:g}{after} · {notes[i]}"
    notes[-1] = f"≈${rows[-1]['usd_millions']/1000:g}B / ≥${rows[6]['usd_millions']:g}M · {notes[-1]}"
    kinds = {
        "DOJ": ("DOJ / SG enforcement", RUST), "Jurisdictional": ("DOJ / SG enforcement", RUST),
        "Federal": ("Federal export rule", AMBER),
        "Access": ("Access policy / gov.", NAVY), "Threat": ("Threat intelligence", TEAL),
        "Legitimate": ("Legal trade estimate", "#704B8A"), "Western": ("Consolidation", SLATE),
    }
    p.line(20, 28.5, 20, 60.0)
    for i, (row, label, note) in enumerate(zip(rows, labels, notes)):
        y = 28.5+i*2.38
        color = kinds[row["kind"].split()[0]][1]
        p.t(6, y, row["date"], 10.2, SLATE, mid=True)
        p.dots(20, y, color, 34)
        p.t(22, y, label, 11.0, color, True, mid=True)
        p.t(63.5, y, note, 10.3, mid=True)
    legend_items = [
        ("DOJ / SG enforcement", RUST), ("Federal export rule", AMBER),
        ("Access policy / gov.", NAVY), ("Threat intelligence", TEAL),
        ("Legal trade estimate", "#704B8A"), ("Consolidation", SLATE),
    ]
    for i, (label, color) in enumerate(legend_items):
        x, y = 6+30*(i%3), 63.3+2.2*(i//3)
        p.dots(x, y, color)
        p.t(x+1.5, y, label, 10.5, SLATE, mid=True)
    p.panel(69, "B", "Four-chain structural isomorphism", "STRUCTURAL INFERENCE")
    xs = (5, 35.5, 66)
    for x, label in zip(xs, ("SCARCE INPUT", "INTERMEDIARY LAYER", "OBSERVABLE LEAK")):
        p.t(x+1.2, 75, label, 11, SLATE, True)
    chains = [
        ("Restricted compute", "GPU / HBM or runtime", "Brokers and offshore leases", "Custody and remote access",
         "Charged diversion", "DOJ records and BIS rule [T1]"),
        ("Frontier API relays", "Authenticated frontier inference", "Aggregators and transcript brokers", "Access decoupled from customer",
         "Cross-model traffic", "Provider telemetry and audits [T1]"),
        ("Mainland subcontracting", "Expert reasoning and RL tasks", "Listed vendors and subcontractors", "Tiered sourcing",
         "Diverging margins and cash flow", "Issuer filings [T1]"),
        ("Western expert platforms", "Verified experts and RL tasks", "Platforms and shared suppliers", "Licensing and labor intermediation",
         "Undisclosed model assistance", "EPFL audit [T1]"),
    ]
    for i, chain in enumerate(chains):
        y = 77.8+i*5.5
        for j, x in enumerate(xs):
            p.box(x, y, 29, 4.9)
            p.t(x+1.2, y+.35, chain[j*2], 11.2, NAVY, True)
            p.t(x+1.2, y+2.7, chain[j*2+1], 10.5, SLATE)
            if j < 2:
                p.arrow(x+29.1, y+2.45, xs[j+1]-.1, y+2.45)
    p.t(5, 102, "CAUSAL SCARCITY FEEDBACK  /  HYPOTHESIS", 10.5, RUST, True)
    p.t(5, 105.3, "Compute scarcity", 13, NAVY, True)
    p.arrow(24, 106.6, 44, 106.6, RUST, dashed=True)
    p.t(46, 105.3, "External CoT and RL-environment demand", 13, NAVY, True)
    p.footer("Chronological sequence with equal row spacing. DOJ charging figures describe allegations unless adjudicated.",
             "The legal trade estimate covers all data categories. The proposed scarcity effect remains unquantified.")
    p.save("fig3_compute_data_isomorphism")


def wall():
    p = Plate(4, "The porous-wall paradox",
              "Broad access restrictions can shift who gets blocked and what remains visible to providers.")
    p.panel(22, "A", "Adverse selection at the access boundary", "PROPOSED MECHANISM")
    p.t(5, 29, "ACTOR TIER", 11.5, SLATE, True)
    p.t(33, 29, "ACCESS BOUNDARY", 11.5, SLATE, True)
    p.t(58, 29, "OBSERVED ALTERNATIVE CHANNELS", 11.5, SLATE, True)
    for i, (title, sub) in enumerate([
        ("Ordinary developers", "and academics"), ("Mid-market startups", "and small teams"),
        ("Capital-backed", "frontier labs"),
    ]):
        y = 32.5+i*8.2
        p.box(5, y, 22, 7)
        p.t(6.5, y+1, title, 13, NAVY, True)
        p.t(6.5, y+3.7, sub, 12, SLATE)
        p.arrow(27, y+3.5, 33, y+3.5)
    p.box(33, 32.5, 19, 23.4, NAVY)
    p.t(34.5, 34, "Anthropic’s\nthree-tier wall", 14, "white", True)
    ownership = evidence(">50%")
    p.t(34.5, 41.5, f"Physical location\nHQ / global staff\n{ownership} ownership", 12, "white")
    p.arrow(52, 39, 58, 39, RUST)
    p.arrow(52, 51, 58, 51, TEAL)
    p.box(58, 32.5, 37, 11.05, "#FBEEE7")
    p.box(58, 44.8, 37, 11.1, "#EAF4F1")
    p.t(59.5, 33.5, "Collateral shift into shadow APIs", 14, RUST, True)
    fake, _, abuse = M["controlled_audits_pct"][1:4]
    p.t(59.5, 37, f"{fake['value_pct']:.2f}% failed identity checks [T1]\n{abuse['value_pct']:.1f}% abused credentials [T1]", 12)
    p.t(59.5, 45.7, "Capital-backed pathways persist", 14, TEAL, True)
    bound = M["anthropic_sept_2026_campaigns"][0]["exchanges_min_millions"]
    trade = next(row["usd_millions"] for row in M["doj_and_regulatory_timeline"] if row["kind"].startswith("Legitimate"))
    p.t(59.5, 49, f"Hydra pools (>{bound:g}M in Alibaba case) [T1]\nOffshore leases · ≈${trade:g}M/yr legal US trade [T3]", 11.5)
    p.t(5, 59, "The mechanism links published access rules to measured channel risks. User migration remains unmeasured.", 11.5, SLATE)
    p.panel(64, "B", "Two governance approaches", "QUALITATIVE POLICY COMPARISON")
    p.box(24, 70.5, 34, 6.5, "#FBEEE7")
    p.box(59, 70.5, 36, 6.5, "#EAF4F1")
    p.t(25.5, 71.2, "Blanket territorial /\nownership exclusion", 14, RUST, True)
    p.t(60.5, 71.2, "Behavior-, use- and\nentity-targeted governance", 14, TEAL, True)
    matrix = [
        ("State / security\nrisk", "Broad identity and location screens;\ncoverage depends on the match.", "Denial for verified military, intelligence,\nsurveillance and harassment entities."),
        ("Industrial\narbitrage leakage", "Capital can pay for intermediaries\nand use legal upstream supply.", "Focus enforcement on industrial abuse\nand review upstream legal conduits."),
        ("Ordinary-user\ncollateral cost", "Blocks legitimate users and small\nteams alongside high-risk entities.", "Retains direct access for ordinary users\nsubject to use-based controls."),
        ("Edge telemetry\nclarity", "Opaque relay markets can mask\nusers and downstream behavior.", "Preserves direct telemetry where access\ncontinues and shares abuse signals."),
    ]
    for i, (name, left, right) in enumerate(matrix):
        y = 78.4+i*7
        p.line(5, y, 95, y)
        p.t(5, y+.75, name, 12, NAVY, True)
        p.t(25.5, y+.75, left, 11.5)
        p.t(60.5, y+.75, right, 11.5)
    p.footer("Sources: Anthropic access rules and telemetry [A1, G1], controlled endpoint/router audits [P3, P4],",
             "offshore access reporting [J7–J9] and trade estimate [W8, W9]. Legal trade is a separate category from evasion.")
    p.save("fig4_porous_wall_paradox")


def bridge():
    p = Plate(5, "From industry beta to model fingerprints",
              "Public supply-chain evidence motivates tests of the fingerprints measured by llm-osteology.")
    p.panel(22, "A", "Macro evidence and micro measurements", "CORRELATES AND TESTS")
    p.t(6.5, 28.5, "MODEL", 11, SLATE, True)
    p.t(25, 28.5, "MACRO  /  LLM POLITICAL ECONOMY", 11, SLATE, True)
    p.t(62, 28.5, "MICRO  /  LLM-OSTEOLOGY", 11, SLATE, True)
    rows = M["llm_osteology_micro_bridge"]
    zhipu = M["anthropic_sept_2026_campaigns"][3]["exchanges_min_millions"]
    deepseek = M["anthropic_sept_2026_campaigns"][2]["exchanges_min_millions"]
    macro = [f"Zhipu >{zhipu:g}M exchanges [T1]\nClaude grading and trace cleaning",
             f"DeepSeek >{deepseek:g}M exchanges [T1]\nCoding-harness relay",
             "Domestic ZH supply vs Western EN\nRL environments and Opus [T1/T2]",
             "GPT / Claude dominate cited channels\nFuture shift toward Gemini is testable"]
    micro = [
        ("0.7186 EN", "Closest non-Anthropic model to Claude"),
        ("1.431 EN", "Neutral prose misses coding-specific signal"),
        ("r = +0.094", "Bilingual fracture in row correlation"),
        ("97.5% retention", "Gemini Island → falsifiable 2027 test"),
    ]
    for i, (row, source, (metric, result)) in enumerate(zip(rows, macro, micro)):
        if metric.replace("r = ", "") not in row["osteology_finding"]:
            raise ValueError(f"Fingerprint does not match frozen metrics: {metric}")
        y = 32+i*8.15
        p.box(5, y, 90, 7.4, WASH if i%2 == 0 else "#F7F6F1")
        model = ["glm-5.3", "deepseek-\nv4.1-flash", "qwen4-max", "Gemini family"][i]
        p.t(6.5, y+1.15, model, 13, NAVY, True)
        p.t(25, y+1.15, source, 12)
        p.arrow(55, y+3.6, 60, y+3.6, TEAL, dashed=True)
        p.t(62, y+.55, metric, 17, TEAL, True)
        p.t(62, y+4.15, result, 10.7, SLATE)
    p.t(5, 66, "Dashed arrows mark proposed links. The distances and correlations use different measures.", 11.5, SLATE)
    p.panel(71, "B", "Three categories of contamination", "PUBLIC PROOF AND ITS LIMITS")
    cats = [
        ("1  Intentional\n    distillation", "Harvest teacher outputs\nor reasoning traces.",
         "Transfer capability.", "[T1] Coordinated extraction\nand selective training-use\nattribution [A1, A5].\nCheckpoint ingestion\nrequires training manifests."),
        ("2  Undisclosed\n    model-assisted labeling", "Submit chatbot output as\nhuman-authored work.",
         "Conceal assistance.", "[T1] EPFL task-specific audit\n[P5]. [T2] Worker and\nenforcement reports [W1–W3].\nAccepted-corpus prevalence\nremains unmeasured."),
        ("3  Incidental\n    distributional mixing", "Share vendors or use similar\nLLM judging and filters.",
         "Optimize workflows.", "[T1] Controlled self-preference\nexperiments [P1, P2].\n[T2] Shared vendors and RL\nsales [W7, W8].\nCheckpoint contribution\nremains unmeasured."),
    ]
    for i, (title, mechanism, intent, proof) in enumerate(cats):
        x = 5+30.5*i
        p.box(x, 77.3, 29, 32.6, (WASH, "#FBEEE7", "#EAF4F1")[i])
        p.t(x+1.3, 78.2, title, 13.1, (NAVY, RUST, TEAL)[i], True)
        p.t(x+1.3, 84.4, "MECHANISM", 9.5, SLATE, True)
        p.t(x+1.3, 86.45, mechanism, 11.7)
        p.t(x+1.3, 91.35, "INTENT", 9.5, SLATE, True)
        p.t(x+1.3, 93.45, intent, 11.7)
        p.t(x+1.3, 96.2, "VERIFIED PUBLIC EVIDENCE", 9.5, SLATE, True)
        p.t(x+1.3, 98.25, proof, 9.8)
    p.footer("Sources: frozen llm-osteology results and the Master Evidence Ledger. Behavioral proximity is compatible",
             "with all three categories, shared corpora and convergent post-training. The Gemini test is prospective.")
    p.save("fig5_macro_to_micro_bridge")


if __name__ == "__main__":
    (ROOT / "figures").mkdir(exist_ok=True)
    for render in (threat, supply, timeline, wall, bridge):
        render()
