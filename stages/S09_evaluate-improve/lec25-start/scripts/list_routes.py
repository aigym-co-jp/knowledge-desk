"""アプリに登録されているエンドポイントを、1行に1つずつ出す。

文書（docs/api.md）とコードの食い違いを調べるときに使う。

  uv run python scripts/list_routes.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.main import app  # noqa: E402

METHODS = ["get", "post", "put", "patch", "delete"]


def main() -> int:
    # FastAPI が作る OpenAPI の定義から、パスとメソッドを取り出す
    paths = app.openapi()["paths"]
    for path in sorted(paths):
        for method in METHODS:
            if method in paths[path]:
                print(f"{method.upper()} {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
