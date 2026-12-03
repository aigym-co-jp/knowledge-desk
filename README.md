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

FAQ の一覧・取得・登録・更新・削除、公開と非公開の切り替え、評価の投稿と集計、カテゴリの一覧があります。

エンドポイントの一覧と、項目の説明は [docs/api.md](docs/api.md) にあります。

## テストとチェック

```bash
bash scripts/verify.sh   # テスト、リント、整形の確認、型チェック、Skill のコピーの確認をまとめて実行
```

個別のコマンドは [docs/setup.md](docs/setup.md) にあります。

## データについて

データはメモリ上に持ちます。起動時に `app/data/faqs.json` のサンプルを読み込み、再起動すると元に戻ります。評価のデータも、再起動すると消えます。

## チケット参照の MCP サーバー

`mcp_server/ticket_server.py` は、`mcp_server/tickets.json` のチケットを返す MCP サーバーです（ツールは `list_tickets` と `get_ticket`）。エージェントから要望や不具合報告を参照するために使います。

```bash
uv run python mcp_server/ticket_server.py   # stdio で起動。何も表示されず、入力を待ち続けるのが正常。Ctrl+C で止める
```
