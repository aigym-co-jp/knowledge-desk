"""チケット参照の MCP サーバー（stdio）。

mcp_server/tickets.json を読み、チケットの一覧と1件の内容を返す。
標準出力は MCP の通信に使うので、print() は使わない。
"""

import json
from pathlib import Path
from typing import Any

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

TICKETS_PATH = Path(__file__).parent / "tickets.json"

mcp = MCPServer("tickets")


def _load_tickets() -> list[dict[str, Any]]:
    tickets: list[dict[str, Any]] = json.loads(TICKETS_PATH.read_text(encoding="utf-8"))
    return tickets


@mcp.tool()
def list_tickets() -> list[dict[str, Any]]:
    """チケットの一覧を返す（id・type・title・status・priority）。"""
    return [
        {
            "id": ticket["id"],
            "type": ticket["type"],
            "title": ticket["title"],
            "status": ticket["status"],
            "priority": ticket["priority"],
        }
        for ticket in _load_tickets()
    ]


@mcp.tool()
def get_ticket(ticket_id: str) -> dict[str, Any]:
    """ID（例: T-101）を指定して、チケット1件の内容をすべて返す。"""
    for ticket in _load_tickets():
        if ticket["id"] == ticket_id:
            return ticket
    raise ToolError(f"チケット {ticket_id} は見つかりません。")


if __name__ == "__main__":
    mcp.run()
