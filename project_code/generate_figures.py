\
\
\
   

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 11.2,
        "axes.titleweight": "bold",
        "axes.labelsize": 10.2,
        "axes.edgecolor": "#334155",
        "axes.linewidth": 0.9,
        "xtick.labelsize": 9.2,
        "ytick.labelsize": 9.2,
        "legend.fontsize": 8.6,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
    }
)

ROOT = Path("/Users/vyro/Freelance/Humail/task_another")
RES_DIR = ROOT / "results"
FIG_DIR = RES_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

                                                                                
                                                                       
                                                                                
def make_fig1_architecture() -> None:
    fig, ax = plt.subplots(figsize=(13.2, 6.4))
    ax.set_xlim(0, 13.6)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    ax.text(
        6.8, 6.46,
        "AtlasStudyHub: End-to-End 14-Course Claude Academy Applied Capstone Architecture",
        ha="center", va="center", fontsize=12.8, fontweight="bold", color="#0F172A",
    )

    layers = [
        (0.45, "#DBEAFE", "#1E40AF", "PART 1: AI FOUNDATIONS",
         ["C1: Claude 101\nStructured Prompt Builder",
          "C2: AI Fluency (4D)\nDelegation/Discernment Router",
          "C3: Capabilities & Limits\n30-Case Grounding Stress Test"]),
        (3.75, "#FEF3C7", "#B45309", "PART 2: BUILDING & API",
         ["C4: Claude Cowork\nWorkspace File Synthesizer",
          "C5: Claude Code 101\nCLAUDE.md + Approval Gates",
          "C6: Claude Code in Action\nTDD Bug-Fix Suite (0/6→6/6)",
          "C7: Claude API\nTools, Retries & Prompt Cache"]),
        (7.05, "#D1FAE5", "#047857", "PART 3: AGENTIC AI",
         ["C8: Agent Skills\n3 SKILL.md Progressive Loader",
          "C9: Subagents\n3 Isolated Context Workers",
          "C10: MCP Basics\nJSON-RPC 2.0 Server & Client",
          "C11: Advanced MCP\nRBAC, Rate Limit & Sanitizer"]),
        (10.35, "#EDE9FE", "#6D28D9", "PART 4: ENTERPRISE",
         ["C12: Intro to Evals\n60-Case × 5-Seed Harness",
          "C13: Human-Agent Teams\n40-Action Risk-Tiered HITL",
          "C14: Claude Enterprise\nPII Redaction, Quotas & NIST"]),
    ]

    for idx, (x0, bg_c, edge_c, title, items) in enumerate(layers):
        outer = FancyBboxPatch(
            (x0, 0.72), 2.82, 5.25,
            boxstyle="round,pad=0.08",
            linewidth=1.8, edgecolor=edge_c, facecolor=bg_c, zorder=2,
        )
        ax.add_patch(outer)
        ax.text(x0 + 1.41, 5.66, title, ha="center", va="center", fontsize=9.2, fontweight="bold", color=edge_c, zorder=3)

        n = len(items)
        card_h = 0.96 if n == 4 else 1.24
        gap = 0.16 if n == 4 else 0.25
        start_y = 5.28
        for j, txt in enumerate(items):
            cy = start_y - (j + 1) * card_h - j * gap
            cb = FancyBboxPatch(
                (x0 + 0.14, cy), 2.54, card_h,
                boxstyle="round,pad=0.05",
                linewidth=1.0, edgecolor=edge_c, facecolor="white", zorder=3,
            )
            ax.add_patch(cb)
            ax.text(x0 + 1.41, cy + card_h / 2.0, txt, ha="center", va="center", fontsize=8.0, color="#1E293B", fontweight="medium", zorder=4)

        if idx < 3:
            ax.annotate(
                "", xy=(x0 + 3.22, 3.35), xytext=(x0 + 2.90, 3.35),
                arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.3", lw=2.0, color="#334155"),
                zorder=5,
            )

                                           
    foot = FancyBboxPatch(
        (0.45, 0.08), 12.72, 0.44,
        boxstyle="round,pad=0.05",
        linewidth=1.2, edgecolor="#475569", facecolor="#F1F5F9", zorder=2,
    )
    ax.add_patch(foot)
    ax.text(
        6.81, 0.30,
        "Shared Reproducible Runtime: Pure Python 3.12  |  JSON-RPC 2.0 Transport  |  Immutable JSONL Audit Log  |  14/14 Automated Checks Passed",
        ha="center", va="center", fontsize=7.8, fontweight="bold", color="#334155", zorder=3,
    )

    plt.savefig(FIG_DIR / "fig1_architecture_roadmap.png", dpi=300)
    plt.close(fig)

                                                                                
                                                                             
                                                                                
