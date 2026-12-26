#!/usr/bin/env bash
# 重建整個站：各專案 → site/，分享圖，首頁，流量統計，最後檢查規則。
set -euo pipefail
cd "$(dirname "$0")"
for p in projects/*/; do
  slug=$(basename "$p"); [[ $slug == _* ]] && continue
  [[ -x "$p/build.sh" ]] && "$p/build.sh"
  python3 tools/og.py "$slug"
done
python3 tools/og.py _home
python3 tools/build_index.py
python3 tools/analytics.py
python3 tools/check_social.py
