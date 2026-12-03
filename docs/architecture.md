# ファイルの構成と役割

```text
app/
  main.py          アプリの入口。FastAPI のアプリを作り、ルーターを登録する
  models.py        データ型（Pydantic のモデル）
  errors.py        エラーの応答の形をそろえる例外ハンドラー
  store.py         データの保存場所（メモリ上）
  routers/
    faqs.py        FAQ のエンドポイント
    categories.py  カテゴリの一覧のエンドポイント
    health.py      ヘルスチェックのエンドポイント
  data/
    faqs.json      起動時に読み込むサンプルデータ
mcp_server/
  ticket_server.py チケット参照の MCP サーバー（アプリ本体とは別のプログラム）
  tickets.json     チケットのデータ
scripts/
  verify.sh        検証をまとめて実行する（テスト、リント、整形の確認、型チェック）
  sync_skills.py   Skill を .claude/skills から .agents/skills へコピーする
tests/
  conftest.py      テスト共通の準備（データを元に戻す、クライアントを作る）
  test_faqs.py     FAQ のエンドポイントのテスト
  test_publish.py  公開・非公開の切り替えのテスト
  test_health.py   ヘルスチェックのテスト
  test_update.py   FAQ の更新のテスト
  test_delete.py   FAQ の削除のテスト
  test_input_validation.py  入力の不備に対する応答のテスト
  test_categories.py  カテゴリの一覧のテスト
  test_errors.py   エラーの応答の形のテスト
  test_input_rules.py  入力の決まり（文字数、カテゴリ）のテスト
```

## データの持ち方

- `app/store.py` の `store` が、FAQ を辞書（ID → FAQ）で持つ。
- 起動時に `app/data/faqs.json` を読み込む。再起動すると、登録した内容は消えてサンプルに戻る。
- データベースは使っていない。

## 処理の流れ

リクエスト → `app/routers/` の関数 → `app/store.py` → レスポンス
