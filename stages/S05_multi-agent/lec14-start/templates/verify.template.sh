#!/usr/bin/env bash
# 検証をまとめて実行するスクリプトのひな形。
# scripts/verify.sh にコピーし、TODO の所にコマンドを書いて使う。
#
# set -euo pipefail により、どれか1つでも失敗すると、その場で止まり、
# 0 以外の終了コードで終わる。エージェントは、この終了コードと出力を見て直す。
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== 1/4 テスト (pytest) =="
# TODO: テストを実行するコマンド

echo "== 2/4 リント (ruff check) =="
# TODO: リントを実行するコマンド

echo "== 3/4 整形の確認 (ruff format --check) =="
# TODO: 整形が要るかどうかを確かめるコマンド

echo "== 4/4 型チェック (mypy) =="
# TODO: 型チェックを実行するコマンド

echo "verify: すべて通りました"
