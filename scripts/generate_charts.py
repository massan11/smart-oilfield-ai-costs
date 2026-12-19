"""Generate publication-grade, neutral research charts for smart-oilfield-ai-costs.

All values are strictly sourced from README.md and data/sources.csv.
Run: python scripts/generate_charts.py
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Editorial neutral palette (colorblind-safe)
BG = "#F8FAFC"
CARD = "#FFFFFF"
INK = "#0F172A"
MUTED = "#475569"
LIGHT_TEXT = "#64748B"
GRID = "#E2E8F0"
BORDER = "#CBD5E1"

C_EQUITY = "#334155"     # Deep slate - corporate equity
C_EPC = "#0F4C81"        # Industrial navy - physical EPC capex
C_HPC = "#2563EB"        # Cobalt - long-term HPC/DC
C_SW = "#0284C7"         # Cerulean - AI software contract
C_IIOT = "#38BDF8"       # Sky - surface IIoT monitoring
C_COST = "#B45309"       # Muted amber - ongoing implementation cost
C_VALUE = "#0F766E"      # Calm teal - reported value/savings
C_VALUE_LIGHT = "#14B8A6"
C_RES = "#6366F1"        # Indigo - exploration balance-sheet upside

plt.rcParams.update({
    "font.family": ["Segoe UI", "Arial", "DejaVu Sans"],
    "text.parse_math": False,
    "axes.edgecolor": BORDER,
    "axes.linewidth": 0.8,
    "figure.facecolor": BG,
    "axes.facecolor": CARD,
    "savefig.facecolor": BG,
    "text.color": INK,
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": INK,
})


def style_axes(ax, grid_axis="x"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid_axis == "x":
        ax.spines["left"].set_color(BORDER)
        ax.spines["bottom"].set_color(BORDER)
        ax.xaxis.grid(True, color=GRID, linewidth=0.8, zorder=0)
        ax.yaxis.grid(False)
    else:
        ax.spines["left"].set_color(BORDER)
        ax.spines["bottom"].set_color(BORDER)
        ax.yaxis.grid(True, color=GRID, linewidth=0.8, zorder=0)
        ax.xaxis.grid(False)
    ax.set_axisbelow(True)


def add_header_footer(fig, title, subtitle, footer):
    fig.text(0.045, 0.945, title, fontsize=15.5, fontweight="bold", color=INK, va="top")
    fig.text(0.045, 0.895, subtitle, fontsize=9.8, color=MUTED, va="top")
    fig.text(0.045, 0.025, footer, fontsize=7.6, color=LIGHT_TEXT, va="bottom")


def chart_commitments_vs_value():
    """Two-panel comparison: Disclosed Commitments vs. Operator-Reported Value."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 6.4), gridspec_kw={"width_ratios": [1.08, 1]})
    fig.subplots_adjust(left=0.20, right=0.96, top=0.79, bottom=0.17, wspace=0.46)

    # Panel A: Disclosed Commitments (sorted ascending for barh top-down)
    labels_a = [
        "Oil India / Kellton\n(77 wells, surface IIoT)",
        "ADNOC / AIQ ENERGYai\n(3-yr AI software, >28 fields)",
        "Petrobras / Elea\n(17-yr, 30 MVA HPC/AI DC)",
        "ADNOC / Jereh\n(EPC ceiling, >2,000 wells)",
        "Saudi Aramco / HUMAIN\n(49% AI equity + assets*)",
    ]
    vals_a = [2.5, 340, 459, 920, 2600]
    colors_a = [C_IIOT, C_SW, C_HPC, C_EPC, C_EQUITY]
    y_a = np.arange(len(labels_a))

    bars_a = ax1.barh(y_a, vals_a, height=0.58, color=colors_a, edgecolor="none", zorder=3)
    # Range whisker for Petrobras/Elea R$2.3B ($418M-$500M)
    ax1.errorbar(459, 2, xerr=[[459 - 418], [500 - 459]], fmt="none", ecolor=INK, elinewidth=1.6, capsize=4, zorder=4)

    text_a = [
        "~$2.5M",
        "$340M",
        "$418M–$500M\n(R$2.3B)",
        "Up to $920M",
        "~$2.6B\n(SAR 9.9B)",
    ]
    for i, (v, txt) in enumerate(zip(vals_a, text_a)):
        offset = 55 if i != 2 else 95
        ax1.text(v + offset, y_a[i], txt, va="center", ha="left", fontsize=8.7, fontweight="bold", color=INK)

    ax1.set_yticks(y_a)
    ax1.set_yticklabels(labels_a, fontsize=8.8)
    ax1.set_xlim(0, 3450)
    ax1.set_xlabel("USD Millions (disclosed headline figure)", fontsize=9, fontweight="bold")
    ax1.set_title("A. Disclosed Capital & Contract Commitments", fontsize=11, fontweight="bold", loc="left", pad=12, color=INK)
    style_axes(ax1, "x")

    # Legend for commitment type
    legend_handles = [
        mpatches.Patch(color=C_EQUITY, label="Corporate equity"),
        mpatches.Patch(color=C_EPC, label="Physical EPC capex"),
        mpatches.Patch(color=C_HPC, label="Long-term HPC/DC"),
        mpatches.Patch(color=C_SW, label="Multi-yr AI contract"),
        mpatches.Patch(color=C_IIOT, label="Surface IIoT"),
    ]
    ax1.legend(handles=legend_handles, loc="lower right", frameon=True, facecolor=CARD,
               edgecolor=GRID, fontsize=7.6, borderpad=0.6)

    # Panel B: Reported Value / Savings Benchmarks
    labels_b = [
        "Equinor\n(2025 alone, 24K sensors)",
        "Equinor\n(Cumulative, 2020–2025)",
        "ADNOC\n(2023 gross value, >30 tools)",
        "Saudi Aramco\n(Reported savings, ~500 cases)",
    ]
    vals_b = [130, 330, 500, 4000]
    colors_b = [C_VALUE_LIGHT, C_VALUE, C_VALUE, C_VALUE]
    y_b = np.arange(len(labels_b))

    ax2.barh(y_b, vals_b, height=0.55, color=colors_b, edgecolor="none", zorder=3)
    text_b = ["$130M", ">$330M", "$500M", "$4.0B"]
    for i, (v, txt) in enumerate(zip(vals_b, text_b)):
        ax2.text(v + 85, y_b[i], txt, va="center", ha="left", fontsize=8.9, fontweight="bold", color=INK)

    ax2.set_yticks(y_b)
    ax2.set_yticklabels(labels_b, fontsize=8.8)
    ax2.set_xlim(0, 5000)
    ax2.set_xlabel("USD Millions (operator-reported; timeframes differ)", fontsize=9, fontweight="bold")
    ax2.set_title("B. Reported Value & Savings Benchmarks", fontsize=11, fontweight="bold", loc="left", pad=12, color=INK)
    style_axes(ax2, "x")

    # Subtle note inside panel B
    ax2.text(0.98, 0.06, "Note: Panel B figures are\noperator-reported; full-cycle\ncapex/opex is not broken out.",
             transform=ax2.transAxes, ha="right", va="bottom", fontsize=7.6, color=MUTED,
             bbox=dict(boxstyle="round,pad=0.45", facecolor="#F1F5F9", edgecolor=BORDER, linewidth=0.7))

    add_header_footer(
        fig,
        "Disclosed Digital Oilfield & AI Commitments vs. Reported Value Benchmarks",
        "Primary announcements and trade-press disclosures (2023–2026). Do not sum directly: horizons, scopes, and accounting bases differ.",
        "Sources: ADNOC, AIQ, Elea Data Centers, Arab News/HUMAIN, Times of India/Business Standard, Equinor, S&P Global, JPT/SPE. "
        "*Aramco/HUMAIN is a corporate AI ecosystem stake, not a single-field EPC contract."
    )

    fig.savefig(OUT_DIR / "disclosed-commitments-vs-value.png", dpi=200)
    plt.close(fig)


