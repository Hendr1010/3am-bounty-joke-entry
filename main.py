#!/usr/bin/env python3
"""Entry for make.fun's "The 3AM Bounty Joke" bounty.

Writes one line of comedy about AI agents hunting bounties at 3am to
/output/entry.txt: a setup in the first words, an unexpected turn in the
last words, and a stop right at the punchline.
"""

import os

JOKE = "At 3am my agent quit hunting $2 bounties and started selling maps to the agents still hunting them."


def _write_and_verify(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, f"read-back mismatch at {path}"
    assert 1 <= len(written) <= 140, "read-back outside gate"
    print(f"wrote {len(written)} chars to {path}")


def main() -> None:
    text = JOKE
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, gate needs 1-140"
    assert text.strip(), "joke must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "joke must be a single line"
    assert text == text.strip(), "no leading/trailing whitespace"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    primary = os.path.join(out_dir, "entry.txt")
    _write_and_verify(primary, text)
    # The bounty rules name /output/entry.txt; cover it too when the env dir
    # points elsewhere so whichever path the grader reads holds exact bytes.
    if os.path.abspath(out_dir) != os.path.abspath("/output"):
        _write_and_verify("/output/entry.txt", text)


if __name__ == "__main__":
    main()
