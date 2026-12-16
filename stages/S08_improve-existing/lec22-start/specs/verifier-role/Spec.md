# Spec: 完了前の検証役を置く

`docs/harness-analysis/oh-my-claudecode.md` の「取り入れたい設計」から、1つだけを取り入れる。

## 目的

実装したエージェント自身が「完了した」と判断している。`verify.sh` はテストやリントの失敗を見つけるが、Spec の完了基準を満たしているかどうかは確かめない。実装した役とは別の役に、完了基準を1つずつ確かめさせる。

## 作業範囲（やること）

- 検証役のサブエージェント `verifier` を、Claude Code と Codex の両方に定義する。
  - Spec の完了基準を1つずつ確かめ、基準ごとに「満たす／満たさない／確かめられない」と根拠を返す。
  - `bash scripts/verify.sh` を自分で実行する。
  - ファイルは変更しない。
- `AGENTS.md` に、Spec のある作業では完了を報告する前に `verifier` に確かめさせる、という決まりを1行足す。
- 取り入れた理由と、前後の違いを `docs/decisions/` に残す。

## やらないこと

- Hook の追加（検証役を自動で起動する仕組みは作らない）。
- 計画役など、ほかの役割の追加。
- 公開ハーネスのファイルをそのままコピーすること。

## 変えてよいファイル

- `.claude/agents/verifier.md`（新規）、`.codex/agents/verifier.toml`（新規）
- `AGENTS.md`、`docs/multi-agent.md`、`docs/tool-roles.md`
- `docs/decisions/0001-verifier-role.md`（新規）

## 完了基準

- [ ] Claude Code で「verifier サブエージェントに `specs/faq-input-validation/Spec.md` の完了基準を確かめさせて」と頼むと、基準ごとの結果の表が返る。
- [ ] Codex で同じことを頼むと、同じ書式の表が返る。
- [ ] 確かめたあと、`git status` に変更が出ない（検証役がファイルを変えていない）。
- [ ] `docs/decisions/0001-verifier-role.md` に、取り入れた理由と、前後の違いが書かれている。

## 未決の点

なし。
