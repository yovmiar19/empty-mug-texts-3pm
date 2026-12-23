#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

Writes one deadpan text message, in the mug's own voice, to
/output/entry.txt (falling back to ./output/entry.txt locally).
Pure standard library; no network, no randomness.
"""

from pathlib import Path

# Revision: dropped the green-dot angle (remote-work only, and the
# judge brief warns against straining for a clever angle). The mug
# as an unpaid coworker is plainer, wider, and the twist lands on
# the last word. Every marker the brief asks for is explicit:
# first person, your mug, 3pm, empty, refill me.
LINE = (
    "hey, it's your mug. 3pm, i'm empty. refill me. "
    "i've been keeping you employable since 9, unpaid."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Hold the line to the gate: one line, 1..160 characters."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert "#" not in text, "no hashtags"
    assert "http" not in text.lower(), "no urls"
    # Brief markers, checked so a future edit cannot quietly drop
    # the sender, the hour, the emptiness, or the refill plea.
    lowered = text.lower()
    for marker in ("your mug", "3pm", "empty", "refill me"):
        assert marker in lowered, f"missing brief marker: {marker}"
    assert text == text.strip(), "no leading or trailing space"
    return text


def output_path() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    text = validate(LINE)
    path = output_path()
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