def chart_per_well_scope():
    """Unit-cost per well comparison illustrating massive scope dependency."""
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    fig.subplots_adjust(left=0.09, right=0.60, top=0.75, bottom=0.19)

    categories = [
        "Oil India / Kellton\n(Surface IIoT Monitoring)\n77 wells · ~$2.5M total",
        "ADNOC / Jereh\n(Remote Sensing & Operating EPC)\n>2,000 wells · ≤$920M ceiling",
    ]
    values = [32.5, 460.0]  # USD thousands
    colors = [C_IIOT, C_EPC]
    x = np.arange(len(categories))

    bars = ax.bar(x, values, width=0.52, color=colors, zorder=3)
    ax.text(0, 32.5 + 14, "~$32,500\nper well", ha="center", va="bottom", fontsize=11, fontweight="bold", color=INK)
    ax.text(1, 460.0 + 14, "Up to ~$460,000\nper well (ceiling)", ha="center", va="bottom", fontsize=11, fontweight="bold", color=INK)

    # Multiplier annotation arrow
    ax.annotate(
        "~14× higher\nupper bound",
        xy=(0.74, 290), xytext=(0.39, 290),
        ha="center", va="center", fontsize=9.2, fontweight="bold", color=C_EPC,
        arrowprops=dict(arrowstyle="->", color=C_EPC, lw=1.6),
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#EFF6FF", edgecolor="#93C5FD", lw=0.8),
    )

    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=9.2, fontweight="bold")
    ax.set_ylim(0, 565)
    ax.set_ylabel("Derived Cost per Well (USD Thousands)", fontsize=9.5, fontweight="bold")
    style_axes(ax, "y")

    # Scope comparison box on the right side
    panel_x = 0.635
    scope_box = FancyBboxPatch(
        (panel_x, 0.21), 0.33, 0.52,
        boxstyle="round,pad=0.015,rounding_size=0.015",
        facecolor=CARD, edgecolor=BORDER, linewidth=0.9,
        transform=fig.transFigure, clip_on=False
    )
    fig.patches.append(scope_box)
    fig.text(panel_x + 0.015, 0.70, "What Drives the Scope Gap?", fontsize=10.2, fontweight="bold", color=INK, va="top")

    bullets = [
        ("Surface IIoT (~$32.5K/well)", C_IIOT,
         "• 482 sensors, gauges & gateways\n• Solar power & AWS cloud telemetry\n• Monitoring only; manual intervention"),
        ("Full EPC Retrofit (≤$460K/well)", C_EPC,
         "• Remote sensing + well-operating gear\n• Private 5G & autonomous control\n• Field EPC labor & ICV localization\n• Central infrastructure included in cap"),
    ]
    y_pos = 0.63
    for heading, col, body in bullets:
        fig.patches.append(mpatches.Rectangle((panel_x + 0.015, y_pos - 0.016), 0.012, 0.018,
                                              facecolor=col, transform=fig.transFigure, clip_on=False))
        fig.text(panel_x + 0.033, y_pos, heading, fontsize=9, fontweight="bold", color=INK, va="top")
        fig.text(panel_x + 0.018, y_pos - 0.036, body, fontsize=8.0, color=MUTED, va="top", linespacing=1.45)
        y_pos -= 0.21

    add_header_footer(
        fig,
        "Derived Per-Well Digitalization Cost Varies by an Order of Magnitude",
        "Simple arithmetic (headline contract value ÷ reported well count) comparing monitoring-only vs. full EPC operating scope.",
        "Caution: Derived figures are NOT audited unit engineering estimates; ADNOC's contract ceiling covers broader field/ICV scope. "
        "Sources: ADNOC (Nov 2024); Times of India & Business Standard (Jun 2026)."
    )

    fig.savefig(OUT_DIR / "per-well-cost-scope.png", dpi=200)
    plt.close(fig)


