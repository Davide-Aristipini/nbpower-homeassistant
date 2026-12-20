# Contributing to NBPower

Start with the [roadmap](ROADMAP.md) or [open an issue](https://github.com/Davide-Aristipini/nbpower-homeassistant/issues/new/choose). Report security and safety concerns [privately](SECURITY.md).

## Local checks

Use Python 3.13 or 3.14 and a clean clone. Run commands from the repository root.

```sh
python -m unittest discover -s tests -v
python -m compileall -q custom_components scripts tests tools integration_tests
python scripts/build_release.py
python tools/build_lab.py
```

The core suite runs on synthetic samples. Open `dist/nbpower-lab.html` directly in a browser. Check the ZIP has a single `custom_components/nbpower/` tree and only integration Python and JSON files.

### Integration tests

Use a **separate virtual environment for each group**. The Home Assistant plugin pins Core's dependency versions.

| Environment | Install | Run |
| --- | --- | --- |
| Linux, Python 3.14, Home Assistant Core 2026.10.4 | `python -m pip install -r integration_tests/requirements.txt` | `python -m pytest -q integration_tests/test_homeassistant.py` |
| Python 3.13, local MCP | `python -m pip install -r tools/requirements.txt` | `python integration_tests/mcp_stdio.py` |
| Python 3.13, browser | `python -m pip install playwright==1.66.1` then `python -m playwright install --only-shell chromium` | Build the lab, then `python integration_tests/lab_browser.py` |

The Home Assistant test replaces the status request and runs real configuration entry setup and unload. On headless Linux install Chromium system libraries with Playwright's `--with-deps` option. CI creates release assets after all checks pass.

## Pull requests

1. Branch from `main`. Keep device-specific work separate from changes to the planner or user interface.
2. Provide synthetic fixtures, expected units, sign conventions and a regression test. Label any hardware observations with firmware and scope. No physical device is required to contribute.
3. Keep controls opt-in. Preserve existing entity IDs, bounded sessions and explicit handling of uncertain commands. Avoid live charger operations in CI.
4. Update translations when modifying setup options. Update the changelog and relevant docs.
5. Inspect `git diff --cached` and run `python scripts/audit_public.py` before committing. Review images visually. Exclude real captures, backups, user configuration, cloud data and account details.

Treat contributors respectfully. Be precise about which checks ran in simulation and which ran on hardware. The MIT license covers contributions to this repository.
