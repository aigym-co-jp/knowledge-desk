# Spec: FAQ の削除

元の要望: チケット T-101（MCP サーバー `tickets` の `get_ticket` で読める）

## 目的

誤って登録した FAQ や、古くなった FAQ を消せるようにする。いまは消す手段がなく、非公開にして残している。

## 作業範囲（やること）

- `DELETE /faqs/{id}` を足す。
  - 成功: 204 を返す。本文は返さない。
  - 対象がない: 404。`detail` は `FAQ が見つかりません`。
- 公開中の FAQ も、非公開の FAQ も削除できる。
- 削除した FAQ は、一覧（`include_unpublished=true` を含む）にも1件取得にも出ない。
- 削除した FAQ の ID は使い回さない。削除のあとに登録した FAQ には、これまでに使われたことのない ID を付ける。

## やらないこと

- 削除の取り消し、ごみ箱（論理削除）。
- 複数の FAQ をまとめて消すこと。
- 認証と権限。
- 既存のエンドポイントの振る舞いの変更。

## 変えてよいファイル

- `app/store.py`、`app/routers/faqs.py`
- `tests/test_delete.py`（新規）
- `docs/api.md`

## 完了基準

- [ ] `uv run pytest tests/test_delete.py` が通る。このファイルに、次を確かめるテストがある。
  - 削除すると 204 が返り、本文が空である
  - 削除した FAQ への `GET /faqs/{id}` が 404 になり、一覧（`include_unpublished=true`）にも出ない
  - ない ID への `DELETE` が 404 になる
  - 非公開の FAQ を削除できる
  - 最後に登録した FAQ を削除してから登録しても、同じ ID が付かない（レビューの指摘を受けて追加）
- [ ] `bash scripts/verify.sh` が最後まで通る（既存のテストを書き換えていない）。
- [ ] `docs/api.md` に `DELETE /faqs/{id}` がある。

## 未決の点

なし。
