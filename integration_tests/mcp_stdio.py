"""Exercise MCP negotiation, limits and a real call in a child process."""
import asyncio
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check():
    script = Path(__file__).resolve().parents[1] / "tools/assistant.py"
    params = StdioServerParameters(command=sys.executable, args=[str(script)])
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        tools = (await session.list_tools()).tools
        assert [tool.name for tool in tools] == ["preview_charging_budget"]
        assert tools[0].annotations.readOnlyHint
        sample = dict(house_w=8000, ev_w=2000, pv_w=0, battery_w=0, grid_w=8000)
        response = await session.call_tool(tools[0].name, sample)
        assert response.structuredContent == {
            "simulation": True, "power_w": 0, "current_a": 0, "reason": "house_load_limit"
        }, response
        invalid = await session.call_tool(tools[0].name, {**sample, "grid_limit_w": -1})
        assert invalid.isError
        print("PASS: stdio tools/list, budget calculation and input validation")


if __name__ == "__main__":
    asyncio.run(check())
