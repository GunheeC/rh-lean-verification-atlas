#!/usr/bin/env bash
# Regenerate and verify the current atlas, then verify only committed main in an isolated clone.
set -euo pipefail
cd "$(dirname "$0")/.."
if command -v python3.11 >/dev/null; then py=python3.11; else py=python3; fi
export PYTHONDONTWRITEBYTECODE=1
export GIT_TERMINAL_PROMPT=0
export GIT_ALLOW_PROTOCOL=file
export GIT_NO_LAZY_FETCH=1
export PYTHONNOUSERSITE=1
case "$#" in
  0) as_of=(--as-of "$(TZ=America/Chicago date +%F)") ;;
  2) [[ "$1" == --as-of ]] || { echo "Usage: $0 [--as-of YYYY-MM-DD]" >&2; exit 2; }
     as_of=("$1" "$2") ;;
  *) echo "Usage: $0 [--as-of YYYY-MM-DD]" >&2; exit 2 ;;
esac
[[ "$(git symbolic-ref --quiet --short HEAD)" == main ]] || { echo "Release from main." >&2; exit 1; }
# Unprovided editions replay their committed excerpts. Each supplied root is checked directly.
source_args=()
if [[ -n "${ATLAS_G_CHECKOUT:-}" ]]; then
  ATLAS_G_CHECKOUT="$(cd "$ATLAS_G_CHECKOUT" && pwd -P)"
  source_args+=(--g "$ATLAS_G_CHECKOUT")
fi
if [[ -n "${ATLAS_O_CHECKOUT:-}" ]]; then
  ATLAS_O_CHECKOUT="$(cd "$ATLAS_O_CHECKOUT" && pwd -P)"
  source_args+=(--o "$ATLAS_O_CHECKOUT")
fi
if [[ -n "${ATLAS_KERNEL_CHECKOUT:-}" ]]; then
  ATLAS_KERNEL_CHECKOUT="$(cd "$ATLAS_KERNEL_CHECKOUT" && pwd -P)"
fi
verify() (
  cd "$1"
  echo "Checking skeleton, indicators, blueprint, weekly receipts and packet hashes"
  "$py" scripts/skeleton_check.py ${source_args[@]+"${source_args[@]}"}
  coverage_source=()
  if [[ -n "${ATLAS_G_CHECKOUT:-}" ]]; then coverage_source+=(--g "$ATLAS_G_CHECKOUT"); fi
  "$py" scripts/reduction_coverage.py --check ${coverage_source[@]+"${coverage_source[@]}"}
  "$py" scripts/field_counts.py --check
  "$py" scripts/compact_routes.py --check
  if [[ -n "${ATLAS_KERNEL_CHECKOUT:-}" ]]; then
    "$py" scripts/kernel_guide.py --lean4lean "$ATLAS_KERNEL_CHECKOUT"
    "$py" scripts/kh2_patch_check.py --lean4lean "$ATLAS_KERNEL_CHECKOUT"
  else
    "$py" scripts/kernel_guide.py
  fi
  "$py" scripts/paper_from_skeleton.py --check
  if [[ -n "${ATLAS_G_CHECKOUT:-}" ]]; then
    "$py" scripts/lib_matching.py --check --g "$ATLAS_G_CHECKOUT"
  else
    "$py" scripts/lib_matching.py --check
  fi
  "$py" scripts/k1_measurements.py
  "$py" scripts/proof_dag.py
  "$py" scripts/group_proof_dag.py --check
  "$py" scripts/definition_exposure.py --check
  "$py" scripts/kernel_week.py --check
  if [[ -f targets/G/checks/K1.json ]]; then
    "$py" scripts/k1_report.py --check
  fi
  "$py" scripts/feasibility.py --check
  "$py" scripts/blueprint.py --check
  "$py" scripts/packet_from_nodes.py --check ${coverage_source[@]+"${coverage_source[@]}"}
  "$py" scripts/weekly_records.py
  "$py" scripts/packet_pdf.py --check
  "$py" -m unittest discover -s scripts
  PYTHONPATH=scripts "$py" -m unittest discover -s tests
  # This includes the historical atlas, read-only edition, page generators and offline link gate.
  "$py" scripts/validate.py
)
echo "Generating the weekly edition"
report_day="${as_of[1]}"
report_week="$("$py" -c 'from datetime import date; import sys; d=date.fromisoformat(sys.argv[1]); print(d.strftime("%G-W%V"))' "$report_day")"
if [[ -f "weekly/$report_week/meta.json" ]]; then
  "$py" scripts/kernel_week.py --week "$report_week" --as-of "$report_day"
fi
"$py" scripts/kernel_week.py
"$py" scripts/skeleton_check.py
"$py" scripts/feasibility.py "${as_of[@]}"
"$py" scripts/field_counts.py
if [[ -n "${ATLAS_G_CHECKOUT:-}" ]]; then
  "$py" scripts/lib_matching.py --g "$ATLAS_G_CHECKOUT"
else
  "$py" scripts/lib_matching.py --check
fi
"$py" scripts/paper_from_skeleton.py
"$py" scripts/blueprint.py
for meta in weekly/*/meta.json; do
  week="$(basename "$(dirname "$meta")")"
  if ! "$py" scripts/packet_pdf.py "$week" --check; then
    "$py" scripts/packet_pdf.py "$week"
  fi
  if "$py" -c 'import json, sys; sys.exit(json.load(open(sys.argv[1]))["status"] != "recorded")' "$meta"; then
    "$py" scripts/weekly_report.py "$week"
  fi
done
for script in glance_guide coverage build_navigation enrich_units proof_steps signoff_authors roadmap unit_pages; do
  "$py" "scripts/${script}.py"
done
"$py" scripts/snapshot.py --render
"$py" scripts/front_counts.py
"$py" scripts/dashboard.py
"$py" scripts/build_site.py
verify .
if [[ -n "$(git status --porcelain --untracked-files=all)" ]]; then
  echo "Review and commit the weekly edition on main, then rerun the release gate." >&2
  exit 1
fi
release_tip="$(git rev-parse main)"
release_temp="$(mktemp -d)"
trap 'rm -rf -- "$release_temp"' EXIT
git clone --quiet --no-local --single-branch --no-tags --branch main . "$release_temp/atlas"
[[ "$(git -C "$release_temp/atlas" rev-parse HEAD)" == "$release_tip" ]]
echo "Fresh-clone gate for $release_tip"
verify "$release_temp/atlas"
"$py" "$release_temp/atlas/scripts/scan_public_history.py" --root "$release_temp/atlas" main > "$release_temp/history.json" || {
  cat "$release_temp/history.json" >&2; exit 1;
}
"$py" -c 'import json, sys; a=json.load(open(sys.argv[1])); print("Privacy gate:", len(a["commits"]), "commits,", a["unique_blobs"], "distinct blobs,", len(a["flagged_files"]), "flagged files")' "$release_temp/history.json"
[[ -z "$(git -C "$release_temp/atlas" status --porcelain --untracked-files=all)" ]]
[[ "$(git rev-parse main)" == "$release_tip" && -z "$(git status --porcelain --untracked-files=all)" ]]
echo "Verified $release_tip. Owner publication command:"
echo 'git push origin main'
