# PROGRESS: FAQ へのフィードバック

- 対象: `specs/faq-feedback/Spec.md`、`specs/faq-feedback/Plan.md`
- 作業ブランチ: `feature/faq-feedback`
- 最終更新: 2026-12-03 17:10（Claude Code）

## いまの状態

Plan の手順1〜6がすべて終わった。`bash scripts/verify.sh` は通る。`verifier` が Spec の完了基準をすべて「満たす」と報告した。Codex のレビューの指摘1件に対応し、プルリクエストを作った。

## 済んだこと

- [x] 手順1: `FeedbackCreate`、`Feedback`、`FeedbackSummary` を `app/models.py` に足した
- [x] 手順2: `app/feedback_store.py` を足した。`tests/conftest.py` で、評価もテストごとに元に戻すようにした
- [x] 手順3: `POST /faqs/{id}/feedback` と、投稿のテスト5件を足した
- [x] 手順4: `GET /faqs/{id}/feedback/summary` と、集計のテスト4件を足した
- [x] 手順5: FAQ を削除すると、その FAQ への評価も消えるようにした。テスト1件を足した
- [x] 手順6: `docs/api.md` を直し、`verify.sh` を通した
- [x] レビュー: Codex の指摘（割合の丸め方）に対応した。記録は `specs/faq-feedback/review.md`
- [x] プルリクエストを作った

## 次にやること

なし（この作業は完了）。プルリクエストの承認とマージは、人が行う。

## 判断の記録

- コメントの正規化（前後の空白を取り除く、空ならコメントなしにする、500 文字を超えたら不備にする）は、`FeedbackCreate` の検証（`field_validator`）に書いた。`StringConstraints` だと、空白だけのコメントを `null` にできないため。
- 評価の保存場所は、FAQ の保存場所（`app/store.py`）とは別のファイルにした。Spec の「変えてよいファイル」のとおり。
- 評価の `id` は、FAQ をまたいだ通し番号にした（Spec のとおり）。
- 集計は、`app/services/feedback_service.py` の `summarize` で数えている。最初はルーター（`app/routers/feedback.py`）に書いたが、サービス層への分離（`specs/service-layer/`）で、`docs/design-rules.md` の層の分け方に合わせて移した。
- FAQ の削除で評価を消す処理は、`app/services/faq_service.py` の `delete_faq` にある（保存の層どうしを直接つながないため）。最初はルーター（`app/routers/faqs.py` の `delete_faq`）に書いたが、サービス層への分離で移した。
- 割合の丸めは、最初 `round()` を使っていた。`round()` は 0.125 を 0.12 にする（偶数への丸め）ので、Spec の「四捨五入」と食い違う。レビューで指摘され、`Decimal` の `ROUND_HALF_UP` に直した。

## 再開の手順

1. このファイルと、対象の `Spec.md`、`Plan.md` を読む。
2. `git status` と `git log --oneline -5` で、作業ツリーとコミットの状態を確かめる。
3. `bash scripts/verify.sh` を実行し、「いまの状態」と合っているか確かめる。合わなければ、先に報告する。
4. 「次にやること」の1番から進める。
