# ファイルの構成と役割

```text
app/
  main.py          アプリの入口。FastAPI のアプリを作り、ルーターを登録する
  models.py        データ型（Pydantic のモデル）
  errors.py        エラーの応答の形をそろえる例外ハンドラー
  store.py         FAQ の保存場所（メモリ上）
  feedback_store.py  FAQ への評価の保存場所（メモリ上）
  services/
    faq_service.py       FAQ の処理（絞り込み、ページの切り出し、削除に伴う後始末、カテゴリの集計）
    feedback_service.py  評価の処理（投稿できるかの判定、集計）
  routers/
    faqs.py        FAQ のエンドポイント
    feedback.py    FAQ への評価の投稿と集計のエンドポイント
    categories.py  カテゴリの一覧のエンドポイント
    health.py      ヘルスチェックのエンドポイント
  data/
    faqs.json      起動時に読み込むサンプルデータ
mcp_server/
  ticket_server.py チケット参照の MCP サーバー（アプリ本体とは別のプログラム）
  tickets.json     チケットのデータ
scripts/
  verify.sh        検証をまとめて実行する（テスト、リント、整形の確認、型チェック、Skill のコピーの確認）
  sync_skills.py   Skill を .claude/skills から .agents/skills へコピーする
  list_routes.py   登録されているエンドポイントを一覧する（文書との照合に使う）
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
  test_feedback.py  FAQ への評価のテスト
  test_list_paging.py  一覧の絞り込みとページ送りのテスト
  test_behavior_guard.py  構造を変える前に足した、組み合わせの振る舞いのテスト
```

## データの持ち方

- `app/store.py` の `store` が、FAQ を辞書（ID → FAQ）で持つ。
- 起動時に `app/data/faqs.json` を読み込む。再起動すると、登録した内容は消えてサンプルに戻る。
- `app/feedback_store.py` の `feedback_store` が、FAQ への評価をリストで持つ。再起動すると消える。
- データベースは使っていない。

## 処理の流れ

リクエスト → `app/routers/`（HTTP の入出力）→ `app/services/`（データの処理）→ `app/store.py`、`app/feedback_store.py`（保存）→ レスポンス

エラーのときは、`app/errors.py` の例外ハンドラーが、応答の本文を共通の形にそろえる。
