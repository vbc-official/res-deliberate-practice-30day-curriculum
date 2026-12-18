# Designing 30-Day Deliberate Practice Curricula for Rapid Skill Acquisition (Thiết kế giáo trình luyện tập có chủ đích 30 ngày tăng tốc kỹ năng)

> **Category / Danh mục:** Research, Learning & Critical Thinking | **Repository:** `vbc-official/res-deliberate-practice-30day-curriculum` | **License:** MIT

- **EN:** Constructs structured 30-day deliberate practice plans with decomposed sub-skills, targeted drills, immediate feedback loops, and weekly calibration milestones.
- **VI:** **Thiết kế giáo trình luyện tập có chủ đích 30 ngày tăng tốc kỹ năng** - Xây dựng kế hoạch luyện tập có chủ đích trong 30 ngày với kỹ năng con được phân rã, bài tập mục tiêu, vòng phản hồi tức thì và cột mốc hiệu chuẩn hàng tuần.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Designing 30-Day Deliberate Practice Curricula for Rapid Skill Acquisition** (**Thiết kế giáo trình luyện tập có chủ đích 30 ngày tăng tốc kỹ năng**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Mastering a new technical, analytical, communication, or creative skill within a focused 4-week sprint.
- Replacing passive tutorial watching or reading with active, feedback-driven skill building.
- Breaking through an intermediate plateau by isolating and drilling specific weak sub-skills.

**Sample Prompts (EN / VI):**
- *"Use `res-deliberate-practice-30day-curriculum` to execute Designing 30-Day Deliberate Practice Curricula for Rapid Skill Acquisition for my current project."*
- *"Áp dụng skill `res-deliberate-practice-30day-curriculum` (Thiết kế giáo trình luyện tập có chủ đích 30 ngày tăng tốc kỹ năng) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Designing 30-Day Deliberate Practice Curricula for Rapid Skill Acquisition."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Deconstruct Before Practicing: Break the target skill into 4-6 observable sub-skills rather than practicing the whole thing unfocused.
- Edge-of-Ability Stretch: Design daily drills slightly above current competence where errors happen and get corrected.
- Tight Feedback Loops: Every practice session must include an objective check, rubric, test suite, or mentor review.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Skill** | Specific skill and real-world performance standard (e.g., SQL query optimization, technical writing, Python testing). |
| **Current Baseline** | Honest assessment of current proficiency and known weak spots. |
| **Daily Time Budget** | Available focused minutes per day (e.g., 45-90 minutes) and days per week. |
| **Feedback Mechanisms** | Available tools for verification (automated tests, rubrics, peers, recordings, benchmarks). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Skill": "<Specific skill and real-world performance standa>",
  "Current Baseline": "<Honest assessment of current proficiency and kno>",
  "Daily Time Budget": "<Available focused minutes per day (e.g., 45-90 m>",
  "Feedback Mechanisms": "<Available tools for verification (automated test>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Decompose the Skill into Sub-Skills
  - Identify the 4-6 core sub-skills that drive 80% of real-world performance.
  - Rank sub-skills by foundational dependency and current personal bottleneck.

### Step 2: Define Day-30 Capstone Performance Test
  - Design a concrete, realistic capstone task that proves mastery at Day 30.
  - Set objective pass/fail grading criteria before Day 1 begins.

### Step 3: Structure 4 Progressive Weekly Sprints
  - Week 1: Foundational mechanics and high-frequency primitives.
  - Week 2-3: Targeted drills on weak sub-skills and increasing complexity/time pressure; Week 4: Integrated synthesis and capstone prep.

### Step 4: Design Daily Micro-Drills and Feedback Loops
  - Specify exact daily exercises fitting the user's time budget (avoiding passive reading >20% of session time).
  - Pair each drill with an immediate self-check rubric, automated validator, or error log.

### Step 5: Schedule Calibration and Recovery Checkpoints
  - Insert weekly mini-assessments (Days 7, 14, 21) to recalibrate difficulty.
  - Include an error-log review ritual to turn recurring mistakes into targeted drills.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 80/20 Active Ratio: At least 80% of daily practice time must be active production/drilling; <= 20% passive reading or video.
- Single-Focus Drill Rule: Each daily drill targets one primary sub-skill so feedback is unambiguous.
- Error-Log Rule: Every recurring error must trigger a dedicated 10-minute corrective micro-drill the next day.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Calling passive course watching or book reading 'practice' without producing work or testing recall.
- [!] Overloading the daily schedule with 3-hour plans that collapse by Day 5.
- [!] Practicing only what you are already good at instead of isolating weak sub-skills.

### Verification Checklist
- [ ] Sub-skill decomposition map with bottleneck priorities.
- [ ] Day-by-day 30-day schedule calibrated to the stated time budget.
- [ ] Objective feedback rubric and error-tracking template.
- [ ] Day-7, 14, 21 checkpoints and Day-30 capstone evaluation spec.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/res-deliberate-practice-30day-curriculum.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\res-deliberate-practice-30day-curriculum` (Windows) or `~/.gemini/config/plugins/res-deliberate-practice-30day-curriculum` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/res-deliberate-practice-30day-curriculum/` into `.agents/skills/res-deliberate-practice-30day-curriculum` or `.claude/skills/res-deliberate-practice-30day-curriculum`.

### Repository Layout / Cấu trúc tệp
```text
res-deliberate-practice-30day-curriculum/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/res-deliberate-practice-30day-curriculum/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
