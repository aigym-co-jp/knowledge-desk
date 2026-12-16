# 権限と作業範囲の設定

エージェントに任せる範囲は、指示文ではなく設定ファイルで決める。

## 任せ方の方針

| 操作 | 扱い | 理由 |
|---|---|---|
| テスト、リント、整形、型チェックの実行 | 確認なしで許可 | 何度実行しても害がなく、結果をすぐ確かめられる |
| `git status`、`git diff`、`git log` | 確認なしで許可 | 読むだけ |
| ファイルの編集 | そのつど確認（既定のモード） | 差分を見てから決める |
| `git commit` | 毎回確認 | コミットの前に、人が差分の要約を読む決まりを、確認の画面で守らせる |
| `git push`、依存の追加（`uv add`） | 毎回確認 | リポジトリの外に影響する。取り消しに手間がかかる |
| `.env`、`secrets/` の読み取り | 拒否 | 秘密情報 |
| `config/production.json` の編集 | 拒否 | 本番の設定 |
| `app/data/` の編集 | 拒否 | サンプルデータはテストの前提。変えるときは人が行う |

## Claude Code

| ファイル | 中身 | コミット |
|---|---|---|
| `.claude/settings.json` | チームで共有する権限（上の表） | する |
| `.claude/settings.local.json` | 自分だけの許可（確認画面で「今後は聞かない」を選ぶと、ここに保存される） | しない（`.gitignore` に入れてある） |

- 判定の順は deny → ask → allow。deny に当たった操作は、allow に書いても通らない。
- 既定のモードは `default`（画面の表示は Manual）にしてある。操作のたびに確認が出る。
- `Read` の deny は、Read ツールのほかに `cat` などのコマンドでの読み取りも止める。ただし、Python などのスクリプトが自分でファイルを開く読み取りは止められない。
- `.claude/settings.json` の allow は、このフォルダを信頼すると答えたあとに効く。
- `.claude/settings.json` の `env` で `CLAUDE_CODE_USE_POWERSHELL_TOOL` を `"0"` にして、PowerShell ツールを切ってある。Windows の Claude Code は、コマンドを Bash ツール（Git Bash）でも PowerShell ツールでも実行でき、PowerShell ツールで実行したコマンドには `Bash(...)` のルールが当たらない（`PowerShell(...)` という別のルールになる）。ツールを Bash にそろえれば、ルールは Bash の形だけで済む。macOS と Linux では、この変数を書いても動きは変わらない。設定を変えたら Claude Code を起動し直す。

## Codex

| ファイル | 中身 | コミット |
|---|---|---|
| `.codex/config.toml` | 承認（`on-request`）とサンドボックス（`workspace-write`） | する |
| `~/.codex/config.toml` | 自分の設定と、プロジェクトを信頼した記録 | —（リポジトリの外） |

- `.codex/config.toml` は、プロジェクトを信頼したときだけ読み込まれる。
- `workspace-write` では、作業フォルダの外への書き込みが止まる。作業フォルダの中でも、`.git`、`.codex`、`.agents` には書き込めない。ネットワークも既定で使えない。
- このため、Codex に `git commit` を頼むと、承認を求められることがある。

## 個人の設定を足すとき

共有の設定は変えずに、個人用のファイルに足す。

- Claude Code: `.claude/settings.local.json`
- Codex: `~/.codex/config.toml`
