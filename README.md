# NBPower for Home Assistant

[![HACS custom repository](https://img.shields.io/badge/HACS-add%20repository-0088ac)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Davide-Aristipini&repository=nbpower-homeassistant&category=integration)
[![Integration ZIP downloads](https://img.shields.io/github/downloads/Davide-Aristipini/nbpower-homeassistant/latest/nbpower-integration.zip?label=ZIP%20downloads&color=08786a)](https://github.com/Davide-Aristipini/nbpower-homeassistant/releases/latest)
[![Tests](https://img.shields.io/github/actions/workflow/status/Davide-Aristipini/nbpower-homeassistant/tests.yml?branch=main&label=tests)](https://github.com/Davide-Aristipini/nbpower-homeassistant/actions/workflows/tests.yml)
[![Release](https://img.shields.io/github/v/release/Davide-Aristipini/nbpower-homeassistant)](https://github.com/Davide-Aristipini/nbpower-homeassistant/releases/latest)
[![MIT license](https://img.shields.io/badge/license-MIT-58686b)](LICENSE)

Monitor a Wi-Fi **NBPower EV charger** in Home Assistant. See actual power, current, voltage, temperatures and session energy. Distinguish a charger fault from a lost cloud connection. Optional single-phase controls adjust charging to available household power.

[Install the integration](#installation) · [Download the offline lab](https://github.com/Davide-Aristipini/nbpower-homeassistant/releases/latest/download/nbpower-lab.html) · [Release notes](CHANGELOG.md) · [Roadmap](ROADMAP.md)

![The offline charging budget lab at noon, showing solar generation, grid export and a 19.44 A simulated target](docs/media/lab.png)

*The screenshots show the standalone simulator bundled with the release. Its sample data comes from the same Python calculation as the integration. No account or charger is needed to explore it.*

## Compatibility

| Requirement | Scope |
| --- | --- |
| Home Assistant | Core 2026.8.1 or later. CI exercises Core 2026.10.4 on Linux. |
| Connection | NBPower cloud, email and a one-time verification code |
| Field evidence | One single-phase AC charger, firmware 45, device number 15, one meter |
| Controls | Experimental, disabled by default. Three-phase and DC control are unsupported. |

This independent integration targets **EV chargers**. Other projects for the Canadian electricity utility NB Power use the same `nbpower` domain. Check the repository owner before installing. Two integrations sharing this domain cannot coexist in one Home Assistant instance.

## Installation

Back up Home Assistant before updating. For an existing installation, keep the configuration entry and review saved control options.

### HACS custom repository

1. [Open in HACS](https://my.home-assistant.io/redirect/hacs_repository/?owner=Davide-Aristipini&repository=nbpower-homeassistant&category=integration) or add `https://github.com/Davide-Aristipini/nbpower-homeassistant` under **Custom repositories → Integration**.
2. Download NBPower and restart Home Assistant. If your HACS version refuses the repository, use the manual ZIP below.

### Manual ZIP

1. Download [nbpower-integration.zip](https://github.com/Davide-Aristipini/nbpower-homeassistant/releases/latest/download/nbpower-integration.zip).
2. Extract into the Home Assistant configuration directory. Verify the resulting path is `/config/custom_components/nbpower/manifest.json`.
3. Restart Home Assistant.

### Connect a charger

Open **Settings → Devices & services → Add integration → NBPower**. Enter the email linked to the charger, enter the code sent by email and select a device. Start in monitoring mode and compare the readings with the vendor app.

## Reading the sensors

| Entity | Interpretation |
| --- | --- |
| Power, current and voltage | Watts across available phase meters, amps and volts on phase one |
| Temperature 1–4 | °C; unsupported channels stay unknown |
| Charge state and session energy | Reported state and kWh; the previous session may remain visible while idle |
| Advertised current limit | Device limit in A; compare with the current actually drawn |
| Charger problem and error code | A nonzero code turns the problem sensor on. The raw code is available as an attribute. |
| Connection and last seen | Result of the latest poll and timestamp of cloud telemetry |

Polling runs every 15 seconds. A heartbeat older than 120 seconds is rejected. When a poll fails, **Connection** turns off and **Charger problem** becomes unavailable. Verify the charger directly before assuming that charging stopped. The session counter has no long-term statistics class because its reset behavior still needs validation.

## Try the power budget offline

Download and open [nbpower-lab.html](https://github.com/Davide-Aristipini/nbpower-homeassistant/releases/latest/download/nbpower-lab.html). Drag the hour slider or choose **Night**, **Solar peak** or **Dinner**. The chart compares solar generation, home demand and available charging power over 24 independent snapshots.

![Scrubbing from night through solar production to a high-load evening in the offline simulator](docs/media/day.gif)

At dinner the sample household load reaches 5.85 kW. A grid allowance of 6 kW with a 300 W reserve leaves 5.7 kW, so the planner pauses charging. Compare grid limits and battery caps to explore 216 combinations.

![Changing the grid limit and battery cap updates the available current](docs/media/limits.gif)

![The home load limit reduces the charging target to zero](docs/media/pause.png)

### Optional controls

Open **Configure** on the integration. Use limits verified for your installation. The controller needs fresh sensors in W or kW for:

- total house consumption **including the EV**;
- signed grid power (positive import, negative export);
- solar generation and signed battery power (positive discharge, negative charge).

Optional inputs include inverter losses, vehicle state of charge, target and data age. Enabling controls adds start/stop buttons, authorization, automatic management, a current ceiling and planning/status entities. Enabling automatic management can authorize charging. A user stop clears authorization.

The planner uses a 253 V upper envelope and pauses below the minimum charging current. Sessions are time-limited (eight hours by default). Cloud acknowledgements and meter readings can arrive at different times. **These controls cannot provide electrical protection.** Verify uncertain outcomes on the device before acting. See [field test notes](docs/CONTROL_DEVELOPMENT.md) and [automation examples](docs/AUTOMATION_EXAMPLE.md).

## Codex CLI and Claude Code

The optional [local MCP server](docs/ASSISTANTS.md) exposes `preview_charging_budget`. Ask either client to compare synthetic meter readings and explain the limiting factor. The server has no commands for charging, account access or Home Assistant. Install it separately on your development machine.

## Support and development

Keep tokens, configuration files, device identifiers, email codes, backups and raw captures private. Home Assistant stores access and refresh tokens in the configuration entry. The verification code is used in memory.

- [Report a bug](https://github.com/Davide-Aristipini/nbpower-homeassistant/issues/new/choose) with firmware family, software versions and sanitized symptoms.
- [Security policy](SECURITY.md) · [Contributing and tests](CONTRIBUTING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

The download badge counts the current GitHub release ZIP. Home Assistant analytics aggregate unrelated integrations with the same domain, so they cannot identify this project's installation count.

[MIT license](LICENSE). Community project independent of NBPower and Home Assistant.
