# 環境の準備とコマンド

## 必要なもの

- uv（Python 3.13 は uv が自動で用意する。版は `.python-version` で決めている）
- Git（Windows は Git for Windows）

## 準備

```bash
uv sync
```

`.venv/` が作られ、`uv.lock` のとおりに依存が入る。

## コマンドの一覧

| 目的 | コマンド |
|---|---|
| 検証をまとめて実行（下のテスト〜型チェック） | `bash scripts/verify.sh` |
| 起動（開発用。自動で再読み込みする） | `uv run fastapi dev` |
| テスト | `uv run pytest` |
| テストを1つだけ | `uv run pytest tests/test_faqs.py::test_create_faq` |
| リント | `uv run ruff check .` |
| リントの自動修正 | `uv run ruff check --fix .` |
| 整形 | `uv run ruff format .` |
| 整形が要るかの確認 | `uv run ruff format --check .` |
| 型チェック | `uv run mypy app` |

起動後は http://127.0.0.1:8000/docs で API を試せる。

## 依存の追加

```bash
uv add <パッケージ>          # 実行時に使うもの
uv add --dev <パッケージ>    # 開発のときだけ使うもの
```

`pyproject.toml` と `uv.lock` の両方をコミットする。
