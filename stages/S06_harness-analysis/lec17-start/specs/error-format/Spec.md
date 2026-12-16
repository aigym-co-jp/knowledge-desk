# Spec: エラー応答の統一

並行作業の担当 B。もう一方の担当 A は `specs/categories-endpoint/Spec.md`。

元の要望: チケット T-104

## 目的

エラーのときの応答の形を、どのエンドポイントでも同じにする。いまは、見つからないときは `detail` が文字列、入力の不備のときは `detail` が配列で、呼び出す側で場合分けが要る。

## 作業範囲（やること）

- エラーの応答の本文を、次の形にそろえる。

```json
{ "error": { "code": "not_found", "message": "FAQ が見つかりません" } }
```

- `code` は、エラーの種類を表す英小文字の識別子。`message` は、表示に使える日本語の文。

| 場面 | 状態コード | `code` | `message` |
|---|---|---|---|
| 対象が見つからない | 404 | `not_found` | `HTTPException` の `detail`（例: `FAQ が見つかりません`） |
| 入力の不備 | 422 | `validation_error` | `入力に不備があります` |
| 許可されていないメソッド | 405 | `method_not_allowed` | フレームワークの文のまま |
| そのほかの HTTP のエラー | そのまま | `http_error` | `HTTPException` の `detail` |

- 入力の不備のときは、`error` に `details`（配列）を足す。要素は `{"field": "body.answer", "message": "..."}`。
- 状態コードは変えない。
- ルーターの書き方は変えない（これまでどおり `HTTPException` を投げる）。形の変換は、アプリ全体の例外ハンドラーで行う。
- 既存のテストのうち、エラーの本文（`detail`）を確かめている行は、新しい形に合わせて直す。状態コードの期待値は変えない。

## やらないこと

- 成功時の応答の形の変更。
- 新しいエンドポイントの追加（担当 A の範囲）。
- エラーメッセージの文言の見直し、多言語対応。

## 変えてよいファイル

- `app/errors.py`（新規）、`tests/test_errors.py`（新規）
- `app/main.py`（ハンドラーを登録する1行と、import）
- `tests/` の既存のテスト（`detail` を確かめている行だけ）
- `docs/api.md`（エラーの形の節）、`docs/design-rules.md`（エラーの返し方の節）

担当 A も `app/main.py` と `docs/api.md` を変える。`app/routers/` は変えない。

## 完了基準

- [ ] `uv run pytest tests/test_errors.py` が通る。次を確かめるテストがある。
  - 見つからないとき、本文が `{"error": {"code": "not_found", "message": "FAQ が見つかりません"}}` である
  - 入力の不備のとき、`code` が `validation_error` で、`details` に不備のある項目の名前が入っている
  - 存在しないパスへのリクエストも、同じ形（`not_found`）で返る
- [ ] `bash scripts/verify.sh` が最後まで通る。
- [ ] `git diff` で、既存のテストの状態コードの期待値が変わっていない。
- [ ] `docs/api.md` と `docs/design-rules.md` に、新しいエラーの形が書かれている。

## 未決の点

なし。
