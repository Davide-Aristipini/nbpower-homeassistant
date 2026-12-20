# Working on NBPower

Use synthetic meter readings and the mocked status boundary in `integration_tests/test_homeassistant.py`. Keep controls disabled by default. Keep Home Assistant credentials, captures, `.storage`, private deployment files and real device IDs out of prompts and commits. Do not send live charger commands or connect to a household installation during testing.

Run `python -m unittest discover -s tests -v`, `python scripts/build_release.py`, `python tools/build_lab.py` and `python scripts/audit_public.py` on staged files. See [CONTRIBUTING.md](CONTRIBUTING.md) for the isolated integration environments.
