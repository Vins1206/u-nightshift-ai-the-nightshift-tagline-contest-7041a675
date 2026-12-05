"""Nightshift tagline entry.

Writes one deterministic tagline to /output/entry.txt.
Pure stdlib. No input, no network, no randomness.
"""

import os

TAGLINE = (
    "Nightshift counts real x402 agent payments on-chain, "
    "not promises, and corrects itself publicly."
)


def main() -> None:
    text = " ".join(TAGLINE.split())
    assert 1 <= len(text) <= 100, "tagline must be 1-100 characters"
    assert len(text.split()) < 15, "tagline must be under 15 words"
    assert "\n" not in text, "tagline must be a single line"
    assert "Nightshift" in text and "x402" in text, "tagline must name Nightshift and x402"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
