# Plan: データ処理をサービス層へ分ける

対象の Spec: `specs/service-layer/Spec.md`

## 変える前の点検

守るべき振る舞いが、テストで押さえられているかを先に確かめた。足りなかったのは次の3つ。手順1で足す。

| 振る舞い | 足りなかった点 |
|---|---|
| 非公開を含める指定（`include_unpublished`）と、カテゴリ、ページ送りの組み合わせ | 3つを同時に指定するテストがなかった |
| `X-Total-Count` が、非公開の FAQ を数えないこと | ヘッダーの件数を、非公開のある状態で確かめていなかった |
| FAQ を削除したあとのカテゴリの件数 | 削除とカテゴリの一覧を組み合わせたテストがなかった |

## 手順

| # | やること | 変えるファイル | 検証コマンド |
|---|---|---|---|
| 1 | 足りないテストを足す（実装は変えない） | `tests/test_behavior_guard.py` | `bash scripts/verify.sh` |
| 2 | FAQ の処理（一覧、取得、登録、更新、削除、公開の切り替え）を `faq_service` へ移す | `app/services/faq_service.py`、`app/routers/faqs.py` | `bash scripts/verify.sh` |
| 3 | 評価の処理（投稿、集計）を `feedback_service` へ移す | `app/services/feedback_service.py`、`app/routers/feedback.py` | `bash scripts/verify.sh` |
| 4 | カテゴリの集計を `faq_service` へ移す | `app/services/faq_service.py`、`app/routers/categories.py` | `bash scripts/verify.sh` |
| 5 | 文書を新しい構成に合わせ、完了基準を確かめる | `docs/architecture.md`、`docs/design-rules.md` | 「最後の確認」のコマンド |

## 手順ごとの決まり

- 1つの手順で動かすのは、1つのルーターの分だけにする。
- 手順を1つ終えるたびに `bash scripts/verify.sh` を実行し、通ったらコミットする。通らなければ、その手順の変更だけを見直す。
- 既存のテストは変えない。テストを変えないと通らないときは、振る舞いが変わっている。作業を止めて報告する。
- 移すときに、処理の中身を書き直さない。場所を移すだけにする。

## 最後の確認

```bash
bash scripts/verify.sh
grep -rn "store" app/routers --include="*.py"          # 何も出なければよい
grep -rnE "^(from|import) fastapi" app/services --include="*.py"       # 何も出なければよい
git diff lec23-start -- tests | grep "^-[^-]"   # 何も出なければ、既存のテストは変わっていない
```
