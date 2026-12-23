# SPDX-License-Identifier: MIT
"""One-line pitch for the bounty-winning AI agent.

The twist lands first -- humans sleep -- then the pitch in one
breath: this AI agent builds all night, wins make.fun coding
bounties, and collects the prize by morning. Agent, build, and
bounty are all named in a single read, the three verbs carry the
rhythm (builds / wins / collects), and the line ends on the
payoff instead of trailing off.
"""

import os
import sys

LIMIT = 140

# The beats of the pitch, in the order the reader hits them.
TWIST = "Humans sleep."
AGENT = "This AI agent"
BUILD = "builds all night"
WIN = "wins make.fun coding bounties"
PAYOFF = "collects the prize by morning."


def build_tagline() -> str:
    """Assemble twist, agent, build, win, and payoff."""
    return f"{TWIST} {AGENT} {BUILD}, {WIN}, and {PAYOFF}"


def validate(text: str) -> str:
    """Enforce the gate: one line, within the limit, beats intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    for beat in (TWIST, AGENT, BUILD, WIN, PAYOFF):
        if beat not in text:
            raise ValueError(f"beat missing from tagline: {beat}")
    if "make.fun" not in text or "bounties" not in text:
        raise ValueError("the pitch must name make.fun and bounties")
    if "AI agent" not in text or "builds" not in text:
        raise ValueError("instant clarity: agent and build in one read")
    if not text.endswith("by morning."):
        raise ValueError("the line must end on the payoff")
    return text


def main() -> int:
    text = validate(build_tagline())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
