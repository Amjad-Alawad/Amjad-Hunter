"""Site rules from the Sherlock project (MIT, see SHERLOCK_LICENSE)."""
import json
from pathlib import Path


def load():
    data = json.loads(Path(__file__).with_name("data.json").read_text(encoding="utf-8"))
    return {name: rule for name, rule in data.items()
            if not name.startswith("$") and not rule.get("isNSFW")}


SITES = load()