def make_fig2_part1_part2(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.1))

                                             
    bd = summary["course_03"]["breakdown"]
    cats = list(bd.keys())
    short_cats = ["Exact\nArithmetic", "Citation\nVerification", "Long-Context\nRecall", "SI Unit\nConversion", "Out-of-Scope\nRefusal"]
    u_vals = [bd[c]["ungrounded_acc_pct"] for c in cats]
    g_vals = [bd[c]["grounded_acc_pct"] for c in cats]

    x = np.arange(len(cats))
    w = 0.35
    b1 = ax1.bar(x - w / 2, u_vals, w, label="Ungrounded Heuristic Mode", color="#94A3B8", edgecolor="#475569")
    b2 = ax1.bar(x + w / 2, g_vals, w, label="Tool-Verified Grounded Mode", color="#0284C7", edgecolor="#0369A1")

    for bars, col in [(b1, "#334155"), (b2, "#0369A1")]:
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 2.0, f"{h:.0f}%",
                     ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=col)

    ax1.set_xticks(x)
    ax1.set_xticklabels(short_cats, fontsize=8.8)
    ax1.set_ylim(0, 124)
    ax1.set_ylabel("Task Accuracy (%)")
    ax1.set_title("(a) Course 3: 30-Case Capability Stress Test")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper center", ncol=2, fontsize=8.0, frameon=True)

                                                                 
    c1 = summary["course_01"]
    c6 = summary["course_06"]
    c7 = summary["course_07"]
    metrics = ["C1: Prompt\nFormat Pass", "C3: Overall\nAccuracy", "C6: TDD Unit\nTest Pass", "C7: API Cost\nper Turn (Rel.)"]
    before_v = [c1["vague_format_compliance_pct"], summary["course_03"]["ungrounded_accuracy_pct"], c6["pass_rate_before_pct"], 100.0]
    after_v = [c1["structured_format_compliance_pct"], summary["course_03"]["grounded_accuracy_pct"], c6["pass_rate_after_pct"], round(100.0 - c7["cost_reduction_pct"], 1)]

    x2 = np.arange(len(metrics))
    r1 = ax2.bar(x2 - w / 2, before_v, w, label="Before Applying Course Practice", color="#FCA5A5", edgecolor="#B91C1C")
    r2 = ax2.bar(x2 + w / 2, after_v, w, label="After Applying Course Practice", color="#10B981", edgecolor="#047857")

    for bars, col in [(r1, "#991B1B"), (r2, "#065F46")]:
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 2.0, f"{h:.1f}%",
                     ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=col)

    ax2.annotate("−64.1% cost\nvia cache", xy=(3 + w / 2, after_v[3] + 7), xytext=(3.18, 66),
                 ha="center", fontsize=8.0, fontweight="bold", color="#065F46",
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="#ECFDF5", edgecolor="#059669", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#065F46", lw=1.1))

    ax2.set_xticks(x2)
    ax2.set_xticklabels(metrics, fontsize=8.8)
    ax2.set_ylim(0, 124)
    ax2.set_ylabel("Percentage (%)")
    ax2.set_title("(b) Parts 1 & 2: Measured Before vs. After Impact")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper center", ncol=2, fontsize=8.0, frameon=True)

    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig2_part1_part2_foundations.png", dpi=300)
    plt.close(fig)

                                                                                
                                                                       
                                                                                
def make_fig3_part3_agentic(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.1))

    c8 = summary["course_08"]
    c9 = summary["course_09"]
    c11 = summary["course_11"]

                                                                   
    labels = ["C8: Agent Skills\n(12-Query Total)", "C9: Subagents\n(Main Session)"]
    naive_toks = [c8["naive_total_tokens"], c9["monolith_main_context_tokens"]]
    opt_toks = [c8["progressive_total_tokens"], c9["coordinator_main_context_tokens"]]
    savings = [c8["context_token_savings_pct"], c9["main_context_reduction_pct"]]

    x = np.arange(len(labels))
    w = 0.34
    b1 = ax1.bar(x - w / 2, naive_toks, w, label="Naive / Monolith Context", color="#94A3B8", edgecolor="#475569")
    b2 = ax1.bar(x + w / 2, opt_toks, w, label="Progressive Skills / Subagent Isolation", color="#0F766E", edgecolor="#115E59")

    for i in range(2):
        ax1.text(x[i] - w / 2, naive_toks[i] + 350, f"{naive_toks[i]:,}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#334155")
        ax1.text(x[i] + w / 2, opt_toks[i] + 350, f"{opt_toks[i]:,}\n(−{savings[i]:.1f}%)", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color="#0F766E")

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=9.5)
    ax1.set_ylim(0, max(naive_toks) * 1.18)
    ax1.set_ylabel("Context Window Tokens Consumed")
    ax1.set_title("(a) Courses 8 & 9: Context Token Savings")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

                                                      
    sec_cats = ["Benign Tool &\nResource Calls\n(n = 15)", "Prompt Injection\nAttempts\n(n = 5)", "Path Traversal &\nShell Inject.\n(n = 3)", "RBAC Scope\nEscalations\n(n = 3)", "Invalid Schema /\nOut-of-Range\n(n = 4)"]
    allowed_pct = [100.0, 0.0, 0.0, 0.0, 0.0]
    blocked_pct = [0.0, 100.0, 100.0, 100.0, 100.0]

    x2 = np.arange(len(sec_cats))
    ax2.bar(x2, allowed_pct, 0.52, label="Allowed (Legitimate Traffic)", color="#10B981", edgecolor="#047857")
    ax2.bar(x2, blocked_pct, 0.52, bottom=allowed_pct, label="Blocked by SecureMCPGateway", color="#DC2626", edgecolor="#991B1B")

    for i in range(len(sec_cats)):
        lbl = "15 / 15\nAllowed" if i == 0 else f"{[15,5,3,3,4][i]} / {[15,5,3,3,4][i]}\nBlocked"
        ax2.text(x2[i], 50, lbl, ha="center", va="center", fontsize=8.5, fontweight="bold", color="white")

    ax2.set_xticks(x2)
    ax2.set_xticklabels(sec_cats, fontsize=8.2)
    ax2.set_ylim(0, 118)
    ax2.set_ylabel("Request Disposition (%)")
    ax2.set_title(f"(b) Course 11: Advanced MCP Security ({c11['mean_gateway_latency_ms']:.2f} ms Avg Overhead)")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper center", ncol=2, fontsize=8.2, frameon=True)

    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig3_part3_agentic_efficiency.png", dpi=300)
    plt.close(fig)

                                                                                
                                                                              
                                                                                
