"""Bread-on-top rescue for a scorched pot of rice.

The edible layer is lifted away from the burnt base first, then a slice
of plain white bread does the quiet work of soaking up smoke while the
grains stay separate. A short uncovered rest finishes the job.
"""

import os
from pathlib import Path


# Each item is one kitchen move, in the order a cook would do it.
RESCUE_STEPS = (
    "Heat off, don't stir: spoon pale top rice into a bowl, "
    "leaving the scorched bottom untouched.",
    "Lay white bread on top, cover 5 minutes to absorb smoky smell "
    "without steaming grains mushy.",
    "Remove bread, fluff with a fork, rest uncovered 2 minutes, "
    "discard dark grains.",
)

MAX_ENTRY_CHARS = 280
EXPECTED_STEP_COUNT = 3


def render_steps(steps):
    """Number the steps, one per line, exactly as the entry is read."""
    numbered = []
    for position, step in enumerate(steps, start=1):
        numbered.append(f"{position}. {step.strip()}")
    return "\n".join(numbered)


def check_entry(text, steps):
    """Refuse to emit anything outside the three-step, 280-char gate."""
    if len(steps) != EXPECTED_STEP_COUNT:
        raise ValueError(
            f"need exactly {EXPECTED_STEP_COUNT} steps, got {len(steps)}"
        )
    if any(not step.strip() for step in steps):
        raise ValueError("every rescue step must say something")
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, gate allows 1-{MAX_ENTRY_CHARS}"
        )
    if len(text.splitlines()) != EXPECTED_STEP_COUNT:
        raise ValueError("rendered entry must stay on three lines")
    return text


def output_directory():
    """Prefer the harness variable, then the generic one, then /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.environ.get(variable)
        if chosen:
            return Path(chosen)
    return Path("/output")


def main():
    entry = check_entry(render_steps(RESCUE_STEPS), RESCUE_STEPS)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(entry)} chars, {len(RESCUE_STEPS)} steps)")


if __name__ == "__main__":
    main()
