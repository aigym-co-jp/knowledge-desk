"""PreToolUse フック: 取り消しのきかないコマンドを、実行の前に止める。

標準入力で受け取った JSON の tool_input.command を調べ、
止める対象なら、理由を標準エラーに書いて終了コード 2 で終わる。
"""

import json
import re
import sys

# (正規表現, 止める理由と代わりの方法)
BLOCKED: list[tuple[str, str]] = [
    (
        r"\brm\s+(-[a-zA-Z]*r[a-zA-Z]*f|-[a-zA-Z]*f[a-zA-Z]*r)\b",
        "rm -rf は使えません。消したいファイルを1つずつ指定するか、人に依頼してください。",
    ),
    (
        r"\bgit\s+push\b.*(--force\b|--force-with-lease\b|\s-f\b)",
        "git push の強制上書きは使えません。通常の git push を使い、拒否されたら人に報告してください。",
    ),
    (
        r"\bgit\s+reset\s+--hard\b",
        "git reset --hard は使えません。ファイル単位で git restore <ファイル> を使ってください。",
    ),
    (
        r"\bgit\s+clean\b.*-[a-zA-Z]*f",
        "git clean -f は使えません。消したい未追跡ファイルを、人に確認してから個別に消してください。",
    ),
]


def find_reason(command: str) -> str | None:
    """止める対象なら理由を返す。対象でなければ None を返す。"""
    for pattern, reason in BLOCKED:
        if re.search(pattern, command):
            return reason
    return None


def main() -> int:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[union-attr]

    if payload.get("tool_name") != "Bash":
        return 0

    command = payload.get("tool_input", {}).get("command", "")
    reason = find_reason(command)
    if reason is None:
        return 0

    print(f"フックが止めました: {reason}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
