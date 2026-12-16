# ナレッジデスク（講座「ハーネスエンジニアリング」配布リポジトリ）

社内のよくある質問（FAQ）を登録・参照する API です。FastAPI で作っています。講座では、このアプリを題材に、Claude Code と Codex のハーネス（指示、計画、権限、検証、引き継ぎ、レビューの仕組み）を、講を追うごとに足していきます。

リポジトリ: https://github.com/aigym-co-jp/knowledge-desk

`main` ブランチは、事前準備の確認に使います。各講の演習は、講ごとの開始ブランチから始めます。

## 1. 必要なもの

| 道具 | 確かめるコマンド | 備考 |
|---|---|---|
| Git | `git --version` | Windows は Git for Windows を入れる。Git Bash を使う |
| uv | `uv --version` | Python 3.13 は uv が自動で用意する。別に入れなくてよい |
| GitHub CLI | `gh --version`、`gh auth status` | プルリクエストと CI を扱う講（第19・20・24講）で使う |
| Claude Code | `claude --version` | |
| Codex CLI | `codex --version` | |

インストールの手順は、事前資料を見てください。

## 2. 事前準備の確認

```bash
git clone https://github.com/aigym-co-jp/knowledge-desk.git knowledge-desk
cd knowledge-desk
uv sync
bash scripts/verify.sh
```

最後に `verify: すべて通りました` と出れば、準備はできています。Windows では、Git Bash で実行してください。

`verify.sh` は、次の4つを順に実行します。

| 順 | 検証 | コマンド |
|---|---|---|
| 1 | テスト | `uv run pytest` |
| 2 | リント | `uv run ruff check .` |
| 3 | 整形の確認 | `uv run ruff format --check .` |
| 4 | 型チェック | `uv run mypy app` |

## 3. アプリを動かす

```bash
uv run fastapi dev
```

ブラウザで http://127.0.0.1:8000/docs を開くと、API を試せます。止めるときは `Ctrl+C` を押します。

`main` ブランチのエンドポイント:

| メソッド | パス | 内容 |
|---|---|---|
| GET | `/faqs` | FAQ の一覧 |
| GET | `/faqs/{id}` | FAQ を1件取得 |
| POST | `/faqs` | FAQ を登録 |

データはメモリ上に持ちます。起動時に `app/data/faqs.json` のサンプルを読み込み、再起動すると元に戻ります。

## 4. ブランチの使い方

各講の最初に、その講の開始ブランチへ切り替えます。

```bash
git switch lec05-start     # 第5講を始めるとき
uv sync                    # 依存が変わる講があるので、切り替えたら毎回実行する
```

自分の作業を残したいときは、開始ブランチから自分用のブランチを作って進めます。

```bash
git switch -c my-lec05 lec05-start
```

前の講の作業が途中でも、次の講の開始ブランチへ切り替えれば、そこから始められます。切り替える前に、作業中の変更はコミットするか、`git stash` で退避してください。

| ブランチ | 使う講 | 状態 |
|---|---|---|
| `main` | 第1講 | 事前準備の確認用。アプリの最初の状態に、`verify.sh` と第26講のひな形を足したもの |
| `no-harness` | 第2講 | ハーネスのない状態（アプリだけ） |
| `with-harness` | 第2講 | 同じアプリに、`AGENTS.md` と `verify.sh` を足した状態 |
| `lec03-start` | 第3講 | アプリだけの状態から始める |
| `lec03-done` | 第3講 | 第3講の完成例 |
| `lec04-start` 〜 `lec25-start` | 第4講〜第25講 | 前の講までを終えた状態。その講で使うひな形が `templates/` に入っている |
| `lec12-start` | 第12講 | 3つの失敗場面を再現するための状態。`verify.sh` は失敗する |
| `lec22-start` | 第22講 | ページ送りの不具合が入っている。`verify.sh` は通る |
| `lec26-start` | 第26講 | 第25講までを終えた完成の状態。すべてのひな形と、一次リソース一覧（`docs/primary-resources.md`）がある |

講が進むと、`AGENTS.md`、`docs/`、`.claude/`、`.codex/`、`scripts/` などが増えていきます。完成の状態を先に見たいときは、`lec26-start` を見てください。

セクションごとに、各講の開始の状態を並べたフォルダ [`stages/`](stages/README.md) もあります。GitHub 上で段階を見比べるときに使ってください。演習はブランチを切り替えて行います。

## 5. このブランチにあるもの

```text
app/                  アプリ本体（FastAPI）
tests/                テスト（pytest）
scripts/verify.sh     検証をまとめて実行する
templates/            第26講で使う、適用チェックリストと適用計画のひな形
docs/primary-resources.md   一次リソース一覧（第27講）
stages/               各講の開始の状態をセクションごとに並べた参照用のフォルダ（検証の対象外）
```

## 6. うまくいかないとき

| 症状 | 確かめること |
|---|---|
| `uv sync` が失敗する | `uv --version` で uv が入っているか。ネットワークにつながっているか |
| `bash` が見つからない（Windows） | Git for Windows を入れ、ターミナルを開き直す |
| `verify.sh` が途中で止まる | 止まった所の見出し（`== 2/4 リント ==` など）と、その下の出力を読む |
| ブランチを切り替えたらテストが失敗する | `uv sync` を実行し直す |

## 7. ライセンス

MIT License です。全文は [LICENSE](LICENSE) を見てください。各講のブランチにも同じ条件が適用されます。
