#!/usr/bin/env bash
# Membuat label, milestone, dan semua issue dari issues/*.md memakai gh CLI.
# Pakai:  gh auth login   lalu   bash scripts/create_issues.sh
set -euo pipefail
command -v gh >/dev/null || { echo "Pasang GitHub CLI dulu: https://cli.github.com"; exit 1; }

# 1. label (dibaca dari .github/labels.yml, format satu baris per label)
grep -oE 'name: [^,]+, color: "[0-9a-f]+", description: "[^"]+"' .github/labels.yml | while IFS= read -r line; do
  name=$(sed -E 's/name: ([^,]+),.*/\1/' <<<"$line")
  color=$(sed -E 's/.*color: "([0-9a-f]+)".*/\1/' <<<"$line")
  desc=$(sed -E 's/.*description: "([^"]+)".*/\1/' <<<"$line")
  gh label create "$name" --color "$color" --description "$desc" --force
done

# 2. milestone (judul|tenggat)
repo=$(gh repo view --json nameWithOwner -q .nameWithOwner)
while IFS='|' read -r title due; do
  gh api "repos/$repo/milestones" -f title="$title" -f due_on="${due}T23:59:59Z" >/dev/null 2>&1 || true
done < issues/milestones.txt

# 3. issue: baris 1 = judul, baris 2 = label, baris 3 = milestone, sisanya = isi
for f in issues/[A-Z]*.md; do
  title=$(sed -n '1s/^# //p' "$f")
  labels=$(sed -n '2s/^labels: //p' "$f")
  milestone=$(sed -n '3s/^milestone: //p' "$f")
  tail -n +5 "$f" | gh issue create --title "$title" --label "$labels" --milestone "$milestone" --body-file -
  echo "dibuat: $title"
done
