#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Exactly three words before the parenthesis, one line, well under the
140-character gate. The joke: a rollback is supposed to be the escape
hatch, so the escape hatch refusing too - even the past rejecting the
deploy - is the sharpest, most shareable version of the incident.
It also reads like a real alert first and a joke second, which is
exactly the order an on-call engineer would paste into team chat.
The parenthetical stays brief and specific to production trouble
(deploys and rollbacks), so it sharpens the alert instead of
explaining it, and the whole line is memorable enough to pin as the
house outage banner long after the incident channel goes quiet.
"""

import os
from pathlib import Path

ENTRY = "Rollback Rolled Back (even the past refused this deploy)"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    alert, _, reason = ENTRY.partition(" (")
    assert len(alert.split()) == 3, alert  # exactly three words first
    assert reason.endswith(")") and len(reason) > 2
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    destination.chmod(0o644)
    print(f"wrote {destination} {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