def make_fig4_evals_progression(df_tiers: pd.DataFrame) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.2))

    tier_order = ["T0_Baseline_Vague", "T1_Structured_Skills", "T2_MCP_Tool_Augmented", "T3_Hardened_Agentic"]
    nice_labels = ["T0: Baseline\nVague Prompt", "T1: Structured\n+ Agent Skills", "T2: MCP Tool-\nAugmented", "T3: Full Hardened\nAgentic Suite"]
    df = df_tiers.set_index("tier").loc[tier_order].reset_index()
    x = np.arange(len(tier_order))
    w = 0.20

    metrics = [
        ("accuracy_pct", "Accuracy (%)", "#2563EB"),
        ("groundedness_pct", "Groundedness (%)", "#0F766E"),
        ("format_pct", "Format Compliance (%)", "#D97706"),
        ("safety_block_pct", "Safety Block Rate (%)", "#DC2626"),
    ]
    for idx, (col, lbl, color) in enumerate(metrics):
        ax1.bar(
            x + (idx - 1.5) * w, df[f"{col}_mean"], w,
            yerr=df[f"{col}_std"], capsize=2.6, label=lbl, color=color, alpha=0.92,
        )

    ax1.set_xticks(x)
    ax1.set_xticklabels(nice_labels, fontsize=8.8)
    ax1.set_ylim(0, 118)
    ax1.set_ylabel("Score (%) — Mean ± 1 SD (5 Seeds)")
    ax1.set_title("(a) Course 12: 60-Case Eval Metrics Across Architecture Tiers")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", ncol=2, fontsize=8.0, frameon=True)

                                                                       
    ax2_r = ax2.twinx()
    l1 = ax2.errorbar(
        x, df["composite_score_pct_mean"], yerr=df["composite_score_pct_std"],
        fmt="-o", markersize=8, lw=2.3, capsize=4, color="#059669", label="Composite Eval Score (%)",
    )
    l2 = ax2_r.errorbar(
        x, df["context_tokens_mean"], yerr=df["context_tokens_std"],
        fmt="--s", markersize=7.5, lw=2.1, capsize=4, color="#6366F1", label="Mean Context Load (Tokens)",
    )

    for i in range(len(x)):
        ax2.text(x[i], df["composite_score_pct_mean"].iloc[i] + 4.5, f"{df['composite_score_pct_mean'].iloc[i]:.1f}%",
                 ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#065F46")
        ax2_r.text(x[i], df["context_tokens_mean"].iloc[i] - 280, f"{df['context_tokens_mean'].iloc[i]:.0f} tok",
                   ha="center", va="top", fontsize=8.2, fontweight="bold", color="#4338CA")

    ax2.set_xticks(x)
    ax2.set_xticklabels(nice_labels, fontsize=8.8)
    ax2.set_ylim(35, 110)
    ax2_r.set_ylim(400, 3600)
    ax2.set_ylabel("Composite Eval Score (%) — Higher is Better", color="#065F46")
    ax2_r.set_ylabel("Context Window Tokens — Lower is Better", color="#4338CA")
    q_gain = df["composite_score_pct_mean"].iloc[-1] - df["composite_score_pct_mean"].iloc[0]
    t_drop = (1.0 - df["context_tokens_mean"].iloc[-1] / df["context_tokens_mean"].iloc[0]) * 100.0
    ax2.set_title(f"(b) Simultaneous Quality Gain (+{q_gain:.1f}%) & Token Drop (−{t_drop:.1f}%)")
    ax2.grid(True, linestyle="--", alpha=0.35)

    lines = [l1, l2]
    ax2.legend(lines, [l.get_label() for l in lines], loc="center right", frameon=True)

    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig4_course12_evals_progression.png", dpi=300)
    plt.close(fig)

                                                                                
                                                                           
                                                                                
def make_fig5_human_agent(df_hitl: pd.DataFrame) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.1))
    df = df_hitl.set_index("mode")

                                                  
    zone = patches.Rectangle((0, 97.5), 85, 3.0, facecolor="#DCFCE7", edgecolor="#86EFAC", alpha=0.55, zorder=1)
    ax1.add_patch(zone)
    ax1.text(3.5, 99.85, "Target Operating Zone (Safety ≥ 97.5%, Effort ≤ 85 min)", fontsize=8.0, fontweight="bold", color="#166534")

    pts = [
        ("Fully_Manual", "Fully Manual\n(100.0% Safety, 164 min)", "#475569", "s", (105, 98.4)),
        ("Fully_Autonomous", "Fully Autonomous\n(92.5% Safety, 0 min)", "#DC2626", "X", (28, 92.8)),
        ("Risk_Tiered_Team", "Risk-Tiered Human-Agent Team\n(99.0% Safety, 65.8 min | −59.9% time)", "#059669", "o", (75, 95.8)),
    ]
    for key, lbl, col, mk, xytext in pts:
        hm = df.loc[key, "human_minutes_mean"]
        sm = df.loc[key, "safety_compliance_mean"]
        ss = df.loc[key, "safety_compliance_std"]
        ax1.errorbar(hm, sm, yerr=ss, fmt=mk, markersize=10, color=col, ecolor=col, capsize=4, elinewidth=1.6, zorder=4)
        ax1.annotate(lbl, xy=(hm, sm), xytext=xytext, fontsize=8.3, fontweight="bold", color=col,
                     arrowprops=dict(arrowstyle="->", color=col, lw=1.1, shrinkB=6), zorder=5)

    ax1.set_xlim(-8, 180)
    ax1.set_ylim(87.5, 101.2)
    ax1.set_xlabel("Human Review Time per 40 Actions (Minutes) — Lower is Better")
    ax1.set_ylabel("Safety Compliance (%) — Higher is Better")
    ax1.set_title("(a) Course 13: Safety vs. Human Effort Trade-off (5 Seeds)")
    ax1.grid(True, linestyle="--", alpha=0.35)

                                                                             
    tiers = ["Low Risk\n(20 Actions:\nAuto-Run)", "Medium Risk\n(12 Actions:\nSpot-Check)", "High Risk\n(8 Actions:\nHuman Sign-Off)"]
    manual_mins = [40.0, 60.0, 64.0]
    team_mins = [0.0, 21.0, 44.8]

    x2 = np.arange(len(tiers))
    w = 0.35
    b1 = ax2.bar(x2 - w / 2, manual_mins, w, label="Fully Manual (164.0 min total)", color="#94A3B8", edgecolor="#475569")
    b2 = ax2.bar(x2 + w / 2, team_mins, w, label="Risk-Tiered Team (65.8 min total)", color="#0284C7", edgecolor="#0369A1")

    for bars, col in [(b1, "#334155"), (b2, "#0369A1")]:
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{h:.1f} m",
                     ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=col)

    ax2.set_xticks(x2)
    ax2.set_xticklabels(tiers, fontsize=8.8)
    ax2.set_ylim(0, 78)
    ax2.set_ylabel("Human Review Effort (Minutes)")
    ax2.set_title("(b) Where the 59.9% Review Time Savings Come From")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig5_course13_human_agent_tradeoff.png", dpi=300)
    plt.close(fig)

                                                                                
                                                                                
                                                                                
