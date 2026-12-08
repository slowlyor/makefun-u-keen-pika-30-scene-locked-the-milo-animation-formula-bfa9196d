#!/usr/bin/env python3
"""Milo Animation Formula: writes the scene-locked formula to /output/entry.txt.

Deterministic, stdlib only, no network.
"""

import os

ENTRY = (
    "MILO FORMULA - Scene-Locked Animation\n"
    "CHAR LOCK (paste verbatim in every scene): Milo, orange tabby kitten, "
    "amber fur, dark stripes, white chest+paws, green eyes, pink nose, "
    "head:body 1:1.2; refs M1-M3 + seed 4177 locked; never redescribe him.\n"
    "TEMPLATE: [CHAR LOCK] + Scene {action,place} + Camera {shot,lens,move} + "
    "Light {source,colour} + Sound {rain,hum,music} + NEG: no extra cats, no morphing, no text.\n"
    "S1 RAINY STREET: Milo under an awning, wide 35mm, slow push-in, blue-grey rain, rain -18 LUFS.\n"
    "S2 ALLEY: follows the lantern glow, low tracking shot, teal shadows.\n"
    "S3 LANTERN: close-up, amber key 3200K, eyes reflect the flame, hum 220Hz sine.\n"
    "S4 DAWN: lantern dims, wide golden-hour, rain fades to drizzle, hum fades.\n"
    "CHAIN: ref-lock M1-M3 > storyboard 4 beats > gen 24fps 16:9, seed 4177, denoise 0.35, CFG 7 > "
    "QC: compare vs M1, reject drift >5% > mix: rain loop + hum + piano 72BPM, master -14 LUFS > "
    "grade: teal-orange LUT, grain 8%."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
