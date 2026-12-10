# Funniest One-Line Excuse for Being Late — make.fun bounty
# u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab
#
# The program is deterministic: it always writes the same single line,
# no randomness, no clock, no network, no input files. It writes exactly
# one line to /output/entry.txt with no trailing newline, inside the
# competition's 1-200 character gate (RULES.txt: UTF-8 text of 1 to 200
# characters, not only white space).
#
# The line: a goose has claimed the driveway, and the speaker surrenders
# to it with deadpan legal respect. The joke is the escalation — a
# territorial goose treated as a lawful authority — and the kicker,
# "I respect the law", lands it without explaining anything.

import os

# The line is built from two beats so each half of the joke is visible:
# the setup names the absurd obstacle, the punch surrenders to it.
SETUP = (
    "I'm late because a goose claimed my driveway as its territory "
    "this morning,"
)
PUNCH = "and honestly, I respect the law."

LINE = f"{SETUP} {PUNCH}"

# Self-check the competition gate before writing: 1-200 characters,
# not only whitespace. Fail loudly instead of writing an invalid
# entry if a future edit ever pushes the line out of the gate.
if len(LINE) < 1 or len(LINE) > 200 or not LINE.strip():
    raise SystemExit("entry line violates the 1-200 character gate")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
