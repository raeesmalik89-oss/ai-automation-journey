#!/usr/bin/env bash
# Creates today's learning log from the template.
# Usage:  ./scripts/new-day.sh          (next lesson after the last log)
#         ./scripts/new-day.sh 7        (a specific lesson number, 1-72)
set -euo pipefail
cd "$(dirname "$0")/.."

lessons=scripts/lessons.tsv
today=$(date +%F)

if [[ $# -ge 1 ]]; then
  day=$1
else
  # next lesson = highest lesson number already logged + 1
  last=$(ls daily/ 2>/dev/null | sed -n 's/.*-day-\([0-9]\{2\}\)\.md$/\1/p' | sort -n | tail -1)
  day=$(( 10#${last:-0} + 1 ))
fi

if (( day < 1 || day > 72 )); then
  echo "Lesson number must be 1-72 (got $day). All 72 done? Congratulations!" >&2
  exit 1
fi

IFS=$'\t' read -r _ week concept build dir < <(awk -F'\t' -v d="$day" '$1==d' "$lessons")
file=$(printf 'daily/%s-day-%02d.md' "$today" "$day")

if [[ -e $file ]]; then
  echo "Already exists: $file"
  exit 0
fi

# escape characters that are special in sed replacements
esc() { printf '%s' "$1" | sed -e 's/[\/&|]/\\&/g'; }
sed -e "s|{{DAY}}|$day|" -e "s|{{DATE}}|$today|" -e "s|{{WEEK}}|$week|" \
    -e "s|{{CONCEPT}}|$(esc "$concept")|" -e "s|{{BUILD}}|$(esc "$build")|" \
    -e "s|{{DIR}}|$(esc "$dir")|" templates/daily.md > "$file"

echo "Created $file"
echo "Lesson $day (week $week): $concept"
echo "Build: $build"
echo
echo "When you finish:  git add -A && git commit -m \"Day $day: $concept\" && git push"
