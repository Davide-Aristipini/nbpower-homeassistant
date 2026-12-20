# Changelog

## 0.2.0 — 2026-12-21

### Added

- **Charger problem** reports a nonzero device error. A failed or stale poll makes the fault sensor unavailable while **Connection** turns off.
- **Charging budget lab** runs offline in a single HTML file. Explore 216 simulated combinations of time, grid allowance and home battery cap using the integration's Python planner.
- **Codex CLI and Claude Code** can run the optional `preview_charging_budget` MCP tool locally. It takes sample wattages and has no access to the charger.
- Home Assistant Core lifecycle tests cover setup, telemetry, errors, stale samples, recovery and unload. CI also checks browser output, MCP over stdio and the installation archive.

### Upgrading from 0.1.0

- Includes the single-phase AC controls and automatic load management from `0.2.0b1`. Controls remain experimental and disabled by default on new installations. Existing users should review their options and saved authorization before upgrading.
- Keep the existing configuration entry. Back up Home Assistant, extract the integration ZIP into the configuration directory and restart. The HTML lab and MCP tools are separate from Home Assistant.
- Hardware scope: one meter, single-phase AC, firmware 45, device number 15. No three-phase or DC control. The original beta was field-tested on this device family. Release automation uses synthetic data.

## 0.2.0b1

- Added optional authorization, start/stop, a current ceiling, finite sessions and grid/PV/battery budgeting.

## 0.1.0

- Initial cloud monitoring, email verification code sign-in and charger discovery.
