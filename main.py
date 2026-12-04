#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Entry program for make.fun competition
u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.

Writes one short SOL price call for tomorrow (Saturday 5 December 2026)
to /output/entry.txt. The call is fully deterministic: the same text is
written on every run, with no network, no clock and no environment input.

The call, grounded in the market as of Friday 4 December 2026 ~19:00 UTC:
SOL traded at $62.50, down 7.0% on the day after being rejected at the
$70.90 high, with the 3 December low at $62.35 and the 24-hour high at
$71.40. SOL is down about 25% over the past month.
"""

import hashlib
import os

CALL = (
    "SOL closes Saturday 5 December at $60\u2013$63: after today\u2019s 7% slide "
    "to $62.50 and rejection at $70.90, sellers press the $62.35 low into "
    "thin weekend liquidity with no buyer stepping in. Wrong if SOL "
    "reclaims $71.40, the 24-hour high."
)

# Pinned expected output, verified before the program prints anything.
EXPECTED_SHA256 = "81786824cfe6a1fb81be4c09fb01295ab550a2b14faf53110fe3f31813fbd4e3"
EXPECTED_BYTES = 236
EXPECTED_CHARS = 232

OUTPUT_PATH = "/output/entry.txt"


def build_call() -> str:
    """Return the entry text, exactly as it must be written."""
    return CALL


def verify(text: str) -> bytes:
    """Check the text against the gate and the pinned hash; return its bytes."""
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-300")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}")
    if len(text) != EXPECTED_CHARS:
        raise ValueError(f"entry is {len(text)} chars, expected {EXPECTED_CHARS}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry sha256 {digest} != {EXPECTED_SHA256}")
    return data


def main() -> None:
    text = build_call()
    data = verify(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Re-read what landed on disk and compare byte for byte, so a partial
    # or truncated write is caught here instead of by the gate.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("output on disk differs from verified bytes")
    print(f"wrote {OUTPUT_PATH}: {len(data)} bytes, {len(text)} chars")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    print(text)


if __name__ == "__main__":
    main()
