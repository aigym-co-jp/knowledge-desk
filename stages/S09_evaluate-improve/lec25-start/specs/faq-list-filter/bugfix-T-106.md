# 不具合の修正の記録: T-106 ページ送りの境界で1件抜ける

- 報告: チケット T-106（MCP サーバー `tickets` の `get_ticket` で取得）
- 対象の Spec: `specs/faq-list-filter/Spec.md`

## 進めた順

1. チケットを読み、再現の手順と、期待する結果・実際の結果を確かめた。
2. 原因を推測する前に、再現テストを書いた（`tests/test_list_paging.py::test_list_faqs_second_page_continues_from_first_page`）。修正の前に実行し、チケットと同じ結果（2ページ目が 5、6、7）で失敗することを確かめた。
3. 原因を特定した。
4. 最小の修正をした。
5. 再現テストと、既存のテストがすべて通ることを確かめた（`bash scripts/verify.sh`）。
6. Codex に、修正が妥当かどうかと、同じ原因がほかにないかを確かめさせた。

## 原因

`app/routers/faqs.py` の `list_faqs` で、2ページ目以降の切り出しの位置を、1つ後ろにずらしていた。

```python
first = (page - 1) * per_page
last = first + per_page
if page > 1:
    first += 1
    last += 1
```

リストの位置は 0 から数えるので、`(page - 1) * per_page` が、そのまま「前のページの最後の次」になる。そこへさらに 1 を足していたため、1ページ目と2ページ目の境目にある1件が、どのページにも入らなかった。

## なぜテストで見つからなかったか

2ページ目のテストが、件数（`per_page` 件あること）だけを確かめていた。位置が1つずれても件数は変わらないので、通ってしまった。Spec の完了基準も「2ページ目に、`per_page` 件の FAQ が返る」としか書いていなかった。

## 修正

位置をずらす処理を削除した。

```python
first = (page - 1) * per_page
return faqs[first : first + per_page]
```

## 足したテスト

| テスト | 確かめること |
|---|---|
| `test_list_faqs_second_page_continues_from_first_page` | チケットの手順そのもの。2ページ目が 4、5、6 である |
| `test_list_faqs_pages_cover_all_faqs_once` | `per_page` を 1、2、3、5、8、20 に変えて、ページを順に取得すると、すべての FAQ が抜けも重なりもなく1回ずつ出る |

## 同じ原因がほかにないかの確認

- 探した観点: リストを位置で切り出している所（`[first:last]` のようなスライス）と、`page`・`offset`・`limit` という名前を使っている所。
- 結果: `app/` の中で該当するのは `list_faqs` だけだった。`GET /categories` と評価の集計は、切り出しをしていない。
