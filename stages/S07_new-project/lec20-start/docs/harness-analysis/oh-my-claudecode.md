# ハーネスの読み解き: oh-my-claudecode

- 対象: oh-my-claudecode 5.8.10（Claude Code のプラグイン）
- 入手元: https://github.com/Yeachan-Heo/oh-my-claudecode
- ライセンス: MIT
- 読んだ日: 2026-12-03

版が上がると、ファイルの数や名前は変わる。読み直すときは、リポジトリの `docs/MIGRATION.md` で、なくなった名前を先に確かめる（5.0.0 で `ultrawork` などが削除されている）。

## 構成（どこに何があるか）

| 場所 | 中身 |
|---|---|
| `CLAUDE.md` | 73行の指示。委任の規則、モデルの使い分け、Skill の呼び方、検証、Hook の合図、状態の置き場所 |
| `AGENTS.md` | 412行の詳しい版。エージェントの一覧、Skill、チームでの進め方 |
| `agents/` | 役割ごとのエージェント定義が19個（planner、executor、verifier、code-reviewer、explore、test-engineer など） |
| `commands/` | スラッシュコマンドが21個（omc-setup、omc-doctor、verify、remember、trace など） |
| `skills/` | Skill が80個以上（plan、execute、review、verify、autopilot、ralph、team など） |
| `hooks/hooks.json` | Hook の登録。11種類のイベントに登録している |
| `scripts/*.mjs` | Hook の実体（keyword-detector、persistent-mode、pre-tool-enforcer、post-tool-verifier、session-start、pre-compact など） |
| `.claude-plugin/` | プラグインの定義（`plugin.json`）と、マーケットプレイスの定義（`marketplace.json`） |

## 5つの観点

| 観点 | このハーネスでの実現のしかた | 該当するファイル | このリポジトリで対応する部品 |
|---|---|---|---|
| 指示（何を、どう読ませているか） | 短い `CLAUDE.md` に規則の要点を置き、詳しい内容は `AGENTS.md` と各 Skill に分けている。手順は、呼ばれたときだけ読まれる Skill に入れている | `CLAUDE.md`、`AGENTS.md`、`skills/*/SKILL.md` | 目次型の `AGENTS.md` と `docs/`、`.claude/skills/` |
| 役割（エージェントをどう分けているか） | 計画、実装、レビュー、検証を、別々のエージェントに分けている。基本の流れは plan → execute → review → verify。役割ごとに使うモデルを変えている | `agents/*.md`、`skills/plan`、`skills/execute`、`skills/review`、`skills/verify` | `.claude/agents/` の `researcher` と `test-writer`。計画は Spec と Plan、レビューは Codex |
| 権限（何を止め、何を任せているか） | ツールを実行する前の Hook で判定している。危険な git 操作を止めるのは `git-guardrails.mjs` で、人が見ていないモード（ralph、autopilot、team、ultragoal）か `OMC_GIT_GUARDRAILS=1` のときだけ動く。`pre-tool-enforcer.mjs` は止めずに、ツールの前に注意書きを足す。権限のルール（allow / deny）ではなく、Hook のスクリプトで判定している | `hooks/hooks.json` の PreToolUse と PermissionRequest、`scripts/git-guardrails.mjs`、`scripts/pre-tool-enforcer.mjs` | `.claude/settings.json` の permissions、`.claude/hooks/block_dangerous_commands.py` |
| 検証（完了をどう確かめているか） | 実装した役とは別の検証役（verifier）が、完了を確かめる。検証が通るまで続けるモード（ralph）があり、Stop の Hook で終了を止めて続行させている | `agents/verifier.md`、`skills/verify`、`skills/ralph`、`scripts/persistent-mode.mjs`、`scripts/post-tool-verifier.mjs` | `scripts/verify.sh`、`.claude/hooks/verify_before_stop.py` |
| 引き継ぎ（状態をどこに残しているか） | 実行中の状態を、作業ツリーの `.omc/` に置く。セッションの開始時と、圧縮の前に動く Hook で、状態を読み込み・書き出している | `scripts/session-start.mjs`、`scripts/pre-compact.mjs`、`.omc/` | `PROGRESS.md`、Spec と Plan |

## 見比べて分かったこと

- 部品の種類は、このリポジトリと同じ（指示ファイル、エージェント定義、Skill、Hook）。違うのは数と、Hook に任せている範囲の広さ。
- 利用者のプロンプトを Hook（UserPromptSubmit）で調べ、合図になる語があればモードを切り替えている。このリポジトリでは、プロンプトを調べる Hook は使っていない。
- 検証役を実装役から分けている点は、このリポジトリにない。このリポジトリでは、検証はスクリプト（`verify.sh`）が行い、Spec の完了基準を満たしているかどうかは、人と Codex のレビューで確かめている。
- Hook が11種類のイベントに登録されているので、入れた時点から、すべてのプロンプトとツール呼び出しに介入する。何が起きたかを追うには、Hook の一覧（`/hooks`）を見る。

## 同じ課題での動きの違い

- 課題: FAQ の件数を返す `GET /faqs/count` を足す（比べるためだけの課題。結果は取り込まない）

動きは版とモデルで変わる。自分の環境で試して書き入れる。

| | ツール単体 | ハーネスを入れた状態 |
|---|---|---|
| 最初にしたこと | | |
| 使われた役割（サブエージェント） | | |
| 検証のしかた | | |
| かかった時間 | | |

## 取り入れたい設計

| 候補 | 何がよいか | 取り入れるときの範囲 |
|---|---|---|
| 完了前の検証役を置く | 実装した本人ではない役が、Spec の完了基準を1つずつ確かめる。`verify.sh` では分からない「Spec を満たしているか」を見られる | 検証役のエージェント定義を1つ足す。Hook は足さない |
| 計画と実装を別の役割に分ける | 計画の段階で、実装の都合に引きずられにくい | 計画役のエージェント定義を1つ足す。Spec と Plan のひな形は今のものを使う |
| 状態を決まったフォルダに置く | 複数の作業の状態を、同時に持てる | `PROGRESS.md` を作業ごとのファイルに分ける |

## 元に戻す手順

試すために別の作業ツリーへ入れた場合。

```text
/plugin uninstall oh-my-claudecode@omc
/plugin marketplace remove omc
```

```bash
git worktree remove --force ../knowledge-desk-omc
```

- `/omc-setup` を実行した場合は、書き換えられた `CLAUDE.md`（`<!-- OMC:START -->` から `<!-- OMC:END -->` まで）を元に戻す。全体向け（`--global`）で実行すると `~/.claude/CLAUDE.md` が上書きされるので、実行の前に控えを取る。
- プラグインの識別子（`oh-my-claudecode@omc`）は、`claude plugin list` の表示で確かめる。
