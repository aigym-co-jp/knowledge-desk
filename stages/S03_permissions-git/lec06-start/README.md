# ナレッジデスク

社内のよくある質問（FAQ）を登録・参照する API です。FastAPI で作っています。

## 必要なもの

- [uv](https://docs.astral.sh/uv/)（Python 本体は uv が自動で用意します）
- Git（Windows は Git for Windows。Git Bash を使います）

## 準備

```bash
uv sync
```

## 起動

```bash
uv run fastapi dev
```

ブラウザで http://127.0.0.1:8000/docs を開くと、API を試せます。

## エンドポイント

| メソッド | パス | 内容 |
|---|---|---|
| GET | `/faqs` | FAQ の一覧 |
| GET | `/faqs/{id}` | FAQ を1件取得 |
| POST | `/faqs` | FAQ を登録 |

## テストとチェック

```bash
uv run pytest               # テスト
uv run ruff check .         # リント
uv run ruff format --check . # 整形の確認
uv run mypy app             # 型チェック
```

## データについて

データはメモリ上に持ちます。起動時に `app/data/faqs.json` のサンプルを読み込み、再起動すると元に戻ります。
