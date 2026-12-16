"""Skill を Claude Code 用の置き場から Codex 用の置き場へコピーする。

  実体（編集するのはこちら）: .claude/skills/
  コピー（Codex が読む）    : .agents/skills/

使い方:
  uv run python scripts/sync_skills.py          コピーして、そろえる
  uv run python scripts/sync_skills.py --check  そろっているか確かめる（ずれていれば終了コード 1）

シンボリックリンクにしていない理由は docs/skills-and-mcp.md を参照。
"""

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / ".claude" / "skills"
TARGET = ROOT / ".agents" / "skills"


def read_files(base: Path) -> dict[str, bytes]:
    """フォルダの中のファイルを、相対パス → 中身 の辞書で返す。改行は LF にそろえる。"""
    if not base.is_dir():
        return {}
    return {
        path.relative_to(base).as_posix(): path.read_bytes().replace(b"\r\n", b"\n")
        for path in sorted(base.rglob("*"))
        if path.is_file()
    }


def find_differences() -> list[str]:
    source = read_files(SOURCE)
    target = read_files(TARGET)
    messages = []
    for name in sorted(source.keys() | target.keys()):
        if name not in target:
            messages.append(f"コピーがない: .agents/skills/{name}")
        elif name not in source:
            messages.append(f"実体がない: .agents/skills/{name}")
        elif source[name] != target[name]:
            messages.append(f"中身が違う: {name}")
    return messages


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    check_only = "--check" in sys.argv[1:]

    if check_only:
        differences = find_differences()
        if differences:
            print(
                "Skill の実体（.claude/skills）とコピー（.agents/skills）がずれています。"
            )
            for message in differences:
                print(f"  - {message}")
            print("直し方: uv run python scripts/sync_skills.py")
            return 1
        print("Skill はそろっています。")
        return 0

    if TARGET.exists():
        shutil.rmtree(TARGET)
    if SOURCE.is_dir():
        shutil.copytree(SOURCE, TARGET)
    count = len(read_files(TARGET))
    print(f".claude/skills → .agents/skills にコピーしました（{count} ファイル）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
