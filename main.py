#!/usr/bin/env python3
"""One Formula, Same Face: emit a reusable character-lock image recipe.

The text is assembled from named locks (face / style-light / slots) so a
reader can swap the character block without touching the rest. A small
self-audit runs before writing: the gate is 1..1000 UTF-8 characters.
"""
import os
import sys

FACE = (
    "FACE LOCK: Mara Voss, 34, long oval, high cheekbones, narrow jaw; "
    "low straight brows; deep-set grey-green eyes one eye-width apart, "
    "left squint; straight narrow nose; thin upper/full lower lip; "
    "olive pored skin, nose freckles, mole under right jaw; "
    "center-part black hair, widow's peak."
)
LIGHT = (
    "STYLE+LIGHT LOCK: matte gouache, paper grain, dry-brush, no gloss; "
    "ink-teal/ochre/bone + one rust; 4300K key frame-left 45°, "
    "teal rim frame-right, open shadows, low skin contrast."
)
TEMPLATE = (
    "TEMPLATE: [FACE]+[STYLE+LIGHT]+{scene}+{pose=3/4, chin level, gaze lens}"
    "+{wardrobe=rust coat}+{camera=50mm, waist-up}. Edit slots only; "
    "locks, seed, reference fixed. Swap FACE to reuse."
)
SCENES = (
    "SCENES: 1 tram stop, dusk, map; 2 bakery, flour sleeve, loaf; "
    "3 rooftop garden, night, watering herbs. Same face/light/palette in all."
)
CHECK = (
    "CHECK (pass all or reroll seed/slot): eyes/brows/mole/hairline match, "
    "no age/beauty drift? nose/lips same? key left, teal rim right? "
    "palette/grain held? 5-finger hands, no extra limbs/text? Any no = reject."
)

SECTIONS = [FACE, LIGHT, TEMPLATE, SCENES, CHECK]
GATE_MAX = 1000


def build_entry() -> str:
    text = "\n".join(SECTIONS)
    if not text.strip():
        raise SystemExit("entry is blank")
    if len(text) > GATE_MAX:
        raise SystemExit(f"entry {len(text)} chars exceeds gate {GATE_MAX}")
    # Each lock must survive assembly intact; a dropped section is a bug.
    for name, section in zip(("face", "light", "template", "scenes", "check"), SECTIONS):
        if section not in text:
            raise SystemExit(f"missing section: {name}")
    return text


def main(argv: list[str]) -> int:
    dest = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(build_entry())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
