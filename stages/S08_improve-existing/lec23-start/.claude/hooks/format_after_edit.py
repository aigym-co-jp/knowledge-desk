"""PostToolUse フック: Claude が編集した Python ファイルを整形する。

標準入力で受け取った JSON の tool_input.file_path が .py のときだけ、
そのファイルに ruff format をかける。ほかのファイルには触れない。
"""

import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[union-attr]

    file_path = payload.get("tool_input", {}).get("file_path", "")
    if not file_path.endswith(".py"):
        return 0

    path = Path(file_path)
    if not path.is_file():
        return 0

    # このスクリプトと同じ Python（プロジェクトの .venv）に入っている ruff を使う
    result = subprocess.run(
        [sys.executable, "-m", "ruff", "format", str(path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if result.returncode != 0:
        # 整形の失敗は、編集を止める理由にしない。内容だけ知らせる。
        print(f"ruff format に失敗しました: {result.stderr.strip()}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
