"""Verify the standalone release page against the Python planner in Chromium."""
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_lab import samples


def main():
    day = list(samples())
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1210, "height": 910})
        errors = []
        requests = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.on("request", lambda req: requests.append(req.url) if not req.url.startswith("file:") else None)
        page.goto((ROOT / "dist/nbpower-lab.html").as_uri())
        for key in day[0]["plans"]:
            limit, cap = key.split(":")
            page.select_option("#limit", limit)
            page.select_option("#cap", cap)
            for sample in day:
                page.locator("#clock").fill(str(sample["hour"]))
                plan = sample["plans"][key]
                assert page.inner_text("#amps") == f'{plan["current_a"]:.2f}'
                assert abs(float(page.inner_text("#budget")) * 1000 - plan["power_w"]) <= 5.01
        page.get_by_role("button", name="Dinner").click()
        assert page.inner_text("#reason") == "Home load limit reached"
        page.set_viewport_size({"width": 375, "height": 820})
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        assert not errors and not requests, (errors, requests)
        browser.close()
        print("PASS: 216 snapshots, mobile layout and offline rendering")


if __name__ == "__main__":
    main()
