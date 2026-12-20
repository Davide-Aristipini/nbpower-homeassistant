"""Generate a self-contained HTML explorer from synthetic PowerBudget samples."""
import json

from budget import ROOT, PowerBudget


def samples():
    # Each row is an independent, balanced meter snapshot. At night the house
    # battery discharges; during daylight the surplus flows back to the grid.
    house = [800, 700, 600, 650, 750, 920, 1800, 3200, 2100, 1400, 1000, 1200,
             1850, 1400, 1120, 1180, 1600, 2300, 3700, 5850, 4360, 2400, 1600, 980]
    pv = [0, 0, 0, 0, 0, 0, 220, 840, 1840, 2800, 3750, 4860,
          5400, 5200, 4700, 3900, 2500, 1300, 560, 100, 0, 0, 0, 0]
    for hour, (load, solar) in enumerate(zip(house, pv, strict=True)):
        battery = min(900, load) if hour < 6 or hour >= 22 else 0
        grid = load - solar - battery
        plans = {}
        for limit in (3000, 4500, 6000):
            for cap in (0, 1000, 2000):
                plans[f"{limit}:{cap}"] = PowerBudget(
                    grid_limit_w=limit, battery_limit_w=cap
                ).calculate(house_w=load, ev_w=0, grid_w=grid, pv_w=solar, battery_w=battery)
        yield dict(hour=hour, house=load, pv=solar, battery=battery, grid=grid, plans=plans)


def build():
    target = ROOT / "dist/nbpower-lab.html"
    target.parent.mkdir(exist_ok=True)
    template = (ROOT / "tools/lab.html").read_text(encoding="utf-8")
    target.write_text(template.replace("/*SAMPLES*/", json.dumps(list(samples()))), encoding="utf-8")
    print(target)


if __name__ == "__main__":
    build()
