"""Write the funniest one-sentence office joke to /output/entry.txt.

The joke is a Wi-Fi outage that exposes the office's quietest man: Dave
from accounting, who never speaks, finally has to use his voice. One
sentence, a named concrete person, a real office event, no setup it does
not need. Deterministic: the same single line on every run.

Revision (once): the draft read "The Wi-Fi died for ten minutes and we all
learned that Dave from accounting has a voice." (88 chars). The revision
cuts two filler words — "all" and "that" — 88 to 79 chars, same punch,
faster landing.
"""

import os
from pathlib import Path

JOKE = "The Wi-Fi died for ten minutes and we learned Dave from accounting has a voice."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
