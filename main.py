"""The One-Sentence Office Joke-Off.

Writes one original office-life joke in a single sentence to
/output/entry.txt.

Gate (per the kit brief): UTF-8 text of 1 to 199 characters, not only
white space, a single clean sentence.
"""

import os

LINE = (
    "I asked IT for a second monitor and got a second manager instead "
    "\u2014 same glare, worse resolution."
)


def main() -> None:
    text = LINE
    # Gate: 1 to 199 characters, not only white space.
    assert 1 <= len(text) <= 199, f"length {len(text)} outside 1-199"
    assert text.strip(), "entry is only white space"
    # Gate: one clean sentence on one line.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "!" not in text and "?" not in text, "entry must be one sentence, no extra terminators"
    assert text == text.strip(), "entry must not have leading/trailing space"
    # It must read as a joke about office life, not a slogan.
    assert "manager" in text and "monitor" in text, "entry must be about office life"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated line"


if __name__ == "__main__":
    main()
