# 一次リソース一覧

ツールの仕様は変わる。コマンド名や設定の書式で迷ったら、まとめ記事ではなく、ここにある公式の文書を確かめる。URL は 2026-12-03 に確認したもの。

## Claude Code

| 文書 | URL | 何を確かめるときに見るか |
|---|---|---|
| 文書の一覧 | https://code.claude.com/docs/llms.txt | どのページがあるか |
| インストール | https://code.claude.com/docs/en/setup | 入れ方、更新、必要な環境 |
| 指示ファイル | https://code.claude.com/docs/en/memory | `CLAUDE.md` の置き場所、`@` での取り込み、`AGENTS.md` を読む条件、長さの目安 |
| コマンド | https://code.claude.com/docs/en/commands | スラッシュコマンドの名前と動作 |
| セッション | https://code.claude.com/docs/en/sessions | 再開、圧縮、新しい会話 |
| 権限 | https://code.claude.com/docs/en/permissions | allow / ask / deny の書き方 |
| 権限モード | https://code.claude.com/docs/en/permission-modes | モードの種類と切り替え、プランモード |
| 設定 | https://code.claude.com/docs/en/settings | 設定ファイルの場所と優先順位 |
| チェックポイント | https://code.claude.com/docs/en/checkpointing | 巻き戻せるものと、巻き戻せないもの |
| Hooks | https://code.claude.com/docs/en/hooks | イベント名、入力の JSON、終了コード |
| Skills | https://code.claude.com/docs/en/skills | `SKILL.md` の書式と置き場所 |
| MCP | https://code.claude.com/docs/en/mcp | サーバーの登録、スコープ、`.mcp.json` |
| サブエージェント | https://code.claude.com/docs/en/sub-agents | 定義の書式、呼び出し方 |
| 作業ツリー | https://code.claude.com/docs/en/worktrees | `--worktree`、分岐元の設定 |
| プラグイン | https://code.claude.com/docs/en/discover-plugins | 導入範囲、無効化、アンインストール |
| 非対話の実行 | https://code.claude.com/docs/en/headless | `claude -p`、出力の形式 |
| 更新履歴 | https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md | 版ごとの変更 |

## Codex

| 文書 | URL | 何を確かめるときに見るか |
|---|---|---|
| 文書の一覧 | https://learn.chatgpt.com/docs/llms.txt | どのページがあるか |
| Codex CLI | https://learn.chatgpt.com/docs/codex/cli | 入れ方、更新 |
| コマンド | https://learn.chatgpt.com/docs/developer-commands?surface=cli | CLI のコマンドとスラッシュコマンド |
| AGENTS.md | https://learn.chatgpt.com/docs/agent-configuration/agents-md | 読み込みの順序、大きさの上限 |
| 設定の基本 | https://learn.chatgpt.com/docs/config-file/config-basic | `config.toml` の場所と優先順位、プロジェクトの信頼 |
| 設定リファレンス | https://learn.chatgpt.com/docs/config-file/config-reference | 設定項目の名前と値 |
| 承認とセキュリティ | https://learn.chatgpt.com/docs/agent-approvals-security | 承認ポリシー、起動時のフラグ |
| サンドボックス | https://learn.chatgpt.com/docs/sandboxing | 止める範囲、OS ごとの実装 |
| Windows のサンドボックス | https://learn.chatgpt.com/docs/windows/windows-sandbox | Windows での実装の種類と準備 |
| Skills | https://learn.chatgpt.com/docs/build-skills | `SKILL.md` の書式と置き場所 |
| MCP | https://learn.chatgpt.com/docs/extend/mcp | サーバーの登録、`config.toml` の書式 |
| Hooks | https://learn.chatgpt.com/docs/hooks | 置き場所、イベント名、信頼の操作 |
| サブエージェント | https://learn.chatgpt.com/docs/agent-configuration/subagents | 定義の書式、権限の引き継ぎ |
| 非対話の実行 | https://learn.chatgpt.com/docs/non-interactive-mode | `codex exec`、`--json` |
| コードレビュー | https://learn.chatgpt.com/docs/code-review | `/review`、`codex review` |
| GitHub でのレビュー | https://learn.chatgpt.com/docs/third-party/github | `@codex review` |
| モデル | https://learn.chatgpt.com/docs/models | 使えるモデルの名前 |
| 料金 | https://learn.chatgpt.com/docs/pricing | プランと利用枠 |
| 更新情報 | https://learn.chatgpt.com/docs/whats-new | 新しい機能 |
| リリースノート | https://github.com/openai/codex/releases | 版ごとの変更 |

## 共通の形式と、公開ハーネス

