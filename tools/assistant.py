"""Optional, local calculation tool. The server has no transport to a charger."""
from typing import Annotated

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from budget import PowerBudget

server = FastMCP("NBPower offline planner")
Watts = Annotated[int, Field(ge=0, le=100_000, strict=True)]
SignedWatts = Annotated[int, Field(ge=-100_000, le=100_000, strict=True)]


class Preview(BaseModel):
    simulation: bool = True
    power_w: int
    current_a: float
    reason: str


@server.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=False))
def preview_charging_budget(
    house_w: Watts,
    ev_w: Watts,
    grid_w: SignedWatts,
    pv_w: Watts,
    battery_w: SignedWatts,
    grid_limit_w: Annotated[int, Field(ge=2000, le=50000, strict=True)] = 6000,
    battery_limit_w: Annotated[int, Field(ge=0, le=22000, strict=True)] = 2000,
) -> Preview:
    """Simulate a single-phase budget in watts. House includes EV; positive grid
    means import and positive battery means discharge. Fixed assumptions: 300 W
    reserve, 5 kW software cap, 19.5 A ceiling, 253 V envelope, zero losses.
    No live measurements or commands. Never use as an installation limit.
    """
    budget = PowerBudget(grid_limit_w=grid_limit_w, battery_limit_w=battery_limit_w)
    return Preview(**budget.calculate(
        house_w=house_w, ev_w=ev_w, grid_w=grid_w, pv_w=pv_w, battery_w=battery_w
    ))


if __name__ == "__main__":
    server.run(transport="stdio")
