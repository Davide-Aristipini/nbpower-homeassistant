"""Use the integration's pure PowerBudget without importing Home Assistant."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
spec = spec_from_file_location(
    "nbpower_offline_budget", ROOT / "custom_components/nbpower/power_budget.py"
)
module = module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
PowerBudget = module.PowerBudget
