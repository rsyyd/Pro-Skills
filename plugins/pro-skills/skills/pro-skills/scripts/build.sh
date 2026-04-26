#!/usr/bin/env bash
# Alat pemelihara: validasi, lalu kemas pro-skills.skill dan (bila ada) evals-pro-skills.zip.
# Pakai: scripts/build.sh [folder-keluaran]
# Butuh skill-creator: set SKILL_CREATOR bila tidak di /mnt/skills/examples/skill-creator.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
out="${1:-$here/..}"
sc="${SKILL_CREATOR:-/mnt/skills/examples/skill-creator}"
python3 "$here/scripts/validate.py" "$here"
python3 "$sc/scripts/quick_validate.py" "$here"
(cd "$sc" && python3 -m scripts.package_skill "$here" "$out")
if [ -d "$here/evals" ]; then
  (cd "$here" && zip -qr "$out/evals-pro-skills.zip" evals -x 'evals/results/*')
  echo "evals-pro-skills.zip dibuat (evals/ tidak ikut di .skill)"
fi
echo "Opsional: python3 scripts/check-links.py   (butuh jaringan)"
