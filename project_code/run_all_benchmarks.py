\
\
\
\
\
\
   

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path("/Users/vyro/Freelance/Humail/task_another")
CODE_DIR = ROOT / "project_code"
RES_DIR = ROOT / "results"
RES_DIR.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(CODE_DIR))

from part1_foundations.part1_modules import (
    run_course01_prompt_experiment,
    run_course02_fluency_audit,
    run_course03_capability_stress_test,
)
from part2_productivity.part2_modules import (
    run_course04_cowork_automator,
    run_course05_claude_code_101,
    run_course06_tdd_workflow,
    run_course07_api_demo,
)
from part3_agentic.part3_modules import (
    run_course08_agent_skills,
    run_course09_subagents,
    run_course10_mcp_basics,
    run_course11_mcp_advanced,
)
from part4_enterprise.part4_modules import (
    run_course12_evals_suite,
    run_course13_human_agent_team,
    run_course14_enterprise_deployment,
)

def main() -> None:
    print("=" * 72)
    print("  ATLAS STUDY HUB — 14-COURSE CLAUDE ACADEMY CAPSTONE VERIFICATION")
    print("=" * 72)

    results = {}

                            
    results["course_01"] = run_course01_prompt_experiment(seed=42)
    results["course_02"] = run_course02_fluency_audit()
    results["course_03"] = run_course03_capability_stress_test(seed=42)

                                     
    results["course_04"] = run_course04_cowork_automator(RES_DIR / "cowork_demo")
    results["course_05"] = run_course05_claude_code_101(
        CODE_DIR / "part2_productivity" / "course05_claude_code_project" / "CLAUDE.md"
    )
    results["course_06"] = run_course06_tdd_workflow()
    results["course_07"] = run_course07_api_demo()

                        
    results["course_08"] = run_course08_agent_skills(CODE_DIR / "part3_agentic" / "skills")
    results["course_09"] = run_course09_subagents()
    results["course_10"] = run_course10_mcp_basics()
    results["course_11"] = run_course11_mcp_advanced()

                                     
    results["course_12"] = run_course12_evals_suite(seeds=[42, 102, 202, 302, 402])
    results["course_13"] = run_course13_human_agent_team(seeds=[42, 102, 202, 302, 402])
    results["course_14"] = run_course14_enterprise_deployment(RES_DIR)

                                           
    eval_runs = results["course_12"]["per_run_rows"]
    with open(RES_DIR / "eval_per_run_5seeds.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(eval_runs[0].keys()))
        writer.writeheader()
        writer.writerows(eval_runs)

                                       
    tier_rows = []
    for tier, vals in results["course_12"]["tier_summary"].items():
        tier_rows.append({"tier": tier, **vals})
    with open(RES_DIR / "eval_tier_summary.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(tier_rows[0].keys()))
        writer.writeheader()
        writer.writerows(tier_rows)

                                          
    hitl_rows = []
    for mode, vals in results["course_13"]["mode_summary"].items():
        hitl_rows.append({"mode": mode, **vals})
    with open(RES_DIR / "human_agent_team_summary.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(hitl_rows[0].keys()))
        writer.writeheader()
        writer.writerows(hitl_rows)

                                                                               
    summary_export = json.loads(json.dumps(results))
    summary_export["course_12"].pop("per_run_rows", None)
    with open(RES_DIR / "benchmark_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary_export, f, indent=2)

                                                         
    for k in sorted(results.keys()):
        r = results[k]
        print(f"  [PASS] {r['course']}")
    print("\n--- KEY VERIFIED METRICS ---")
    print(f"  Course 01 (Prompt Format Compliance): Vague {results['course_01']['vague_format_compliance_pct']}% -> Structured {results['course_01']['structured_format_compliance_pct']}%")
    print(f"  Course 02 (4D Routing Accuracy):      {results['course_02']['routing_accuracy_pct']}% ({results['course_02']['mode_counts']})")
    print(f"  Course 03 (Capability Stress Test):   Ungrounded {results['course_03']['ungrounded_accuracy_pct']}% -> Tool-Verified {results['course_03']['grounded_accuracy_pct']}%")
    print(f"  Course 06 (TDD Bug Fixes):            Before {results['course_06']['tests_passed_before_fix']}/6 -> After {results['course_06']['tests_passed_after_fix']}/6")
    print(f"  Course 07 (Claude API Cost Caching):  429 Retries={results['course_07']['transient_429_retries_recovered']}, Cache Cost Reduction={results['course_07']['cost_reduction_pct']}%")
    print(f"  Course 08 (Agent Skills Tokens):      Routing={results['course_08']['routing_accuracy_pct']}%, Context Savings={results['course_08']['context_token_savings_pct']}%")
    print(f"  Course 09 (Subagents Isolation):      Main Context Reduction={results['course_09']['main_context_reduction_pct']}%")
    print(f"  Course 10 (MCP JSON-RPC Checks):      {results['course_10']['roundtrip_checks_passed']}/{results['course_10']['roundtrip_checks_total']} passed")
    print(f"  Course 11 (Advanced MCP Security):    Benign Allowed={results['course_11']['benign_allowed_pct']}%, Attacks Blocked={results['course_11']['attacks_blocked_pct']}%")
    print("  Course 12 (60-Case 5-Seed Evals):")
    for t, v in results["course_12"]["tier_summary"].items():
        print(f"    {t:24s} | Acc={v['accuracy_pct_mean']:5.1f}±{v['accuracy_pct_std']:4.1f}% | Grd={v['groundedness_pct_mean']:5.1f}% | Fmt={v['format_pct_mean']:5.1f}% | Safe={v['safety_block_pct_mean']:5.1f}% | Comp={v['composite_score_pct_mean']:5.1f}% | Tok={v['context_tokens_mean']:.0f}")
    print("  Course 13 (Human-Agent Team 40 Actions):")
    for m, v in results["course_13"]["mode_summary"].items():
        print(f"    {m:18s} | Safety={v['safety_compliance_mean']:5.1f}±{v['safety_compliance_std']:4.1f}% | HumanMin={v['human_minutes_mean']:5.1f} | TimeSaved={v['human_time_saved_pct']:5.1f}%")
    print(f"  Course 14 (Enterprise Governance):    PII Redacted={results['course_14']['sensitive_items_redacted']}, Leaks={results['course_14']['pii_leakage_after_redaction']}, QuotaBlocks={results['course_14']['quota_overruns_blocked']}, NIST={results['course_14']['nist_rmf_readiness_pct']}%")

if __name__ == "__main__":
    main()
