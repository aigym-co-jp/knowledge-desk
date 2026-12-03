# ナレッジデスク

社内FAQ API。FastAPI、Python 3.13、uv で作っている。データはメモリ上に持ち、起動時に `app/data/faqs.json` を読み込む。

このファイルは目次。詳しい内容は `docs/` にある。作業に関係するファイルだけを読むこと。

## よく使うコマンド

- 準備: `uv sync`
- 検証（テスト、リント、整形の確認、型チェック、Skill のコピーの確認）: `bash scripts/verify.sh`
- テストだけ: `uv run pytest`
- 起動: `uv run fastapi dev`

## 文書の場所

| 知りたいこと | 読むファイル |
|---|---|
| 環境の準備と、コマンドの一覧 | `docs/setup.md` |
| ファイルの構成と役割 | `docs/architecture.md` |
| エンドポイントの仕様 | `docs/api.md` |
| テストの書き方と実行のしかた | `docs/testing.md` |
| 設計上の決まり（層の分け方、命名、エラーの返し方） | `docs/design-rules.md` |
| 権限と作業範囲の設定 | `docs/permissions.md` |
| 検証の中身、完了の条件、繰り返しの上限 | `docs/verification.md` |
| Claude Code と Codex の使い分け | `docs/tool-roles.md` |
| 取り入れた設計と、その理由 | `docs/decisions/` |
| エージェントを分けるかどうかの基準と、サブエージェント | `docs/multi-agent.md` |
| 公式の文書の場所（仕様が変わったときの確認先） | `docs/primary-resources.md` |
| これまでの失敗と、直した部品 | `docs/failure-log.md` |
| うまくいかないときの切り分けと、範囲を書いた依頼の型 | `docs/troubleshooting.md` |
| Hook の一覧と、動かないときの確認 | `docs/hooks.md` |
| Skill の一覧と置き場所、MCP サーバー | `docs/skills-and-mcp.md` |
| ブランチ、コミットの単位と書式、取り消し方 | `docs/git-workflow.md` |
| 機能ごとの仕様と計画 | `specs/<機能名>/Spec.md`、`Plan.md` |

## 作業の決まり

- 返答、コメント、docstring、コミットメッセージは日本語で書く。
- 頼まれた範囲だけを変える。関係のないファイルは書き換えない。範囲の外を変える必要が出たら、変えずに止まって報告する。
- エンドポイントを足す・変えるときは、同じ変更の中でテストと `docs/api.md` を直す。
- コミットの前に、差分の要約（変えたファイルと、ファイルごとの目的）を報告する。人が確かめてからコミットする。
- コミットメッセージは `<種類>: <要約>` の書式で書く（種類の一覧は `docs/git-workflow.md`）。
- 機能を足し終えたら、Skill `doc-sync-check` で、コードと文書の食い違いを確かめる。
- Skill は `.claude/skills/` を編集し、`uv run python scripts/sync_skills.py` で `.agents/skills/` へコピーする。
- 要望や不具合報告の内容は、MCP サーバー `tickets`（`list_tickets`、`get_ticket`）で確かめる。

## 完了の条件

- コードを変えたら、`bash scripts/verify.sh` が最後まで通るまで直す。通ったことを確かめてから、完了を報告する。
- 通すためにテストの期待値を書き換えない。テストが Spec と食い違っていると考えたら、変えずに止まり、理由を報告する。
- 同じ失敗が、直しても2回続いたら、作業を止めて、試したことと分かったことを報告する。
- Spec のある作業では、完了を報告する前に、検証役のサブエージェント `verifier` に Spec の完了基準を確かめさせ、その結果を報告に含める。

## 仕様と計画（Spec と Plan）

- 機能を足す・変える前に、`specs/<機能名>/` に `Spec.md`（何を作るか）と `Plan.md`（どの順で作るか）を置く。ひな形は `templates/` にある。
- 実装は `Plan.md` の手順の順に進め、手順ごとに検証コマンドを実行する。
- `Spec.md` の「やらないこと」と「変えてよいファイル」を守る。外れる必要が出たら、作業を止めて相談する。
- `Plan.md` の手順を1つ終えるたびに、直下の `PROGRESS.md`（済んだこと、次にやること、判断の記録）を更新する。作業を再開するときは、最初に `PROGRESS.md` を読む。
