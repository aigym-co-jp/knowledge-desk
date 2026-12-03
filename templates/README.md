# templates/

講座の演習で使う、ひな形とサンプルの置き場です。コピーして使います。アプリの動作には関係しません。

| ファイル | 使う講 | 使い方 |
|---|---|---|
| `Spec.template.md` | 第4講〜 | `specs/<機能名>/Spec.md` にコピーして埋める |
| `Plan.template.md` | 第4講〜 | `specs/<機能名>/Plan.md` にコピーして埋める |
| `PROGRESS.template.md` | 第5講〜 | リポジトリ直下の `PROGRESS.md` にコピーして、作業の途中経過を書く |
| `claude-settings.sample.json` | 第6講 | `.claude/settings.json` を書くときの形の見本（allow / ask / deny と既定のモード） |
| `codex-config.sample.toml` | 第6講 | `.codex/config.toml` を書くときの見本（承認とサンドボックス） |
| `hooks/pre_tool_use.template.py` | 第8講 | `.claude/hooks/` にコピーして、止めたいコマンドの条件を書く |
| `hooks/hooks-settings.sample.json` | 第8講 | `.claude/settings.json` の `hooks` に書き足すときの形の見本 |
| `SKILL.template.md` | 第9講 | `.claude/skills/<名前>/SKILL.md` にコピーして、手順と出力の書式を書く |
| `verify.template.sh` | 第10講 | `scripts/verify.sh` にコピーして、4つの検証コマンドを書く |
| `hooks/stop.template.py` | 第10講 | `.claude/hooks/` にコピーして、終了前の確認を書く |
| `lec10/planted-bug.patch` | 第10講 | 検証ループの演習用。`git apply templates/lec10/planted-bug.patch` で、わざと不具合を入れる（テスト・リント・整形・型チェックが1つずつ失敗する） |
| `troubleshooting.template.md` | 第12講 | `docs/troubleshooting.md` にコピーして、切り分けの早見表を作る |
| `agents/subagent.template.md` | 第13講 | `.claude/agents/<名前>.md` にコピーして、役割・使えるツール・返す書式を書く |
| `tool-roles.template.md` | 第15講 | `docs/tool-roles.md` にコピーして、2通りの分担の結果と使い分けの表を書く |
| `harness-analysis.template.md` | 第16講 | `docs/harness-analysis/<名前>.md` にコピーして、公開ハーネスを5つの観点で表にまとめる |
| `PRD.template.md` | 第18講 | `docs/prd/<機能名>.md` にコピーして、短い PRD を書く |
| `ci.workflow.template.yml` | 第20講 | `.github/workflows/ci.yml` にコピーして、CI で `verify.sh` を実行する |
| `failure-log.template.md` | 第25講 | `docs/failure-log.md` にコピーして、失敗を原因別に記録する |
| `adoption-checklist.md` | 第26講 | 自分のリポジトリを、指示・計画・権限・検証・引き継ぎ・レビューの6区分で点検する |
| `adoption-plan.template.md` | 第26講 | 最初に入れる部品3つと、入れる順番、完了基準を書く |
