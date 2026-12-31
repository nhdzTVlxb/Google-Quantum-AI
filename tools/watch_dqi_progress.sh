#!/bin/sh
set -eu
ROOT='/Users/speedsci/Desktop/量子优化/dqi_github_sync'
STOP="$ROOT/.stop_dqi_sync"
while [ ! -f "$STOP" ]; do
  cd "$ROOT"
  /bin/sh "$ROOT/tools/sync_dqi_progress.sh" || true
  sleep 60
done
