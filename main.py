"""One Emoji for Your Wallet Today.

Writes exactly one emoji to entry.txt: the wallet as a black hole.
Every dollar goes in and nothing ever comes back out.
"""

import os

# U+1F573 HOLE, bare: no variation selector, no newline, no second glyph.
EMOJI = "\U0001F573"

# Gate from the kit RULES.txt: entry.txt is UTF-8 text of 1 to 280
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 280


def validate_length(text):
    """Check the entry against the gate's character cap."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return True


def validate_format(text):
    """Check the entry is exactly one single emoji and nothing else."""
    if len(text) != 1:
        raise ValueError("entry must be exactly one character, got %d" % len(text))
    codepoint = ord(text)
    if not (0x1F000 <= codepoint <= 0x1FAFF or 0x2600 <= codepoint <= 0x27BF):
        raise ValueError("entry must be an emoji, got U+%04X" % codepoint)
    if text.isalnum() or text.isspace():
        raise ValueError("entry must not be a letter, digit or white space")
    if len(text.encode("utf-8")) != 4:
        raise ValueError("entry must be one 4-byte emoji, got %d bytes"
                         % len(text.encode("utf-8")))
    return True


def main():
    """Validate the emoji, then write it to entry.txt, no newline."""
    validate_length(EMOJI)
    validate_format(EMOJI)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise RuntimeError("set MAKEFUN_OUTPUT_DIR or OUT_DIR")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)
    # Re-read and re-validate what was actually written.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    validate_length(written)
    validate_format(written)
    if written.encode("utf-8") != EMOJI.encode("utf-8"):
        raise ValueError("written entry does not match the chosen emoji")


if __name__ == "__main__":
    main()
