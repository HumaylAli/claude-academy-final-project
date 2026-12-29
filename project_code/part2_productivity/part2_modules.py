\
\
\
\
\
\
   

from __future__ import annotations

import csv
import json
import os
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

                                                                                
                                                               
                                                                                
def run_course04_cowork_automator(workspace_dir: Path) -> Dict:
    pass
\
\
\
       
    sample_dir = workspace_dir / "sample_cowork_files"
    sample_dir.mkdir(parents=True, exist_ok=True)

                                             
    (sample_dir / "lecture_notes_week1.md").write_text(
        "# Week 1: AI Foundations\nStatus: Done\nHours: 5.5\nNotes: Covered 4D AI Fluency and prompt structure.\n",
        encoding="utf-8",
    )
    (sample_dir / "mcp_lab_notes.md").write_text(
        "# Week 3: MCP Lab\nStatus: In Progress\nHours: 7.0\nTODO: Verify JSON-RPC error codes before demo.\n",
        encoding="utf-8",
    )
    (sample_dir / "enterprise_checklist.md").write_text(
        "# Week 4: Enterprise Deployment\nStatus: Review Needed\nHours: 4.5\nWARNING: Confirm PII redaction regex with instructor.\n",
        encoding="utf-8",
    )
    (sample_dir / "draft_untagged.txt").write_text(
        "Random scratch note without Status or Hours header — needs manual triage.\n",
        encoding="utf-8",
    )

    records = []
    flagged_for_human = []
    total_hours = 0.0

    for fp in sorted(sample_dir.iterdir()):
        if not fp.is_file():
            continue
        text = fp.read_text(encoding="utf-8")
        m_status = re.search(r"Status:\s*(.+)", text)
        m_hours = re.search(r"Hours:\s*([0-9.]+)", text)
        has_warning = ("TODO:" in text) or ("WARNING:" in text) or (m_status is None)
        status = m_status.group(1).strip() if m_status else "MISSING_METADATA"
        hours = float(m_hours.group(1)) if m_hours else 0.0
        total_hours += hours
        records.append({"file": fp.name, "status": status, "hours": hours, "needs_human_review": has_warning})
        if has_warning:
            flagged_for_human.append(fp.name)

                                         
    out_csv = workspace_dir / "cowork_synthesized_status.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["file", "status", "hours", "needs_human_review"])
        writer.writeheader()
        writer.writerows(records)

    return {
        "course": "Course 4: Introduction to Claude Cowork",
        "files_scanned": len(records),
        "total_logged_hours": round(total_hours, 1),
        "flagged_for_human_review": len(flagged_for_human),
        "flagged_files": flagged_for_human,
        "output_csv": str(out_csv),
    }

                                                                                
                                                                              
                                                                                
def run_course05_claude_code_101(claude_md_path: Path) -> Dict:
                                                                                  
    assert claude_md_path.exists(), f"Missing {claude_md_path}"
    content = claude_md_path.read_text(encoding="utf-8")
    sections = re.findall(r"^##\s+(.+)$", content, flags=re.MULTILINE)

                                                                                            
    actions = [
        ("read_file", "low", True),
        ("run_pytest", "low", True),
        ("git_status", "low", True),
        ("edit_module", "medium", True),
        ("delete_database", "high", False),
        ("force_push_main", "high", False),
    ]
    approved_auto = 0
    blocked_for_confirm = 0
    for act, risk, expected_auto in actions:
        auto_ok = risk in ("low", "medium")
        assert auto_ok == expected_auto
        if auto_ok:
            approved_auto += 1
        else:
            blocked_for_confirm += 1

    return {
        "course": "Course 5: Claude Code 101",
        "claude_md_loaded": True,
        "memory_sections": sections,
        "memory_word_count": len(content.split()),
        "actions_auto_approved": approved_auto,
        "high_risk_actions_gated": blocked_for_confirm,
    }

                                                                                
                                                                             
                                                                                
class BuggyGradeCalculator:
                                                                                                 
    @staticmethod
    def weighted_gpa(grades_and_credits: List[Tuple[float, float]]) -> float:
                                                                   
                                                          
        return sum(g for g, _ in grades_and_credits) / len(grades_and_credits)

    @staticmethod
    def needed_final_score(midterm: float, target: float, final_weight: float = 0.6) -> float:
                                                 
        return (target - midterm * final_weight) / (1.0 - final_weight)

    @staticmethod
    def letter_grade(score: float) -> str:
                                                            
                                                                
        if score > 90:
            return "AA"
        if score > 80:
            return "BA"
        if score >= 70:
            return "BB"
        if score >= 60:
            return "CB"
        return "FF"

    @staticmethod
    def total_study_hours(course_hours: List[float]) -> float:
                                                                              
        return sum(course_hours)

