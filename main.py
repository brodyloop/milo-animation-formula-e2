#!/usr/bin/env python3
"""Entry 2 for make.fun bounty:
u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
"Scene-Locked: The Milo Animation Formula".

Writes the Milo animation formula (candidate C from the quality gate:
TEMPLATE + 3 PASSES) to /output/entry.txt.
"""

import os

ENTRY = (
    "MILO FORMULA: TEMPLATE + 3 PASSES. TEMPLATE (fill per scene, never edit "
    "the lock): '[LOCK] + [ACTION] + [CAMERA] + [LIGHT] + [SOUND]', where "
    "LOCK = 'Milo, small orange tabby, amber eyes, cream belly, red scarf, "
    "rusted lantern'. PASS 1 CHARACTER: render a reference sheet; every scene "
    "reuses LOCK verbatim + seed 7 (Kling 2.1, 24fps, 5s, cfg 7, motion 4). "
    "PASS 2 SCENES: S1 WIDE dolly-in, rainy street, teal shadows, warm glow; "
    "rain -18dB + sparse piano. S2 CU paw lifts lantern, hum 220Hz swells "
    "-12dB. S3 TRACKING down street, gold puddle reflections, rain eases, "
    "hum holds. S4 CRANE UP, lantern raised, street glows, hum + piano "
    "resolve. PASS 3 QC: check each shot against the reference sheet for "
    "eyes, scarf, lantern; re-roll drift. NEGATIVE: no extra cats, no text."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-1000 chars of UTF-8 text,
    # not only white space.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry is only white space"
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
