"""PreToolUse フック: コミットメッセージの書式を確かめる。

git commit -m "..." の1行目が「<種類>: <要約>」の形でなければ、実行の前に止める。
種類の一覧は docs/git-workflow.md にある。

メッセージをコマンドから読み取れないとき（-m がない、ファイルから読む、など）は止めない。
"""

import json
import re
import sys

KINDS = ["追加", "変更", "修正", "整理", "テスト", "文書", "設定", "教材"]
SUBJECT_PATTERN = re.compile(rf"^({'|'.join(KINDS)}): \S.*")


def extract_subject(command: str) -> str | None:
    """git commit のコマンドから、メッセージの1行目を取り出す。取り出せなければ None。"""
    if not re.search(r"\bgit\s+commit\b", command):
        return None
    match = re.search(r"""(?:-m|--message)[=\s]+(["'])(.*?)\1""", command, re.DOTALL)
    if match is None:
        return None
    message = match.group(2)
    # -m "$(cat <<'EOF' ... EOF)" の形では、ヒアドキュメントの中身がメッセージになる
    if message.lstrip().startswith("$(cat <<"):
        message = message.split("\n", 1)[1] if "\n" in message else ""
    for line in message.splitlines():
        if line.strip():
            return line.strip()
    return None


def main() -> int:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[union-attr]

    if payload.get("tool_name") != "Bash":
        return 0

    subject = extract_subject(payload.get("tool_input", {}).get("command", ""))
    if subject is None or SUBJECT_PATTERN.match(subject):
        return 0

    print(
        "フックが止めました: コミットメッセージの1行目が決まりの書式ではありません。\n"
        f"  いまの1行目: {subject}\n"
        "  正しい書式  : <種類>: <要約>（例: 追加: ヘルスチェックのエンドポイント）\n"
        f"  種類        : {'、'.join(KINDS)}（コロンは半角、そのあとに半角の空白を1つ）\n"
        "書式を直して、もう一度コミットしてください。",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