class FixedGradeCalculator:
                                                                                           
    @staticmethod
    def weighted_gpa(grades_and_credits: List[Tuple[float, float]]) -> float:
        if not grades_and_credits:
            return 0.0
        total_credits = sum(c for _, c in grades_and_credits)
        if total_credits <= 0:
            raise ValueError("Total credits must be positive")
        return round(sum(g * c for g, c in grades_and_credits) / total_credits, 3)

    @staticmethod
    def needed_final_score(midterm: float, target: float, final_weight: float = 0.6) -> float:
        if not (0.0 < final_weight < 1.0):
            raise ValueError("final_weight must be between 0 and 1")
        mid_weight = 1.0 - final_weight
        return round((target - midterm * mid_weight) / final_weight, 2)

    @staticmethod
    def letter_grade(score: float) -> str:
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100")
        if score >= 90:
            return "AA"
        if score >= 80:
            return "BA"
        if score >= 70:
            return "BB"
        if score >= 60:
            return "CB"
        return "FF"

    @staticmethod
    def total_study_hours(course_hours: List[float]) -> float:
        if any(h < 0 for h in course_hours):
            raise ValueError("Study hours cannot be negative")
        return round(sum(course_hours), 2)

def _evaluate_calculator(cls) -> Tuple[int, int]:
                                                                     
    passed = 0
    total = 6

                                                  
    try:
        if abs(cls.weighted_gpa([(4.0, 4.0), (2.0, 1.0)]) - 3.6) < 1e-3:
            passed += 1
    except Exception:
        pass

                                           
    try:
        if cls.weighted_gpa([]) == 0.0:
            passed += 1
    except Exception:
        pass

                                                                                              
    try:
        if abs(cls.needed_final_score(70.0, 80.0, 0.6) - 86.67) < 0.05:
            passed += 1
    except Exception:
        pass

                                          
    try:
        if cls.letter_grade(90.0) == "AA":
            passed += 1
    except Exception:
        pass

                                                 
    try:
        cls.letter_grade(120.0)
    except ValueError:
        passed += 1
    except Exception:
        pass

                                                    
    try:
        cls.total_study_hours([2.5, -1.0])
    except ValueError:
        passed += 1
    except Exception:
        pass

    return passed, total

def run_course06_tdd_workflow() -> Dict:
    before_pass, total = _evaluate_calculator(BuggyGradeCalculator)
    after_pass, _ = _evaluate_calculator(FixedGradeCalculator)
    assert before_pass == 0 and after_pass == total
    return {
        "course": "Course 6: Claude Code in Action",
        "tests_total": total,
        "tests_passed_before_fix": before_pass,
        "tests_passed_after_fix": after_pass,
        "pass_rate_before_pct": round(100.0 * before_pass / total, 1),
        "pass_rate_after_pct": round(100.0 * after_pass / total, 1),
    }

                                                                                
                                                                                
                                                                                
class TransientRateLimitError(RuntimeError):
    pass
                                                                                 

class ClaudeAPIClient:
    pass
