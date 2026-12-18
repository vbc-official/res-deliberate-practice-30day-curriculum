#!/usr/bin/env python3
"""Python runner and input validator for res-deliberate-practice-30day-curriculum."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "461",
  "slug": "res-deliberate-practice-30day-curriculum",
  "title": "Designing 30-Day Deliberate Practice Curricula for Rapid Skill Acquisition",
  "description": "Constructs structured 30-day deliberate practice plans with decomposed sub-skills, targeted drills, immediate feedback loops, and weekly calibration milestones.",
  "category": "Research, Learning & Critical Thinking",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Skill",
      "detail": "Specific skill and real-world performance standard (e.g., SQL query optimization, technical writing, Python testing)."
    },
    {
      "field": "Current Baseline",
      "detail": "Honest assessment of current proficiency and known weak spots."
    },
    {
      "field": "Daily Time Budget",
      "detail": "Available focused minutes per day (e.g., 45-90 minutes) and days per week."
    },
    {
      "field": "Feedback Mechanisms",
      "detail": "Available tools for verification (automated tests, rubrics, peers, recordings, benchmarks)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Decompose the Skill into Sub-Skills",
      "actions": [
        "Identify the 4-6 core sub-skills that drive 80% of real-world performance.",
        "Rank sub-skills by foundational dependency and current personal bottleneck."
      ]
    },
    {
      "stepTitle": "Define Day-30 Capstone Performance Test",
      "actions": [
        "Design a concrete, realistic capstone task that proves mastery at Day 30.",
        "Set objective pass/fail grading criteria before Day 1 begins."
      ]
    },
    {
      "stepTitle": "Structure 4 Progressive Weekly Sprints",
      "actions": [
        "Week 1: Foundational mechanics and high-frequency primitives.",
        "Week 2-3: Targeted drills on weak sub-skills and increasing complexity/time pressure; Week 4: Integrated synthesis and capstone prep."
      ]
    },
    {
      "stepTitle": "Design Daily Micro-Drills and Feedback Loops",
      "actions": [
        "Specify exact daily exercises fitting the user's time budget (avoiding passive reading >20% of session time).",
        "Pair each drill with an immediate self-check rubric, automated validator, or error log."
      ]
    },
    {
      "stepTitle": "Schedule Calibration and Recovery Checkpoints",
      "actions": [
        "Insert weekly mini-assessments (Days 7, 14, 21) to recalibrate difficulty.",
        "Include an error-log review ritual to turn recurring mistakes into targeted drills."
      ]
    }
  ],
  "rules": [
    "80/20 Active Ratio: At least 80% of daily practice time must be active production/drilling; <= 20% passive reading or video.",
    "Single-Focus Drill Rule: Each daily drill targets one primary sub-skill so feedback is unambiguous.",
    "Error-Log Rule: Every recurring error must trigger a dedicated 10-minute corrective micro-drill the next day."
  ],
  "pitfalls": [
    "Calling passive course watching or book reading 'practice' without producing work or testing recall.",
    "Overloading the daily schedule with 3-hour plans that collapse by Day 5.",
    "Practicing only what you are already good at instead of isolating weak sub-skills."
  ],
  "checklist": [
    "Sub-skill decomposition map with bottleneck priorities.",
    "Day-by-day 30-day schedule calibrated to the stated time budget.",
    "Objective feedback rubric and error-tracking template.",
    "Day-7, 14, 21 checkpoints and Day-30 capstone evaluation spec."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
