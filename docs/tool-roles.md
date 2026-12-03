# Claude Code と Codex の使い分け

同じ課題を、実装役とレビュー役を入れ替えて2回通し、その結果から決めた使い分け。指示（`AGENTS.md`）、Spec、検証（`verify.sh`）は両方のツールで共通なので、ここには違いが出る所だけを書く。

## 比べた課題

- 課題: FAQ の入力の検証を強める（文字数とカテゴリの決まり）
- Spec: `specs/faq-input-validation/Spec.md`

## 2通りの分担の結果

時間や回数は、環境、モデル、その日の応答で変わる。自分の環境で測って書き入れる。

| | 分担A（Claude Code が実装、Codex がレビュー） | 分担B（Codex が実装、Claude Code がレビュー） |
|---|---|---|
| 作業ブランチ | `feature/input-rules-a` | `feature/input-rules-b` |
| 実装にかかった時間 | | |
| 差分の大きさ（`git diff --stat`） | | |
| 承認を求められた回数と内容 | | |
| `verify.sh` が通るまでの回数 | | |
| レビューの指摘の数 | | |
| 指摘のうち、対応したもの | | |
| 気づいたこと | | |

取り込んだのは分担Aの結果。分担Bのブランチは、比べたあとで削除した。

## 使い分けの表

| ツール | 向く作業 | 渡す情報 | 注意点 |
|---|---|---|---|
| Claude Code | Hook やサブエージェントを使う作業。終了前の検証（Stop フック）を効かせたい実装。調査を `researcher` に任せたいとき | Spec の場所、完了の条件（`verify.sh`）。指示は `CLAUDE.md` が `AGENTS.md` を取り込む | 既定のモードは Manual（`default`）にしてある。確認の画面で「auto に切り替える」を選ばない |
| Codex | 差分のレビュー（`/review`）。サンドボックスの中で、確認を減らして進めたい実装 | Spec の場所、完了の条件。レビューでは、比べる相手のブランチと、照らす Spec | プロジェクトを信頼しないと `.codex/config.toml` が読まれない。`.git` に書けないので、コミットで承認を求められることがある。`.agents/` に書けないので、Skill の編集は任せない |

どちらのツールでも、実装した側とは別のツールにレビューさせる。同じ指示と同じ Spec を読んでいても、見落とす所が違う。

## 違いが出る場所

| 観点 | Claude Code | Codex |
|---|---|---|
| 指示ファイル | `CLAUDE.md`（`@AGENTS.md` で取り込む） | `AGENTS.md` をそのまま読む |
| 承認 | 権限のルール（allow / ask / deny）とモード。`.claude/settings.json` | 承認ポリシー（`on-request` / `never`）。`.codex/config.toml` |
| サンドボックス | ネイティブの Windows では使えない。権限のルールと Hook で守る | OS の機能で強制する。`workspace-write` は、作業フォルダの外、`.git`、`.codex`、`.agents` への書き込みと、ネットワークを止める |
| 設定が読まれる条件 | allow は、フォルダを信頼したあとに効く。deny と ask は、その前から効く | プロジェクトを信頼したときだけ、`.codex/` の設定が読まれる |
| 対話中の切り替え | `Shift+Tab`（モード）、`/permissions`（ルール） | `/permissions` |
| レビュー機能 | `/code-review`（今のブランチの差分。`--fix`、`--comment` がある） | `/review`（比べる相手を選ぶ。作業ツリーは変更しない）。シェルからは `codex review --base <ブランチ>` |
| Skill の置き場所 | `.claude/skills/<名前>/SKILL.md`。`/<名前>` で呼ぶ | `.agents/skills/<名前>/SKILL.md`。`$<名前>` で呼ぶ |
| MCP の登録 | `.mcp.json`（初回に承認） | `.codex/config.toml` の `[mcp_servers.<名前>]` |
| Hooks の定義 | `.claude/settings.json` の `hooks`。登録すれば動く | `.codex/hooks.json`（または `config.toml` の `[hooks]`）。`/hooks` で内容を確かめて信頼するまで動かない |
| サブエージェントの定義 | `.claude/agents/<名前>.md`（Markdown と frontmatter）。使えるツールを定義ごとに絞れる | `.codex/agents/<名前>.toml`。権限とサンドボックスは親から引き継ぎ、定義では変えられない |
| 巻き戻し | チェックポイント（`/rewind`）がある | 作業の前後に Git でコミットして戻れるようにする |
| セッションの再開 | `claude --continue`、`/resume` | `codex resume --last`、`/resume` |

このリポジトリでは、Hook は Claude Code の側だけに定義している。サブエージェントは、検証役の `verifier` だけを両方に定義している（`.claude/agents/verifier.md` と `.codex/agents/verifier.toml`）。
