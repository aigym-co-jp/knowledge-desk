# Skills と MCP

## 部品の使い分け

| 部品 | 役割 | 使う場面 |
|---|---|---|
| Hooks | 決まった時点で、必ずスクリプトを動かす | 判断の要らない決まりを守らせる（危険なコマンドを止める、整形する） |
| Skills | くり返す手順と書式を、名前を付けて置いておく | 手順が決まっている作業（リリースノートを書く） |
| MCP | 外の情報源や道具を、ツールとしてつなぐ | リポジトリの外にある情報を見る（チケット） |

## Skills

| Skill | すること | 呼び方 |
|---|---|---|
| `release-notes` | 前回以降のコミットから、決まった書式のリリースノートを作り、`docs/release-notes.md` に追記する | Claude Code は `/release-notes`、Codex は `$release-notes`。どちらも「リリースノートを書いて」と頼めば自分で選ぶ |
| `doc-sync-check` | コードと文書（`docs/`、`README.md`、進行中の Spec）の食い違いを調べて、一覧にして報告する。コードは変更しない | Claude Code は `/doc-sync-check`、Codex は `$doc-sync-check`。「文書が古くなっていないか確かめて」でもよい |

### 置き場所

| ツール | 読む場所 | このリポジトリでの扱い |
|---|---|---|
| Claude Code | `.claude/skills/<名前>/SKILL.md` | 実体。編集するのはこちら |
| Codex | `.agents/skills/<名前>/SKILL.md` | コピー。手で編集しない |

Skill を足した・直したあとは、次を実行してコピーをそろえる。

```bash
uv run python scripts/sync_skills.py          # コピーする
uv run python scripts/sync_skills.py --check  # そろっているか確かめる
```

### シンボリックリンクにしていない理由

どちらのツールも、Skill のフォルダがシンボリックリンクでも読める。それでもコピーにしているのは、Windows で次の問題があるため。

- リンクを作るのに、開発者モードか管理者権限が要る。
- Git は、設定（`core.symlinks`）が無効だと、リンクをただのテキストファイルとして取り出す。その場合、Skill が読み込まれない。

コピーにすると、どの OS でも clone しただけで両方のツールから使える。代わりに、実体とコピーがずれるおそれがあるので、`--check` で確かめる。

### 書くときの注意

- frontmatter は `name` と `description` だけにする。この2つは両方のツールで通じる。片方のツールだけの項目は書かない。
- `description` には、何をするかに加えて、いつ使い、いつ使わないかを書く。エージェントはこれを見て、使うかどうかを決める。
- Codex は、サンドボックスが `workspace-write` のとき `.agents/` に書き込めない。Skill の編集とコピーは、人か Claude Code が行う。

## MCP

| サーバー | ツール | 中身 |
|---|---|---|
| `tickets` | `list_tickets`、`get_ticket` | `mcp_server/tickets.json` のチケット（要望、不具合報告） |

| ツール | 登録の場所 | 確かめ方 |
|---|---|---|
| Claude Code | `.mcp.json`（プロジェクトで共有） | セッションの中で `/mcp`。シェルからは `claude mcp list` |
| Codex | `.codex/config.toml` の `[mcp_servers.tickets]` | セッションの中で `/mcp` |

- Claude Code は、`.mcp.json` のサーバーを初めて使うときに、承認を求める。
- Codex は、プロジェクトを信頼しているときだけ `.codex/config.toml` を読む。
- サーバーは `uv run python mcp_server/ticket_server.py` で起動する。ツールは、リポジトリの直下で起動すること。

### つなぐサーバーを増やしすぎない

- ツールの数が増えると、エージェントはどれを使うかを選び間違えやすくなる。説明の似たツールを並べない。
- Claude Code は、既定ではツールの定義を必要になってから読み込むので、サーバーを足してもコンテキストはあまり減らない。この仕組みを切った場合（`ENABLE_TOOL_SEARCH=false` など）は、すべての定義が最初から読み込まれる。
- Codex は、サーバーを足すたびにコンテキストが増え、利用枠を多く使う。使わないサーバーは無効にする。
