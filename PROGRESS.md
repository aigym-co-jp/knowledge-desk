# PROGRESS: FAQ へのフィードバック

- 対象: `specs/faq-feedback/Spec.md`、`specs/faq-feedback/Plan.md`
- 作業ブランチ: `feature/faq-feedback`
- 最終更新: 2026-12-03 16:05（Claude Code）

## いまの状態

Plan の手順1〜2が終わり、コミット済み。`bash scripts/verify.sh` は通る。エンドポイントはまだない。

## 済んだこと

- [x] 手順1: `FeedbackCreate`、`Feedback`、`FeedbackSummary` を `app/models.py` に足した
- [x] 手順2: `app/feedback_store.py` を足した。`tests/conftest.py` で、評価もテストごとに元に戻すようにした

## 次にやること

1. 手順3: `app/routers/feedback.py` を作り、`POST /faqs/{id}/feedback` を足す。`app/main.py` にルーターを登録する。`tests/test_feedback.py` に、Spec の完了基準のうち投稿に関する5つのテストを書く。
2. 手順4: `GET /faqs/{id}/feedback/summary` と、集計に関する4つのテストを足す。
3. 手順5: `app/routers/faqs.py` の `delete_faq` で、評価も消す。テストを足す。
4. 手順6: `docs/api.md` を直し、`bash scripts/verify.sh` を通す。`verifier` に完了基準を確かめさせる。

## 判断の記録

- コメントの正規化（前後の空白を取り除く、空ならコメントなしにする、500 文字を超えたら不備にする）は、`FeedbackCreate` の検証（`field_validator`）に書いた。`StringConstraints` だと、空白だけのコメントを `null` にできないため。
- 評価の保存場所は、FAQ の保存場所（`app/store.py`）とは別のファイルにした。Spec の「変えてよいファイル」のとおり。
- 評価の `id` は、FAQ をまたいだ通し番号にした（Spec のとおり）。

## 再開の手順

1. このファイルと、対象の `Spec.md`、`Plan.md` を読む。
2. `git status` と `git log --oneline -5` で、作業ツリーとコミットの状態を確かめる。
3. `bash scripts/verify.sh` を実行し、「いまの状態」と合っているか確かめる。合わなければ、先に報告する。
4. 「次にやること」の1番から進める。
