#!/bin/sh
# Monthly local check after the owner has installed and built the pinned edition.
set -eu
if command -v python3.11 >/dev/null 2>&1; then
    exec python3.11 "$(dirname "$0")/machine_monthly.py" "$@"
fi
exec python3 "$(dirname "$0")/machine_monthly.py" "$@"
