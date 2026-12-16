# 影響範囲のメモ: FAQ 一覧の絞り込みとページ送り

変更の前に、`researcher` サブエージェントに既存のコードを調べさせ、その報告を人が確かめてまとめたもの。

## 問い

`GET /faqs` に、カテゴリでの絞り込みとページ送りを足すと、どのファイルが影響を受けるか。変えてはいけない振る舞いは何か。

## 分かったこと

| 対象 | 分かったこと | 根拠 |
|---|---|---|
| 一覧の処理 | `list_faqs` がルーターの中で、公開中だけに絞っている。絞り込みとページ送りも、ここに足すことになる | `app/routers/faqs.py` の `list_faqs` |
| 並び順 | `store.all()` は、辞書に入れた順（ID の昇順）で返す。並べ替えはしていない | `app/store.py` の `all` |
| カテゴリの値 | 使えるカテゴリは `app/models.py` の `Category` で決まっている。クエリの型に使える | `app/models.py` |
| 一覧を使っている所（アプリの中） | `GET /categories` は `store.all()` を直接使っていて、`list_faqs` は呼んでいない。影響を受けない | `app/routers/categories.py` |
| 一覧を使っているテスト | `GET /faqs` を引数なし、または `include_unpublished` だけで呼んでいるテストが、3つのファイルにある。どれも、全件が配列で返ることを前提にしている | `tests/test_faqs.py`、`tests/test_publish.py`、`tests/test_delete.py` |
| 応答の形 | 一覧は配列をそのまま返している。`{"items": [...], "total": ...}` のような形に変えると、上のテストと、いまの一覧を使っている画面が壊れる | `tests/test_faqs.py::test_list_faqs_returns_sample_data` |

## 変える範囲

- `app/routers/faqs.py` の `list_faqs`（クエリの追加と、絞り込み・切り出しの処理）
- `tests/test_list_paging.py`（新規）
- `docs/api.md`

## 変えない範囲

- 応答の形（配列のまま）。全体の件数は、応答ヘッダーで返す。
- クエリを何も指定しないときの結果（全件）。
- `app/store.py`、`app/models.py`、ほかのルーター、既存のテスト。

## 自分で確かめた所

- 報告の「`GET /categories` は影響を受けない」を、`app/routers/categories.py` を開いて確かめた。`store.all()` を使っており、報告のとおりだった。
- 報告は `tests/test_feedback.py` も「一覧を使っているテスト」に挙げていた。開いて確かめると、一覧は呼んでいなかったので、上の表から外した。