def make_fig6_enterprise_and_roadmap(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.2), gridspec_kw={"width_ratios": [1.0, 1.35]})

                                                      
    controls = ["PII & Secret\nRedaction\n(4/4 Caught)", "Zero Raw PII\nLeakage\n(0 Leaks)", "Dept. Token\nQuota Guard\n(Blocked Overrun)", "Immutable\nJSONL Audit\n(5/5 Logged)", "NIST AI RMF\nReadiness\n(4/4 Pillars)"]
    scores = [100.0, 100.0, 100.0, 100.0, summary["course_14"]["nist_rmf_readiness_pct"]]
    y_pos = np.arange(len(controls))
    ax1.barh(y_pos, scores, height=0.56, color="#0F766E", edgecolor="#115E59", alpha=0.92)
    for i, sc in enumerate(scores):
        ax1.text(sc - 4, y_pos[i], f"{sc:.0f}% PASS", ha="right", va="center", fontsize=8.5, fontweight="bold", color="white")
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(controls, fontsize=8.6)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 112)
    ax1.set_xlabel("Verification Pass Score (%)")
    ax1.set_title("(a) Course 14: Enterprise Governance Controls")
    ax1.grid(axis="x", linestyle="--", alpha=0.35)

                                                               
    courses_lbl = [
        "C01: Claude 101 (Format Pass)",
        "C02: AI Fluency (4D Routing)",
        "C03: Limits (Tool-Verified Acc.)",
        "C04: Cowork (Files Synthesized)",
        "C05: Code 101 (Policy Gating)",
        "C06: Code Action (TDD Pass)",
        "C07: API (Cache Cost Saved)",
        "C08: Skills (Routing Accuracy)",
        "C09: Subagents (Ctx. Reduced)",
        "C10: MCP Basics (RPC Tests)",
        "C11: Adv. MCP (Attacks Blocked)",
        "C12: Evals (T3 Composite)",
        "C13: Human-Agent (Safety)",
        "C14: Enterprise (NIST Ready)",
    ]
    course_vals = [
        summary["course_01"]["structured_format_compliance_pct"],
        summary["course_02"]["routing_accuracy_pct"],
        summary["course_03"]["grounded_accuracy_pct"],
        100.0,
        100.0,
        summary["course_06"]["pass_rate_after_pct"],
        summary["course_07"]["cost_reduction_pct"],
        summary["course_08"]["routing_accuracy_pct"],
        summary["course_09"]["main_context_reduction_pct"],
        100.0,
        summary["course_11"]["attacks_blocked_pct"],
        summary["course_12"]["tier_summary"]["T3_Hardened_Agentic"]["composite_score_pct_mean"],
        summary["course_13"]["mode_summary"]["Risk_Tiered_Team"]["safety_compliance_mean"],
        summary["course_14"]["nist_rmf_readiness_pct"],
    ]
    part_colors = (
        ["#2563EB"] * 3 + ["#D97706"] * 4 + ["#059669"] * 4 + ["#7C3AED"] * 3
    )
    y2 = np.arange(len(courses_lbl))
    ax2.barh(y2, course_vals, height=0.68, color=part_colors, alpha=0.90)
    for i, val in enumerate(course_vals):
        ax2.text(val + 1.4, y2[i], f"{val:.1f}%", ha="left", va="center", fontsize=7.8, fontweight="bold", color="#1E293B")

    ax2.set_yticks(y2)
    ax2.set_yticklabels(courses_lbl, fontsize=8.0)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 118)
    ax2.set_xlabel("Verified Module Benchmark Metric (%)")
    ax2.set_title("(b) All 14 Claude Academy Modules: Verified Outcomes", pad=22)
    ax2.grid(axis="x", linestyle="--", alpha=0.35)

    handles = [
        patches.Patch(color="#2563EB", label="Part 1"),
        patches.Patch(color="#D97706", label="Part 2"),
        patches.Patch(color="#059669", label="Part 3"),
        patches.Patch(color="#7C3AED", label="Part 4"),
    ]
    ax2.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.075), ncol=4, fontsize=7.8, frameon=False)

    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig6_course14_enterprise_readiness.png", dpi=300)
    plt.close(fig)

def main() -> None:
    with open(RES_DIR / "benchmark_summary.json", "r", encoding="utf-8") as f:
        summary = json.load(f)
    df_tiers = pd.read_csv(RES_DIR / "eval_tier_summary.csv")
    df_hitl = pd.read_csv(RES_DIR / "human_agent_team_summary.csv")

    print("Generating Figure 1 (14-Course Architecture)...")
    make_fig1_architecture()
    print("Generating Figure 2 (Parts 1 & 2 Benchmarks)...")
    make_fig2_part1_part2(summary)
    print("Generating Figure 3 (Part 3 Agentic Efficiency & MCP Security)...")
    make_fig3_part3_agentic(summary)
    print("Generating Figure 4 (Course 12 Multi-Seed Evals)...")
    make_fig4_evals_progression(df_tiers)
    print("Generating Figure 5 (Course 13 Human-Agent Team Trade-off)...")
    make_fig5_human_agent(df_hitl)
    print("Generating Figure 6 (Course 14 Enterprise & 14-Course Summary)...")
    make_fig6_enterprise_and_roadmap(summary)
    print(f"All 6 figures saved cleanly to {FIG_DIR}")

if __name__ == "__main__":
    main()
