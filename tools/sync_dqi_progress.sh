#!/bin/sh
set -eu
SRC='/Users/speedsci/Desktop/量子优化/vqcc_dqi_cleansheet'
DST='dqi_progress'
mkdir -p "$DST/receipts" "$DST/logs"
cp "$SRC/PROGRESS.md" "$DST/PROGRESS.md"
cp "$SRC/SUPERVISOR_LOG.md" "$DST/SUPERVISOR_LOG.md"
if [ -f "$SRC/phase12_work/p12_pass3_gauge/receipts/summary.json" ]; then
  cp "$SRC/phase12_work/p12_pass3_gauge/receipts/summary.json" "$DST/receipts/p12_pass3_summary.json"
fi
for f in "$SRC"/phase12_work/p12_pass3_gauge/receipts/paired.json \
         "$SRC"/phase12_work/p12_pass3_gauge/receipts/salt0.json \
         "$SRC"/phase12_work/p12_pass3_gauge/receipts/salt1.json \
         "$SRC"/phase12_work/p12_pass3_gauge/receipts/smoke2048.json \
         "$SRC"/phase12_work/p12_pass3_gauge/receipts/build.json; do
  [ -f "$f" ] && cp "$f" "$DST/receipts/$(basename "$f")"
done
if [ -d "$SRC/phase12_work" ]; then
  find "$SRC/phase12_work" -maxdepth 1 -type f \( -name '*.log' -o -name '*.json' \) -print | while IFS= read -r f; do
    cp "$f" "$DST/logs/$(basename "$f")"
  done
fi
printf '%s\n' "sync_time=$(date '+%Y-%m-%d %H:%M:%S %Z')" > "$DST/last_sync.txt"
git add dqi_progress .gitignore
git diff --cached --quiet && exit 0
git commit -m "chore(dqi): sync supervisor progress" >/dev/null
git push origin HEAD:dqi-supervisor-20270101 >/dev/null