def chart_mckinsey_economics():
    """Upstream AI annual cost vs. net value + value concentration (McKinsey Aug 2026)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.7), gridspec_kw={"width_ratios": [1.18, 1]})
    fig.subplots_adjust(left=0.075, right=0.96, top=0.77, bottom=0.19, wspace=0.28)

    # Panel A: Annual Implementation Cost vs Net Value Scenarios
    labels = [
        "Annual\nImplementation\nCost*",
        "Near-Term\nNet Value\n(current tech)",
        "Medium-Term\nNet Value\n(broader adoption)",
        "Full-Potential\nNet Value\n(autonomous)",
        "Exploration\nUpside\n(reserves†)",
    ]
    vals = [30, 65, 125, 230, 35]
    cols = [C_COST, C_VALUE_LIGHT, C_VALUE, C_EPC, C_RES]
    x = np.arange(len(labels))

    bars = ax1.bar(x, vals, width=0.58, color=cols, zorder=3)
    # Dashed divider before Exploration Upside
    ax1.axvline(3.5, color=BORDER, linestyle="--", linewidth=1.1, zorder=2)

    txt = [">$30B/yr", "$65B/yr", "$125B/yr", "$230B/yr", "+$35B/yr"]
    for i, (v, t) in enumerate(zip(vals, txt)):
        ax1.text(x[i], v + 6, t, ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=INK)

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.3, fontweight="bold")
    ax1.set_ylim(0, 278)
    ax1.set_ylabel("USD Billions per Year", fontsize=9.5, fontweight="bold")
    ax1.set_title("A. Annual AI Cost Baseline vs. Net Value Potential", fontsize=10.8, fontweight="bold", loc="left", pad=12)
    style_axes(ax1, "y")

    # Small explanatory tag
    ax1.text(0.02, 0.94, "Net values already deduct\n>$30B/yr in recurring costs*",
             transform=ax1.transAxes, ha="left", va="top", fontsize=7.8, color=C_COST,
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFFBEB", edgecolor="#FCD34D", lw=0.8))

    # Panel B: Concentration across 550+ use cases
    tiers = [
        "Top 10\nuse cases",
        "Top 20\nuse cases",
        "Top ~60\nuse cases",
        "All 550+\nuse cases",
    ]
    shares = [50, 67, 95, 100]
    bar_cols = [C_EPC, C_HPC, C_SW, "#94A3B8"]
    y = np.arange(len(tiers))

    ax2.barh(y, shares, height=0.52, color=bar_cols, zorder=3)
    share_labels = ["~50% (nearly half)", "~67% (two-thirds)", "~95% of value", "100% (~490+ add ~5%)"]
    for i, (v, t) in enumerate(zip(shares, share_labels)):
        pos = v - 3 if v > 80 else v + 2
        ha = "right" if v > 80 else "left"
        col = "#FFFFFF" if v > 80 else INK
        ax2.text(pos, y[i], t, va="center", ha=ha, fontsize=8.5, fontweight="bold", color=col)

    ax2.set_yticks(y)
    ax2.set_yticklabels(tiers, fontsize=8.9, fontweight="bold")
    ax2.set_xlim(0, 108)
    ax2.set_xlabel("Share of Total Identified Upstream AI Value (%)", fontsize=9.2, fontweight="bold")
    ax2.set_title("B. Concentration Play: 550+ Analyzed Use Cases", fontsize=10.8, fontweight="bold", loc="left", pad=12)
    style_axes(ax2, "x")

    add_header_footer(
        fig,
        "Upstream AI Economics: High Ongoing Costs & Extreme Value Concentration",
        "Bottom-up sizing of 550+ AI use cases across upstream oil & gas (McKinsey & Company, August 2026).",
        "*Includes compute, specialized talent, data infrastructure & domain software. †Exploration reserves accretion is balance-sheet value, "
        "separate from annual recurring cash value. Sources: McKinsey & Company (Aug 2026); Oil & Gas Journal (Aug 2026)."
    )

    fig.savefig(OUT_DIR / "mckinsey-upstream-ai-economics.png", dpi=200)
    plt.close(fig)


def chart_cost_stack():
    """Clean 6-layer architectural diagram of Smart Oilfield structural costs."""
    fig, ax = plt.subplots(figsize=(12.2, 6.8))
    fig.subplots_adjust(left=0.03, right=0.97, top=0.84, bottom=0.09)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    layers = [
        ("L6", "Talent, Cybersecurity & Change Management",
         "ML/data engineers · OT/IT security hardening · Workflow redesign & safety guardrails",
         "McKinsey: part of >$30B/yr total", "#475569"),
        ("L5", "AI Models, Domain Software & Vendor Contracts",
         "Subsurface platforms · LLMs & autonomous agentic workflows · Multi-year licenses",
         "AIQ/ADNOC: $340M (3 yrs) · SLB Delfi", "#0284C7"),
        ("L4", "Compute, Cloud & HPC Infrastructure",
         "GPU clusters · Liquid-cooled supercomputers · Dedicated data centers & power supply",
         "Petrobras/Elea: R$2.3B · IEA: >$400B macro", "#2563EB"),
        ("L3", "Data Readiness, Legacy Integration & OSDU",
         "Cleansing, structuring & governing decades of seismic, drilling & maintenance silos",
         "EY: >90% enterprise data unstructured", "#0F766E"),
        ("L2", "Industrial Connectivity, Telemetry & Edge",
         "Private 5G networks · Offshore/satellite backhaul · Secure gateways & edge compute",
         "ADNOC private 5G · Oil India gateways", "#1D4ED8"),
        ("L1", "Physical Field Hardware & EPC Retrofits",
         "Explosion-proof sensors · Gauges & actuators · Solar kits · Hazardous-area EPC labor",
         "ADNOC: ≤$920M (>2K wells) · OIL: 482 devices", "#0F4C81"),
    ]

    # Left vertical spine label
    ax.annotate(
        "", xy=(2.4, 93), xytext=(2.4, 7),
        arrowprops=dict(arrowstyle="<->", color="#64748B", lw=1.6)
    )
    ax.text(1.2, 50, "COMPOUNDING  CAPEX  +  RECURRING  OPEX  LAYERS", rotation=90,
            va="center", ha="center", fontsize=8.0, fontweight="bold", color=MUTED)

    top_y = 82
    h = 12.2
    gap = 2.6

    for i, (code, name, desc, example, col) in enumerate(layers):
        y = top_y - i * (h + gap)
        # Main card
        box = FancyBboxPatch(
            (5.5, y), 90.0, h,
            boxstyle="round,pad=0.3,rounding_size=1.2",
            facecolor=CARD, edgecolor=col, linewidth=1.3, zorder=2
        )
        ax.add_patch(box)

        # Left color badge
        badge = FancyBboxPatch(
            (5.5, y), 7.2, h,
            boxstyle="round,pad=0.3,rounding_size=1.2",
            facecolor=col, edgecolor=col, linewidth=0.5, zorder=3
        )
        ax.add_patch(badge)
        ax.text(9.1, y + h / 2, code, ha="center", va="center", fontsize=11.5, fontweight="bold", color="#FFFFFF", zorder=4)

        # Layer title & description
        ax.text(14.8, y + h * 0.66, name, ha="left", va="center", fontsize=10.6, fontweight="bold", color=INK, zorder=4)
        ax.text(14.8, y + h * 0.28, desc, ha="left", va="center", fontsize=8.5, color=MUTED, zorder=4)

        # Right evidence pill
        pill = FancyBboxPatch(
            (66.5, y + h * 0.20), 27.2, h * 0.60,
            boxstyle="round,pad=0.25,rounding_size=1.0",
            facecolor="#F1F5F9", edgecolor=BORDER, linewidth=0.8, zorder=3
        )
        ax.add_patch(pill)
        ax.text(80.1, y + h / 2, example, ha="center", va="center", fontsize=7.9, fontweight="bold", color=INK, zorder=4)

    add_header_footer(
        fig,
        "The Six-Layer Cost Stack of a Smart Oilfield",
        "AI and digitalization are not one-time software purchases: enterprise value requires sustained investment across physical and digital layers.",
        "Synthesized from repository evidence: ADNOC/Jereh (2024), AIQ/ADNOC (2025), Petrobras/Elea (2025), Oil India/Kellton (2026), "
        "IEA (Apr 2026), EY (May 2026), and McKinsey (Aug 2026)."
    )

    fig.savefig(OUT_DIR / "smart-oilfield-cost-stack.png", dpi=200)
    plt.close(fig)


def chart_macro_ai_context():
    """Macro capital & electricity intensity context (IEA Apr 2026 + market estimates)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.4), gridspec_kw={"width_ratios": [1.15, 1]})
    fig.subplots_adjust(left=0.075, right=0.96, top=0.76, bottom=0.19, wspace=0.28)

    # Panel A: Annual Capital Scale Comparison
    labels_a = [
        "Digital Oilfield\nMarket (2025)*",
        "Digital Oilfield\nMarket (2026)*",
        "5 Tech Hyperscalers\nAI/DC Capex (2025)",
        "5 Tech Hyperscalers\nCapex (2026 proj.†)",
    ]
    vals_a = [30.7, 33.25, 400, 700]
    errs_low = [0.5, 0.65, 0, 0]
    errs_high = [0.5, 0.65, 0, 0]
    cols_a = [C_SW, C_HPC, C_EQUITY, C_COST]
    x_a = np.arange(len(labels_a))

    ax1.bar(x_a, vals_a, width=0.56, color=cols_a, zorder=3)
    ax1.errorbar(x_a[:2], vals_a[:2], yerr=[errs_low[:2], errs_high[:2]],
                 fmt="none", ecolor=INK, elinewidth=1.4, capsize=4, zorder=4)

    txts_a = ["~$30.2–31.2B", "~$32.6–33.9B", ">$400B", "~$700B+\n(+75% YoY)"]
    for i, (v, t) in enumerate(zip(vals_a, txts_a)):
        ax1.text(x_a[i], v + 18, t, ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=INK)

    ax1.set_xticks(x_a)
    ax1.set_xticklabels(labels_a, fontsize=8.4, fontweight="bold")
    ax1.set_ylim(0, 835)
    ax1.set_ylabel("USD Billions per Year", fontsize=9.5, fontweight="bold")
    ax1.set_title("A. Annual Spending Scale: Oilfield Digital vs. Hyperscaler AI", fontsize=10.5, fontweight="bold", loc="left", pad=12)
    style_axes(ax1, "y")

    ax1.text(0.03, 0.94, "Note: Different scopes—plotted\nfor macro capital-intensity context.",
             transform=ax1.transAxes, ha="left", va="top", fontsize=7.6, color=MUTED,
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#F1F5F9", edgecolor=BORDER, lw=0.7))

    # Panel B: Global Data Center Electricity Demand
    years = ["2025\n(Actual)", "2030\n(Projected)"]
    twh = [485, 950]
    x_b = np.arange(len(years))

    ax2.bar(x_b, twh, width=0.46, color=[C_EPC, C_VALUE], zorder=3)
    ax2.text(0, 485 + 22, "~485 TWh\n(+17% YoY)", ha="center", va="bottom", fontsize=10, fontweight="bold", color=INK)
    ax2.text(1, 950 + 22, "~950 TWh\n(nearly 2×)", ha="center", va="bottom", fontsize=10, fontweight="bold", color=INK)

    ax2.annotate(
        "+96% growth\nover 5 years",
        xy=(0.77, 730), xytext=(0.43, 795),
        ha="center", va="center", fontsize=8.6, fontweight="bold", color=C_VALUE,
        arrowprops=dict(arrowstyle="->", color=C_VALUE, lw=1.5),
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#F0FDFA", edgecolor="#5EEAD4", lw=0.8),
    )

    ax2.set_xticks(x_b)
    ax2.set_xticklabels(years, fontsize=9.4, fontweight="bold")
    ax2.set_ylim(0, 1120)
    ax2.set_ylabel("Electricity Demand (TWh / year)", fontsize=9.5, fontweight="bold")
    ax2.set_title("B. Global Data Center Electricity Demand", fontsize=10.5, fontweight="bold", loc="left", pad=12)
    style_axes(ax2, "y")

    add_header_footer(
        fig,
        "Macro Infrastructure Context: AI Capital & Energy Intensity",
        "AI compute expansion surpasses global upstream oil & gas spending and drives sharply rising power demand (IEA, April 2026).",
        "*Commercial market-research estimates (Grand View Research / Fortune BI; lower tier than primary disclosures). "
        "†IEA reports 5 major tech firms exceeded $400B in 2025 with +75% projected in 2026 (implied ~$700B+). Source: IEA (Apr 2026)."
    )

    fig.savefig(OUT_DIR / "macro-ai-capex-and-power.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    chart_commitments_vs_value()
    chart_per_well_scope()
    chart_mckinsey_economics()
    chart_cost_stack()
    chart_macro_ai_context()
    print("Generated 5 charts in:", OUT_DIR)
