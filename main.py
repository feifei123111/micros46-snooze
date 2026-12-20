"""The alarm clock's text after the fifth snooze.

The brief asks for a real detail over a generic wake-up joke, so
the clock below does not shout: it keeps receipts. Five snoozes
turn it from an alarm into a witness, and the blanket takes the
blame the sleeper was about to hand it anyway. Under 140 chars,
one line, no wasted words before the threat.
"""

import os

TEXT = (
    "That's five. I'm not an alarm anymore, I'm a witness. Get "
    "up or I'm telling your boss it was the blanket's idea."
)


def clock_says() -> str:
    line = TEXT.strip()
    assert line.startswith("That's five."), "count the snoozes out loud"
    assert "\n" not in line, "a text, not a paragraph"
    assert len(line) < 140, f"{len(line)} chars, must stay under 140"
    assert "blanket" in line, "the specific detail carries the joke"
    return line


def main() -> None:
    directory = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(clock_says())


if __name__ == "__main__":
    main()
