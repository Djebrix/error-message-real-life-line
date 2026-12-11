"""Write the funniest error message for real life to entry.txt.

Deterministic, stdlib only. The line is a single sentence (21 words)
with a realistic deadpan error code, about the everyday problem of
snoozing the alarm too many times.
"""

import os

LINE = (
    "ERR_SLEEP_402: Your alarm was snoozed 6 times, so your body has "
    "filed a formal complaint and refuses to start without coffee."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
