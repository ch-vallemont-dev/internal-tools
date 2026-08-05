#!/usr/bin/env bash
# Rotation quotidienne des logs des applicatifs du CHV.
set -euo pipefail

LOG_DIR="${LOG_DIR:-/var/log/chv}"
KEEP_DAYS=30

find "$LOG_DIR" -maxdepth 2 -name '*.log' -mtime +1 -exec gzip -q {} \;
find "$LOG_DIR" -maxdepth 2 -name '*.log.gz' -mtime +"$KEEP_DAYS" -delete

logger -t chv-log-rotate "rotation terminee pour $LOG_DIR"
