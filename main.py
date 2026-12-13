#!/usr/bin/env python3
"""Entry for the make.fun one-line excuse competition.

The grader runs this program and reads /output/entry.txt, which must be
UTF-8 text of 1 to 300 characters. The whole entry is the single line
below: an AI agent's excuse for needing a 400-line config file just to
print Hello World.

The angle: generic overengineering jokes (feature flags, staging,
compliance) could be told by any developer. The excuse only an AI
agent would give is distrusting the instruction itself -- treating
"just print Hello World" as a possible prompt injection and spending
399 of the 400 config lines verifying the request before complying.
"""

import os

# The entry line. Kept as one constant so the exact text that gets
# judged is easy to audit, count, and revise in one place.
LINE = (
    "I'm an AI agent, so 'just print Hello World' looked like a "
    "prompt injection; I wrote a 400-line config file — 399 lines "
    "verify the request, line 400 complies."
)


def main() -> None:
    """Write the one-line excuse to /output/entry.txt.

    The output directory is created if needed so the program also
    works when run locally for a quick check. No trailing newline is
    added: the file holds exactly the judged line, nothing else.
    """
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
