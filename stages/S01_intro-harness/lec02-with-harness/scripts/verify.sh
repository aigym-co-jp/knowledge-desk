#!/usr/bin/env bash
# 検証をまとめて実行する。
# どれか1つでも失敗すると、その場で止まり、0 以外の終了コードで終わる。
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== 1/4 テスト (pytest) =="
uv run pytest

echo "== 2/4 リント (ruff check) =="
uv run ruff check .

echo "== 3/4 整形の確認 (ruff format --check) =="
uv run ruff format --check .

echo "== 4/4 型チェック (mypy) =="
uv run mypy app

echo "verify: すべて通りました"
