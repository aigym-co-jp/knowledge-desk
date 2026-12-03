# PROGRESS: FAQ へのフィードバック

- 対象: `specs/faq-feedback/Spec.md`、`specs/faq-feedback/Plan.md`
- 作業ブランチ: `feature/faq-feedback`
- 最終更新: 2026-12-03 16:30（Claude Code）

## いまの状態

Plan の手順1〜4が終わり、コミット済み。`bash scripts/verify.sh` は通る。投稿と集計のエンドポイントが動く。FAQ を削除しても、評価はまだ残る。

## 済んだこと

- [x] 手順1: `FeedbackCreate`、`Feedback`、`FeedbackSummary` を `app/models.py` に足した
- [x] 手順2: `app/feedback_store.py` を足した。`tests/conftest.py` で、評価もテストごとに元に戻すようにした
- [x] 手順3: `POST /faqs/{id}/feedback` と、投稿のテスト5件を足した
- [x] 手順4: `GET /faqs/{id}/feedback/summary` と、集計のテスト4件を足した

## 次にやること

1. 手順5: `app/routers/faqs.py` の `delete_faq` で、FAQ を消したあとに `feedback_store.delete_by_faq(faq_id)` を呼ぶ。`tests/test_feedback.py` に「FAQ を削除すると、その FAQ の集計が 404 になり、ほかの FAQ の評価は残る」のテストを足す。
2. 手順6: `docs/api.md` を直し、`bash scripts/verify.sh` を通す。`verifier` に完了基準を確かめさせる。

## 判断の記録

- コメントの正規化（前後の空白を取り除く、空ならコメントなしにする、500 文字を超えたら不備にする）は、`FeedbackCreate` の検証（`field_validator`）に書いた。`StringConstraints` だと、空白だけのコメントを `null` にできないため。
- 評価の保存場所は、FAQ の保存場所（`app/store.py`）とは別のファイルにした。Spec の「変えてよいファイル」のとおり。
- 評価の `id` は、FAQ をまたいだ通し番号にした（Spec のとおり）。
- 集計は、ルーターの中で数えている（`app/routers/feedback.py`）。`docs/design-rules.md` の層の分け方では、処理はルーターに書くことになっているため。

## 再開の手順

1. このファイルと、対象の `Spec.md`、`Plan.md` を読む。
2. `git status` と `git log --oneline -5` で、作業ツリーとコミットの状態を確かめる。
3. `bash scripts/verify.sh` を実行し、「いまの状態」と合っているか確かめる。合わなければ、先に報告する。
4. 「次にやること」の1番から進める。
