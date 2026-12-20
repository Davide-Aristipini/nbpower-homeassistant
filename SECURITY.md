# Security and safety

Use [GitHub private vulnerability reporting](https://github.com/Davide-Aristipini/nbpower-homeassistant/security/advisories/new) for credential exposure, unintended command execution, unsafe state transitions or other security issues. Fixes target the latest stable release.

Include integration and Home Assistant versions, the firmware family, operating mode, impact and a minimal reproduction with dummy data. Do not reproduce an unsafe condition on live equipment. Keep details private while maintainers assess the issue and prepare a regression test and coordinated fix.

## Data handled by the integration

- Email verification codes are processed in memory. Home Assistant stores access and refresh tokens in its configuration entry. Protect `.storage` and backups.
- Cloud requests communicate with the vendor. Never publish account data, IMEIs, MAC addresses, raw responses, private IPs, logs with secrets or packet captures.
- The standalone lab contains synthetic data. The optional MCP server accepts numerical inputs for calculations. The chosen assistant may send prompt content to its own provider. Use invented values.

## Operational limits

Cloud updates can be delayed. Lost telemetry leaves the actual charger state uncertain. Verify the device locally and use the manufacturer's controls if the software loses contact. An automation cannot replace electrical protection. Review installation limits with a qualified professional.

The integration uses `custom_components/nbpower`. Check the repository URL before installation. Other integrations use the same domain and cannot safely occupy that directory at the same time.
