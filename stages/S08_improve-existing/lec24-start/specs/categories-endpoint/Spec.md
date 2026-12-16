# Spec: カテゴリの一覧

並行作業の担当 A。もう一方の担当 B は `specs/error-format/Spec.md`。

## 目的

ポータルの画面で、カテゴリを選ぶ部品を作れるようにする。いまは、どんなカテゴリがあるかを知るために、FAQ をすべて取得して数える必要がある。

## 作業範囲（やること）

- `GET /categories` を足す。公開中の FAQ について、カテゴリの名前と件数の一覧を返す。
  - 形: `[{"name": "IT", "count": 2}, ...]`
  - 並び順: `name` の文字コード順（昇順）。
  - 非公開の FAQ は数えない。公開中の FAQ が1件もないカテゴリは、一覧に出さない。
  - 成功: 200。

## やらないこと

- カテゴリの登録・名前の変更・削除。
- FAQ の一覧をカテゴリで絞り込むこと（別の要望 T-102 で扱う）。
- エラーの応答の形の変更（担当 B の範囲）。

## 変えてよいファイル

- `app/routers/categories.py`（新規）、`tests/test_categories.py`（新規）
- `app/models.py`（`CategoryCount` を足すだけ）
- `app/main.py`（ルーターを登録する1行と、import）
- `docs/api.md`（表に1行足す）

担当 B も `app/main.py` と `docs/api.md` を変える。この2つは、上に書いた最小の変更にとどめる。

## 完了基準

- [ ] `uv run pytest tests/test_categories.py` が通る。次を確かめるテストがある。
  - サンプルデータで、4つのカテゴリが名前の順に返り、件数がそれぞれ 2 である
  - 非公開にした FAQ が件数から外れる
  - あるカテゴリの FAQ をすべて非公開にすると、そのカテゴリが一覧から消える
- [ ] `bash scripts/verify.sh` が最後まで通る。
- [ ] `docs/api.md` に `GET /categories` がある。

## 未決の点

なし。
