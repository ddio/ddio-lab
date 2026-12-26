#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py >/dev/null
python3 split_pages.py
