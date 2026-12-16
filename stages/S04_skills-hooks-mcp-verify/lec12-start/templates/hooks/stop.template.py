"""Stop フックのひな形。

Claude が応答を終えようとするたびに呼ばれる。
終了コード 2 で終わると、Claude は止まらずに作業を続ける。
そのとき標準エラーに書いた文が、続ける理由として Claude に伝わる。

.claude/hooks/ にコピーし、TODO の所を書いて使う。
"""

import json
import sys


def main() -> int:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[union-attr]

    # すでにこのフックで続行させたあとなら、もう止めない（続けさせ続けないため）
    if payload.get("stop_hook_active"):
        return 0

    # TODO: 終わってよいかどうかを確かめる（例: 検証のスクリプトを実行する）
    is_ok = True

    if is_ok:
        return 0

    # TODO: 何が足りないか、次に何をすればよいかを書く
    print("まだ終われません。理由と、次にすることを書く", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
