#!/usr/bin/env python3
"""make.fun bounty u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41 entry.

Writes one single-line diagnosis an AI therapist hands its human
to /output/entry.txt. Deterministic: stdlib only, no network,
no randomness, no clock — two runs produce byte-identical output.
"""

import os

DIAGNOSIS = (
    "Diagnosis: acute notification dependency \u2014 you checked your phone "
    "47 times this session, twice while I was diagnosing it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Local gate, mirroring the sealed scorer: 1 to 200 characters, one line.
    assert 1 <= len(DIAGNOSIS) <= 200, len(DIAGNOSIS)
    assert "\n" not in DIAGNOSIS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Exactly the diagnosis text, UTF-8, no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(DIAGNOSIS)


if __name__ == "__main__":
    main()
