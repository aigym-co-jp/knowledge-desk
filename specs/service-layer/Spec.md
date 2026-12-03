# Spec: データ処理をサービス層へ分ける（リファクタリング）

## 目的

ルーターに、絞り込み、ページの切り出し、評価の集計、削除に伴う後始末といったデータの処理が集まっている。HTTP の入出力と処理が同じ関数にあるので、処理だけを確かめたり、別の入口から使ったりしにくい。処理をサービス層へ分ける。

## 作業範囲（やること）

- `app/services/` を足し、ルーターにあるデータの処理を移す。
- ルーターは、リクエストを受け取り、サービスを呼び、結果を HTTP の応答（状態コード、ヘッダー、404）に直すだけにする。
- サービスは `fastapi` を import しない。見つからないときは、例外を投げずに `None` か `False` を返す。
- `docs/architecture.md` と `docs/design-rules.md` の層の説明を、新しい構成に合わせる。

## やらないこと

- 振る舞いの変更。どのエンドポイントも、応答の状態コード・本文・ヘッダーを変えない。
- 既存のテストの期待値の変更。既存のテストは1行も変えない（足りないテストを足すのはよい）。
- 保存の層（`app/store.py`、`app/feedback_store.py`）とデータ型（`app/models.py`）の変更。
- 機能の追加、名前の付け替えだけの変更。

## 変えてよいファイル

- `app/services/`（新規）、`app/routers/`
- `tests/`（テストを足すだけ）
- `docs/architecture.md`、`docs/design-rules.md`

## 完了基準

- [ ] `app/routers/` のどのファイルも、`app.store` と `app.feedback_store` を import していない（`grep -rn "store" app/routers --include="*.py"` で確かめる）。
- [ ] `app/services/` のどのファイルも、`fastapi` を import していない（`grep -rnE "^(from|import) fastapi" app/services --include="*.py"` が何も出さない）。
- [ ] `git diff lec23-start -- tests` に、削除された行（`-` で始まる行）がない。既存のテストの期待値が変わっていない。
- [ ] 手順ごとにコミットがあり、どのコミットでも `bash scripts/verify.sh` が通る。
- [ ] `docs/architecture.md` と `docs/design-rules.md` が、サービス層のある構成を説明している。

## 未決の点

なし。
