#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="461"
SKILL_SLUG="res-deliberate-practice-30day-curriculum"
REPO_URL="https://github.com/vbc-official/res-deliberate-practice-30day-curriculum.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Target Skill" "Specific skill and real-world performance standard (e.g., SQL query optimization, technical writing, Python testing)."
  printf '  - %s: %s\n' "Current Baseline" "Honest assessment of current proficiency and known weak spots."
  printf '  - %s: %s\n' "Daily Time Budget" "Available focused minutes per day (e.g., 45-90 minutes) and days per week."
  printf '  - %s: %s\n' "Feedback Mechanisms" "Available tools for verification (automated tests, rubrics, peers, recordings, benchmarks)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sub-skill decomposition map with bottleneck priorities."
  printf '%s\n' "2. [ ] Day-by-day 30-day schedule calibrated to the stated time budget."
  printf '%s\n' "3. [ ] Objective feedback rubric and error-tracking template."
  printf '%s\n' "4. [ ] Day-7, 14, 21 checkpoints and Day-30 capstone evaluation spec."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
