#!/usr/bin/env bash
# Zip a kaggle_submissions/phase*/ folder and submit it to the Gemma 4 Developer Agent competition.
# Usage (from repo root): ./submit.sh kaggle_submissions/phase1_baseline "Group4 Phase1 baseline"
set -euo pipefail

COMP=gemma-4-developer-agent
DIR=${1:?folder to submit, e.g. kaggle_submissions/phase1_baseline}
MSG=${2:-"Group4 $(basename "$DIR") $(date +%F)"}
# Kaggle rejects the upload (400) unless the file is named submission.zip
ZIP="$(mktemp -d)/submission.zip"

[ -f "$DIR/agent.yaml" ] || { echo "No agent.yaml in $DIR" >&2; exit 1; }

# Fails fast with 403 if this account has not joined the competition yet
kaggle competitions submissions -c "$COMP" >/dev/null

(cd "$DIR" && zip -qr "$ZIP" . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md')
unzip -l "$ZIP"

kaggle competitions submit -c "$COMP" -f "$ZIP" -m "$MSG"
echo "Submitted. Check status with: kaggle competitions submissions -c $COMP"
