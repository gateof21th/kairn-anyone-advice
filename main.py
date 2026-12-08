#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
/tmp/out-test/entry.txt. The gate accepts UTF-8 text of 1 to 120 characters.
"""

from pathlib import Path

# Draft: the insight is that a fresh start fails when it is sized like a
# whole life. Shrink day one until it can actually be finished today.
LINE = (
    "Start smaller than pride wants: one drawer, one call, one honest "
    "page, done before dinner - and let done be enough."
)


def render() -> str:
    text = LINE.strip()
    assert text, "line must not be blank"
    assert "\n" not in text, "line must be a single line"
    assert len(text) <= 120, f"line is {len(text)} chars, over the 120 cap"
    text.encode("utf-8")
    return text


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
