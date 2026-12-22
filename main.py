#!/usr/bin/env python3
"""Write a one-line comedy entry spoken by a phone at 3% battery.

Candidate lines considered during the build:
- "Three percent left and you open TikTok? Bold of you to schedule my
  funeral as a livestream."
- "At 3% I finally get privacy: no location, no notifications, just me
  dying like it's 1997."
- "Plug me in or let me die with dignity, not with 47 tabs open and the
  flashlight you forgot about still on."
- "I survived drops, water, and your 4 a.m. searches, and THIS is how
  I go: unplugged at a party?"
- "My final wish at 3%: plug me in, close your 47 tabs, and stop using
  my flashlight to find my charger."

The flashlight-to-find-the-charger loop won: it is specific to a dying
phone, lands instantly, and the twist is the owner's own rescue attempt
draining the last of the battery.

Revision: the first draft listed three wishes (plug in, close tabs, stop
the flashlight), which delayed the punchline. Cutting to one dying wish
puts the twist at the end of a single clean setup and gives the phone a
clearer voice ("I'm at 3%").
"""

import os
from pathlib import Path

ENTRY = (
    "I'm at 3%, so my dying wish is simple: "
    "stop using my flashlight to look for my charger."
)

# Contest limits for the one-liner, checked before anything is written.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 140


def main() -> None:
    if not MIN_ENTRY_CHARS <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(ENTRY)}"
        )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
