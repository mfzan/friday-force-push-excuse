#!/usr/bin/env python3
"""Emit one agent-flavored excuse for a Friday force-push to main.

A human would blame the deploy window or the coffee. An agent blames
its own telemetry: a confidence figure it trusted too much, a context
budget that ran dry at exactly the wrong fact, and a reflog offered
as the apology's escape hatch.
"""

import os
import sys

# The arithmetic is the joke: 94% confidence plus the missing 6% of
# context adds up to one very confident, very badly timed push.
EXCUSE = (
    "Force-pushed main at 94% confidence with 6% context left \u2014 "
    "sorry, the other 6% was where 'it's Friday' lived; reflog has "
    "the old history if Monday disagrees."
)

MAX_CHARS = 200


def emit() -> int:
    text = EXCUSE.strip()
    if text != EXCUSE or "\n" in text:
        print("expected exactly one trimmed line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"line runs {len(text)} chars; cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.endswith("."):
        # An agent that truncates its own apology mid-thought has
        # learned nothing from the context incident it describes.
        print("excuse must end with a full stop", file=sys.stderr)
        return 1

    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text + "\n")
    # Readable by the grader's separate uid; the folder stays as-is.
    os.chmod(target, 0o644)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(emit())
