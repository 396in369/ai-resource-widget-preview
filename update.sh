#!/usr/bin/env bash
# AI RESOURCE WIDGET 自動更新: AGY残量を実測再取得し、変化があればpushする。
# agy usage は残量照会のみでモデル枠を消費しない。取得失敗時は既存data.jsonを保持して異常終了。
set -euo pipefail
cd "$(dirname "$0")"
python3 collect.py
if git diff --quiet -- data.json; then
  echo "no change"
  exit 0
fi
git add data.json
git commit -q -m "auto update $(TZ=Asia/Tokyo date '+%Y-%m-%d %H:%M JST')"
git push -q origin main
echo "pushed $(git rev-parse --short HEAD)"
