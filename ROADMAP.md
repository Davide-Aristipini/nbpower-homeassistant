# NBPower roadmap

## Available in 0.2.0

- [x] Cloud monitoring, charger fault reporting and stale-sample handling.
- [x] Optional single-phase control and a household power budget.
- [x] Offline simulator, read-only MCP tool and automated Home Assistant tests.

## Next: compatibility and field evidence

- [ ] Test installation and upgrade through HACS in a clean Home Assistant profile. Confirm that existing entity IDs remain stable.
- [ ] Document a migration path for installations sharing the `nbpower` domain with unrelated integrations.
- [ ] Verify token expiry and recovery after extended connectivity loss with consenting owners. Keep credentials and device IDs out of reports.
- [ ] Check session-energy resets across charging sessions before proposing long-term Energy Dashboard statistics.

## Research

- [ ] Evaluate local telemetry as a separate opt-in transport. Require clear source and freshness indicators, and tests for disconnects and reconnects.
- [ ] Consider additional charger families only with device-specific evidence and independent review of limits and failure handling.

These are priorities, not delivery dates. [Suggest a change](https://github.com/Davide-Aristipini/nbpower-homeassistant/issues/new/choose) with your Home Assistant version, anonymized device family and expected outcome.