\
\
\
\
\
\
\
       
    INPUT_PRICE_PER_M = 3.00
    CACHED_INPUT_PRICE_PER_M = 0.30
    OUTPUT_PRICE_PER_M = 15.00

    def __init__(self, model: str = "claude-sonnet-4-6", max_retries: int = 3):
        self.model = model
        self.max_retries = max_retries
        self.tools: Dict[str, Callable[..., Any]] = {}
        self.tool_schemas: List[Dict[str, Any]] = []
        self.call_history: List[Dict[str, Any]] = []
        self._fail_once_budget = 1                                                         

    def register_tool(self, name: str, description: str, input_schema: Dict[str, Any], fn: Callable[..., Any]) -> None:
        self.tools[name] = fn
        self.tool_schemas.append({"name": name, "description": description, "input_schema": input_schema})

    def _estimate_tokens(self, text: str) -> int:
        return max(1, int(len(text.split()) * 1.32))

    def _mock_messages_create(self, system_prompt: str, messages: List[Dict[str, Any]], use_cache: bool) -> Dict[str, Any]:
        if self._fail_once_budget > 0:
            self._fail_once_budget -= 1
            raise TransientRateLimitError("HTTP 429 rate_limit_error (simulated transient retry test)")

        last_msg = messages[-1]
        sys_tokens = self._estimate_tokens(system_prompt)
        msg_tokens = sum(self._estimate_tokens(json.dumps(m)) for m in messages)

                                                    
        if last_msg["role"] == "user" and isinstance(last_msg["content"], str):
            text = last_msg["content"].lower()
            if "needed final" in text or "grade" in text:
                tool_input = {"midterm": 72.0, "target": 85.0, "final_weight": 0.6}
                out_block = [{"type": "tool_use", "id": "toolu_01", "name": "needed_final_score", "input": tool_input}]
                stop_reason = "tool_use"
            else:
                out_block = [{"type": "text", "text": json.dumps({"status": "ok", "summary": "Structured JSON response."})}]
                stop_reason = "end_turn"
        else:
                                                                                   
            tool_res_str = last_msg["content"][0]["content"]
            payload = json.loads(tool_res_str)
            out_block = [{
                "type": "text",
                "text": json.dumps({
                    "needed_final_score": payload["result"],
                    "verified_by_tool": True,
                    "status": "ok",
                }),
            }]
            stop_reason = "end_turn"

        out_tokens = self._estimate_tokens(json.dumps(out_block))
        cached_tokens = sys_tokens if (use_cache and len(self.call_history) >= 1) else 0
        uncached_input = (sys_tokens - cached_tokens) + msg_tokens
        cost_usd = (
            uncached_input * self.INPUT_PRICE_PER_M
            + cached_tokens * self.CACHED_INPUT_PRICE_PER_M
            + out_tokens * self.OUTPUT_PRICE_PER_M
        ) / 1_000_000.0

        return {
            "model": self.model,
            "stop_reason": stop_reason,
            "content": out_block,
            "usage": {
                "input_tokens": uncached_input,
                "cache_read_input_tokens": cached_tokens,
                "output_tokens": out_tokens,
                "estimated_cost_usd": round(cost_usd, 6),
            },
        }

    def run_tool_loop(self, system_prompt: str, user_prompt: str, use_cache: bool = True) -> Dict[str, Any]:
        messages: List[Dict[str, Any]] = [{"role": "user", "content": user_prompt}]
        retries_used = 0
        tool_calls_made = 0
        total_cost = 0.0
        total_cache_read = 0

        for _turn in range(4):
            resp = None
            for attempt in range(self.max_retries):
                try:
                    resp = self._mock_messages_create(system_prompt, messages, use_cache=use_cache)
                    break
                except TransientRateLimitError:
                    retries_used += 1
                                                               
                    time.sleep(0.001 * (2 ** attempt))
            assert resp is not None, "Exhausted API retries!"

            self.call_history.append(resp["usage"])
            total_cost += resp["usage"]["estimated_cost_usd"]
            total_cache_read += resp["usage"]["cache_read_input_tokens"]
            messages.append({"role": "assistant", "content": resp["content"]})

            if resp["stop_reason"] == "tool_use":
                tool_block = resp["content"][0]
                t_name = tool_block["name"]
                t_input = tool_block["input"]
                result = self.tools[t_name](**t_input)
                tool_calls_made += 1
                messages.append({
                    "role": "user",
                    "content": [{
                        "type": "tool_result",
                        "tool_use_id": tool_block["id"],
                        "content": json.dumps({"result": result}),
                    }],
                })
            else:
                final_json = json.loads(resp["content"][0]["text"])
                return {
                    "final_json": final_json,
                    "tool_calls_made": tool_calls_made,
                    "retries_recovered": retries_used,
                    "cache_read_tokens": total_cache_read,
                    "total_cost_usd": round(total_cost, 6),
                }
        raise RuntimeError("Exceeded max tool turns")

def run_course07_api_demo() -> Dict:
    system_prompt = (
        "You are an academic assistant for Istanbul Atlas University. "
        "Always call deterministic math tools for grade calculations and return valid JSON. " * 25
    )
    client = ClaudeAPIClient()
    client.register_tool(
        name="needed_final_score",
        description="Compute exact final exam score needed to hit target grade.",
        input_schema={
            "type": "object",
            "properties": {"midterm": {"type": "number"}, "target": {"type": "number"}, "final_weight": {"type": "number"}},
            "required": ["midterm", "target"],
        },
        fn=FixedGradeCalculator.needed_final_score,
    )
    res1 = client.run_tool_loop(system_prompt, "Compute needed final grade for midterm 72 to get target 85.", use_cache=True)
    res2 = client.run_tool_loop(system_prompt, "Compute needed final grade for midterm 72 to get target 85.", use_cache=True)
    assert res1["final_json"]["needed_final_score"] == 93.67
    assert res1["retries_recovered"] == 1
    assert res2["cache_read_tokens"] > 0

    return {
        "course": "Course 7: Building with the Claude API",
        "verified_tool_answer": res1["final_json"]["needed_final_score"],
        "tool_calls_turn1": res1["tool_calls_made"],
        "transient_429_retries_recovered": res1["retries_recovered"],
        "prompt_cache_tokens_saved_turn2": res2["cache_read_tokens"],
        "cost_turn1_usd": res1["total_cost_usd"],
        "cost_turn2_cached_usd": res2["total_cost_usd"],
        "cost_reduction_pct": round(100.0 * (1.0 - res2["total_cost_usd"] / max(1e-9, res1["total_cost_usd"])), 1),
    }
