#!/usr/bin/env bash
# 検証をまとめて実行する。
# どれか1つでも失敗すると、その場で止まり、0 以外の終了コードで終わる。
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== 1/5 テスト (pytest) =="
uv run pytest

echo "== 2/5 リント (ruff check) =="
uv run ruff check .

echo "== 3/5 整形の確認 (ruff format --check) =="
uv run ruff format --check .

echo "== 4/5 型チェック (mypy) =="
uv run mypy app

echo "== 5/5 Skill のコピーの確認 (sync_skills --check) =="
uv run python scripts/sync_skills.py --check

echo "verify: すべて通りました"
