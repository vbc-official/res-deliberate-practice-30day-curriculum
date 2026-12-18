#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
