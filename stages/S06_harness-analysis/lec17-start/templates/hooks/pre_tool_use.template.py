"""PreToolUse フックのひな形。

Claude Code は、ツールを実行する前に、このスクリプトの標準入力へ JSON を渡す。
終了コードで結果を知らせる。

  0 … 何もしない（ツールはそのまま実行される）
  2 … 止める（標準エラーに書いた文が、理由として Claude に伝わる）
  それ以外 … フック自体の失敗として扱われ、ツールは実行される

.claude/hooks/ にコピーし、TODO の所を書いて使う。
"""

import json
import sys


def main() -> int:
    # Windows でも日本語が文字化けしないよう、入出力を UTF-8 にそろえる
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[union-attr]

    tool_name = payload.get("tool_name", "")
    tool_input = payload.get("tool_input", {})

    if tool_name != "Bash":
        return 0

    command = tool_input.get("command", "")

    # TODO: 止めたいコマンドの条件に書き換える（例: "rm -rf" in command）
    is_blocked = "<止めたい文字列>" in command

    if is_blocked:
        # TODO: 何を止めたか、代わりにどうすればよいかを書く
        print("止めた理由と、代わりの方法を書く", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
