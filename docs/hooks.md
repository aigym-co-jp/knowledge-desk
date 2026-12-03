# Hooks

決まりのうち、判断が要らず、必ず守らせたいものは Hook にする。指示文（`AGENTS.md`）は守られないことがあるが、Hook は毎回動く。

## 登録している Hook

| イベント | 対象 | スクリプト | すること |
|---|---|---|---|
| PreToolUse | Bash | `.claude/hooks/block_dangerous_commands.py` | `rm -rf`、`git push --force`、`git reset --hard`、`git clean -f` を実行の前に止める |
| PreToolUse | Bash | `.claude/hooks/check_commit_message.py` | `git commit -m` の1行目が `<種類>: <要約>` の書式でなければ止める |
| PostToolUse | Edit、Write | `.claude/hooks/format_after_edit.py` | 編集された `.py` ファイルに `ruff format` をかける |
| Stop | — | `.claude/hooks/verify_before_stop.py` | コードに未コミットの変更があれば `scripts/verify.sh` を実行し、失敗したら終わらせない（詳しくは `docs/verification.md`） |

登録は `.claude/settings.json` の `hooks` にある。

コマンドを調べる Hook の `matcher` は `Bash` だけにしてある。Windows の Claude Code はコマンドを PowerShell ツールで実行することもあり、そのときは `matcher: "Bash"` の Hook が呼ばれない。このリポジトリでは `.claude/settings.json` の `env` で PowerShell ツールを切っている（`docs/permissions.md`）。PowerShell ツールを使う環境では、`matcher` を `Bash|PowerShell` にする（PowerShell ツールの入力も `tool_input.command` にコマンドが入る。スクリプトの `tool_name` の判定も合わせて直す）。

## 仕組み

- Claude Code は、Hook のスクリプトの標準入力に JSON を渡す（`tool_name`、`tool_input` など）。
- スクリプトは終了コードで結果を知らせる。

| 終了コード | 意味 |
|---|---|
| 0 | 何もしない |
| 2 | 止める。標準エラーに書いた文が、理由として Claude に伝わる |
| それ以外 | Hook 自体の失敗。操作は止まらない |

- スクリプトは Python で書いている。`jq` などの追加の道具は要らない。
- 呼び出しは `uv run --project "$CLAUDE_PROJECT_DIR" python <スクリプト>`。プロジェクトの `.venv` の Python で動く。

## 手で確かめる

リポジトリの直下で、JSON を標準入力に流す。

```bash
echo '{"tool_name":"Bash","tool_input":{"command":"rm -rf build"}}' \
  | uv run python .claude/hooks/block_dangerous_commands.py
echo $?   # 2 なら止まっている
```

```bash
echo '{"tool_name":"Bash","tool_input":{"command":"uv run pytest"}}' \
  | uv run python .claude/hooks/block_dangerous_commands.py
echo $?   # 0 ならそのまま実行される
```

## 動かないときの確認

1. Claude Code の `/hooks` で、正しいイベントの下に出ているか見る。
2. `matcher` がツール名と大文字・小文字まで一致しているか見る（`Bash`、`Edit|Write`）。
3. `.claude/settings.json` が正しい JSON か確かめる（コメントと末尾のカンマは使えない）。
4. 上の「手で確かめる」のコマンドで、スクリプトだけを動かし、終了コードを見る。止めたいのに 1 で終わっていないか確かめる（止めるのは 2）。
5. `claude --debug` で起動し、`~/.claude/debug/` のログを読む。

## 止めるコマンドを足すとき

`.claude/hooks/block_dangerous_commands.py` の `BLOCKED` に、正規表現と理由の組を足す。理由には、代わりにどうすればよいかを書く。
