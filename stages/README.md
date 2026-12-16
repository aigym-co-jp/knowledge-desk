# 段階フォルダ（stages）

講座の各講が始まる時点のリポジトリの中身を、セクションごとのフォルダに並べたものです。上から順に見ると、ナレッジデスクにハーネス（指示、計画、権限、検証、分担、レビューの仕組み）が少しずつ足されていく様子が分かります。

- **中身は各講の開始ブランチと同じです。** `stages/S02_context-session/lec04-start/` は、ブランチ `lec04-start` をそのまま置いたものです。
- **演習は、ブランチを切り替えて行ってください**（`git switch lec04-start`）。Hook、PR、CI、`git worktree` を使う講は、リポジトリの直下がアプリになっている必要があるためです。
- 段階フォルダは、GitHub 上で中身を見比べたり、前の講との違いを確かめたりするための参照用です。フォルダの中で `claude` や `verify.sh` を実行することは想定していません。
- 各講の模範解答は、次の講の開始の状態に入っています（例：第4講の模範解答は `lec05-start`）。ブランチで比べるときは `git diff lec04-start lec05-start` です。
- 第12講と第22講の開始の状態には、演習のためにわざと不具合を入れてあります。

| セクション | フォルダ | 講 | 状態 | ブランチ |
|---|---|---|---|---|
| S01 導入・ハーネスの構造 | [`S01_intro-harness/lec02-no-harness`](S01_intro-harness/lec02-no-harness/) | 第2講 | ハーネスのない状態（アプリだけ） | [`no-harness`](https://github.com/aigym-co-jp/knowledge-desk/tree/no-harness) |
| S01 導入・ハーネスの構造 | [`S01_intro-harness/lec02-with-harness`](S01_intro-harness/lec02-with-harness/) | 第2講 | 同じアプリに AGENTS.md と verify.sh を足した状態 | [`with-harness`](https://github.com/aigym-co-jp/knowledge-desk/tree/with-harness) |
| S02 コンテキスト・セッション管理 | [`S02_context-session/lec03-start`](S02_context-session/lec03-start/) | 第3講 | 開始：アプリだけの状態 | [`lec03-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec03-start) |
| S02 コンテキスト・セッション管理 | [`S02_context-session/lec03-done`](S02_context-session/lec03-done/) | 第3講 | 完成例：目次型の CLAUDE.md と AGENTS.md | [`lec03-done`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec03-done) |
| S02 コンテキスト・セッション管理 | [`S02_context-session/lec04-start`](S02_context-session/lec04-start/) | 第4講 | 開始：Spec と Plan のひな形 | [`lec04-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec04-start) |
| S02 コンテキスト・セッション管理 | [`S02_context-session/lec05-start`](S02_context-session/lec05-start/) | 第5講 | 開始：PROGRESS.md のひな形 | [`lec05-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec05-start) |
| S03 権限・作業委任・Git | [`S03_permissions-git/lec06-start`](S03_permissions-git/lec06-start/) | 第6講 | 開始：権限設定のサンプル | [`lec06-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec06-start) |
| S03 権限・作業委任・Git | [`S03_permissions-git/lec07-start`](S03_permissions-git/lec07-start/) | 第7講 | 開始：権限・承認・サンドボックスの設定済み | [`lec07-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec07-start) |
| S04 Skills・Hooks・MCP・検証ループ | [`S04_skills-hooks-mcp-verify/lec08-start`](S04_skills-hooks-mcp-verify/lec08-start/) | 第8講 | 開始：Hook のひな形 | [`lec08-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec08-start) |
| S04 Skills・Hooks・MCP・検証ループ | [`S04_skills-hooks-mcp-verify/lec09-start`](S04_skills-hooks-mcp-verify/lec09-start/) | 第9講 | 開始：MCP サーバーと Skill のひな形 | [`lec09-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec09-start) |
| S04 Skills・Hooks・MCP・検証ループ | [`S04_skills-hooks-mcp-verify/lec10-start`](S04_skills-hooks-mcp-verify/lec10-start/) | 第10講 | 開始：verify.sh と Stop フックのひな形 | [`lec10-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec10-start) |
| S04 Skills・Hooks・MCP・検証ループ | [`S04_skills-hooks-mcp-verify/lec11-start`](S04_skills-hooks-mcp-verify/lec11-start/) | 第11講 | 開始：verify.sh と Stop フックの完成 | [`lec11-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec11-start) |
| S04 Skills・Hooks・MCP・検証ループ | [`S04_skills-hooks-mcp-verify/lec12-start`](S04_skills-hooks-mcp-verify/lec12-start/) | 第12講 | 開始：わざと verify.sh が失敗する状態 | [`lec12-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec12-start) |
| S05 マルチエージェント・役割分担 | [`S05_multi-agent/lec13-start`](S05_multi-agent/lec13-start/) | 第13講 | 開始：サブエージェント定義のひな形 | [`lec13-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec13-start) |
| S05 マルチエージェント・役割分担 | [`S05_multi-agent/lec14-start`](S05_multi-agent/lec14-start/) | 第14講 | 開始：調査役とテスト作成役のサブエージェント | [`lec14-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec14-start) |
| S05 マルチエージェント・役割分担 | [`S05_multi-agent/lec15-start`](S05_multi-agent/lec15-start/) | 第15講 | 開始：使い分けの比較表のひな形 | [`lec15-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec15-start) |
| S06 既存ハーネスの分析 | [`S06_harness-analysis/lec16-start`](S06_harness-analysis/lec16-start/) | 第16講 | 開始：ハーネスの観点表のひな形 | [`lec16-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec16-start) |
| S06 既存ハーネスの分析 | [`S06_harness-analysis/lec17-start`](S06_harness-analysis/lec17-start/) | 第17講 | 開始：既存ハーネスを読み解いた表 | [`lec17-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec17-start) |
| S07 新規開発プロジェクト | [`S07_new-project/lec18-start`](S07_new-project/lec18-start/) | 第18講 | 開始：PRD のひな形 | [`lec18-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec18-start) |
| S07 新規開発プロジェクト | [`S07_new-project/lec19-start`](S07_new-project/lec19-start/) | 第19講 | 開始：PRD・Spec・Plan | [`lec19-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec19-start) |
| S07 新規開発プロジェクト | [`S07_new-project/lec20-start`](S07_new-project/lec20-start/) | 第20講 | 開始：CI ワークフローのひな形 | [`lec20-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec20-start) |
| S08 既存コードの改善プロジェクト | [`S08_improve-existing/lec21-start`](S08_improve-existing/lec21-start/) | 第21講 | 開始：文書をコードに合わせた状態 | [`lec21-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec21-start) |
| S08 既存コードの改善プロジェクト | [`S08_improve-existing/lec22-start`](S08_improve-existing/lec22-start/) | 第22講 | 開始：不具合報告チケット（わざと不具合あり） | [`lec22-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec22-start) |
| S08 既存コードの改善プロジェクト | [`S08_improve-existing/lec23-start`](S08_improve-existing/lec23-start/) | 第23講 | 開始：不具合を修正し再現テストを足した状態 | [`lec23-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec23-start) |
| S08 既存コードの改善プロジェクト | [`S08_improve-existing/lec24-start`](S08_improve-existing/lec24-start/) | 第24講 | 開始：サービス層のある構成 | [`lec24-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec24-start) |
| S09 評価・改善・まとめ | [`S09_evaluate-improve/lec25-start`](S09_evaluate-improve/lec25-start/) | 第25講 | 開始：失敗の記録のひな形 | [`lec25-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec25-start) |
| S09 評価・改善・まとめ | [`S09_evaluate-improve/lec26-start`](S09_evaluate-improve/lec26-start/) | 第26講 | 開始：適用チェックリストと適用計画のひな形（最終形） | [`lec26-start`](https://github.com/aigym-co-jp/knowledge-desk/tree/lec26-start) |

`no-harness` と `lec03-start` は同じ中身です（第2講と第3講で名前を分けています）。