| 文書 | 運営元 | URL | 何を確かめるときに見るか |
|---|---|---|---|
| AGENTS.md | Agentic AI Foundation（Linux Foundation） | https://agents.md/ | 形式、対応ツール、置き場所の優先順 |
| Model Context Protocol | MCP プロジェクト | https://modelcontextprotocol.io/ | MCP の考え方、サーバーの作り方の入門 |
| MCP Python SDK ドキュメント | MCP プロジェクト | https://py.sdk.modelcontextprotocol.io/ | `MCPServer` の書き方、起動方法、v1 からの移行 |
| MCP Python SDK リポジトリ | MCP プロジェクト | https://github.com/modelcontextprotocol/python-sdk | 現行の版、変更履歴 |
| oh-my-claudecode | Yeachan Heo | https://github.com/Yeachan-Heo/oh-my-claudecode | 公開ハーネスの構成、現行のコマンド名、なくなった名前（`docs/MIGRATION.md`） |

## 開発の道具

| 文書 | 運営元 | URL | 何を確かめるときに見るか |
|---|---|---|---|
| uv ドキュメント | Astral | https://docs.astral.sh/uv/ | 入れ方、`uv sync`・`uv run`・`uv add`、Python の版の管理 |
| uv を GitHub Actions で使う | Astral | https://docs.astral.sh/uv/guides/integration/github/ | CI の書き方、setup-uv の現行の版 |
| Git 公式サイト | Git プロジェクト | https://git-scm.com/ | 入れ方、現行の版 |
| Git リファレンス | Git プロジェクト | https://git-scm.com/docs | `git worktree`・`git restore`・`git switch`・`git add` の書式 |
| GitHub CLI マニュアル | GitHub | https://cli.github.com/manual/ | `gh pr create`・`gh pr checks`・`gh run watch` の書式 |
| GitHub Actions ドキュメント | GitHub | https://docs.github.com/en/actions | ワークフローの書式、トリガー、権限 |
| Python ダウンロード | Python Software Foundation | https://www.python.org/downloads/ | 現行の版と、サポートの期限 |
| FastAPI ドキュメント | FastAPI | https://fastapi.tiangolo.com/ | 起動方法（`fastapi dev`）、テスト、依存の入れ方 |
| Pydantic ドキュメント | Pydantic | https://docs.pydantic.dev/ | モデルの書き方、mypy プラグインの設定 |
| pytest ドキュメント | pytest-dev | https://docs.pytest.org/ | テストの書き方、設定 |
| Ruff ドキュメント | Astral | https://docs.astral.sh/ruff/ | `ruff check`・`ruff format`、ルールの選び方 |
| mypy ドキュメント | mypy プロジェクト | https://mypy.readthedocs.io/ | 型チェックの設定、エラーの読み方 |

## 考え方の出典

| 記事 | 運営元 | URL | 何が書いてあるか |
|---|---|---|---|
| The Anatomy of an Agent Harness | LangChain | https://www.langchain.com/blog/the-anatomy-of-an-agent-harness | 「エージェント＝モデル＋ハーネス」の定義と、ハーネスの構成要素 |
| Harness engineering: leveraging Codex in an agent-first world | OpenAI | https://openai.com/index/harness-engineering/ | `AGENTS.md` を目次として使う事例 |
| Effective harnesses for long-running agents | Anthropic | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | 初期化、進捗の記録、セッションをまたぐ引き継ぎ |
| Harness design for long-running application development | Anthropic | https://www.anthropic.com/engineering/harness-design-long-running-apps | モデルが新しくなったときにハーネスを見直す考え方 |
| Building effective agents | Anthropic | https://www.anthropic.com/engineering/building-effective-agents | ワークフローとエージェントの違い、単純な構成から始める方針 |
| Effective context engineering for AI agents | Anthropic | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | コンテキストの絞り方、圧縮、メモ、サブエージェント |
| How we built our multi-agent research system | Anthropic | https://www.anthropic.com/engineering/multi-agent-research-system | マルチエージェントのトークン消費、向く作業と向かない作業 |
| Writing a good CLAUDE.md | HumanLayer | https://www.humanlayer.dev/blog/writing-a-good-claude-md | 指示ファイルの WHAT・WHY・HOW、長さの目安 |

## 仕様が変わったときの確かめ方

1. 手元の版を確かめる（`claude --version`、`codex --version`、`uv --version`）。
2. 上の表の公式の文書で、該当のページを読む。Claude Code と Codex は、URL の末尾に `.md` を付けると Markdown 版が取れる。
3. 更新履歴（リリースノート）で、いつ変わったかを確かめる。
4. 自分のリポジトリの設定と `docs/` を直し、`bash scripts/verify.sh` と、Hook の手での確認を通す。
