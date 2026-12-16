# PROGRESS: FAQ の公開・非公開の切り替え

- 対象: `specs/faq-publish/Spec.md`、`specs/faq-publish/Plan.md`
- 作業ブランチ: `feature/faq-publish`
- 最終更新: 2026-12-03 11:25（Codex）

## いまの状態

Plan の手順1〜5がすべて終わった。Spec の完了基準を満たしている。`uv run pytest` は12件すべて通り、リント、整形の確認、型チェックも通る。

## 済んだこと

- [x] 手順1: `Faq` と `FaqCreate` に `is_published`（既定 `true`）を足した
- [x] 手順2: `app/store.py` に `set_published` を足した
- [x] 手順3: `PATCH /faqs/{id}/publish` と、テスト2件を足した
- [x] 手順4: `GET /faqs` を公開中だけにし、`include_unpublished` を足した。`GET /faqs/{id}` は非公開なら 404。テスト5件を足した
- [x] 手順5: `docs/api.md` を直し、「最後の確認」の4つのコマンドを通した

## 次にやること

なし（この作業は完了）。次の作業を始めるときに、このファイルを書き換える。

## 判断の記録

- `is_published` は `FaqCreate` に置いた。`Faq` は `FaqCreate` を継承しているので、両方に入る。登録のときに省略できるよう、既定値を `true` にした。
- 切り替えの入力は専用のモデル `FaqPublishUpdate` にした。`FaqCreate` を使い回すと、質問や回答まで必須になるため。
- `set_published` は、見つからないとき `None` を返す（`docs/design-rules.md` の「保存の層は例外を投げない」に合わせた）。
- サンプルデータ `app/data/faqs.json` には `is_published` を書き足していない。既定値で公開になるので、Spec の「8件は公開のまま」を満たす。
- 非公開の FAQ への `GET /faqs/{id}` は、見つからないときと同じ 404 と同じ `detail` にした。非公開の FAQ があることを外へ知らせないため。
- 手順4は、手順1〜3とは別のセッション（Codex）で、このファイルだけを手がかりに再開して実装した。

## 再開の手順

1. このファイルと、対象の `Spec.md`、`Plan.md` を読む。
2. `git status` と `git log --oneline -5` で、作業ツリーとコミットの状態を確かめる。
3. `uv run pytest` を実行し、「いまの状態」と合っているか確かめる。合わなければ、先に報告する。
4. 「次にやること」の1番から進める。
