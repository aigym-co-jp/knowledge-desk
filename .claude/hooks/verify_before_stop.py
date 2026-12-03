"""Stop フック: コードに変更があるときは、検証が通るまで終わらせない。

Claude が応答を終えようとするたびに呼ばれる。

- app/、tests/、scripts/、mcp_server/、.claude/skills/ に未コミットの変更がなければ、何もしない。
- 変更があれば scripts/verify.sh を実行する。
  - 通れば、そのまま終わらせる。
  - 失敗したら、出力の末尾を標準エラーに書いて終了コード 2 で終わる。
    Claude は止まらずに、失敗を直す作業を続ける。
- 同じセッションで失敗が MAX_BLOCKS 回続いたら、それ以上は続けさせない。
  人に知らせて終わらせる（直らない失敗で、いつまでも回り続けないため）。
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
WATCHED = ["app", "tests", "scripts", "mcp_server", ".claude/skills"]
MAX_BLOCKS = int(os.environ.get("VERIFY_STOP_MAX", "3"))
STATE_PATH = ROOT / ".claude" / "verify_stop_state.json"
TAIL_LINES = 40


def has_changes() -> bool:
    result = subprocess.run(
        ["git", "status", "--porcelain", "--", *WATCHED],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    return bool(result.stdout.strip())


def read_count(session_id: str) -> int:
    try:
        state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return 0
    if state.get("session_id") != session_id:
        return 0
    return int(state.get("count", 0))


def write_count(session_id: str, count: int) -> None:
    state = {"session_id": session_id, "count": count}
    STATE_PATH.write_text(json.dumps(state), encoding="utf-8")


def main() -> int:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    session_id = str(payload.get("session_id", ""))

    if not has_changes():
        if STATE_PATH.exists():
            write_count(session_id, 0)
        return 0

    # Windows では、PATH の順で探した bash（Git Bash）を使う
    bash = shutil.which("bash")
    if bash is None:
        print("bash が見つからないため、verify.sh を実行できません。", file=sys.stderr)
        return 1

    result = subprocess.run(
        [bash, "scripts/verify.sh"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if result.returncode == 0:
        if STATE_PATH.exists():
            write_count(session_id, 0)
        return 0

    count = read_count(session_id) + 1
    write_count(session_id, count)

    if count > MAX_BLOCKS:
        # 上限を超えた。続けさせずに、人へ知らせて終わる。
        message = (
            f"scripts/verify.sh が {MAX_BLOCKS} 回続けて失敗したため、"
            "検証が通らないまま止まりました。人が出力を確かめてください。"
        )
        print(json.dumps({"systemMessage": message}, ensure_ascii=False))
        write_count(session_id, 0)
        return 0

    output = (result.stdout + result.stderr).strip().splitlines()
    tail = "\n".join(output[-TAIL_LINES:])
    print(
        "検証（bash scripts/verify.sh）が通っていません。"
        f"失敗を直して、もう一度実行してください（{count}/{MAX_BLOCKS} 回目）。\n"
        "テストの期待値を書き換えて通すのは禁止です。"
        "直せないときは、分かったことを報告して止まってください。\n"
        f"--- verify.sh の出力（末尾 {TAIL_LINES} 行）---\n{tail}",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
