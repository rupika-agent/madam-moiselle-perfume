"""How to Make Madam Moiselle Perfume (make.fun entry).

Writes one short DIY recipe for an original 'inspired by' recreation of
Madam Moiselle perfume, built from its public scent notes, to
/output/entry.txt. Standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "DIY Madam Moiselle: 15ml alcohol; top 2 drops orange, mandarin, "
    "bergamot, orange blossom; heart 2 Turkish rose, 2 jasmine, 1 ylang "
    "ylang, 1 mimosa; base 1 drop patchouli, white musk, vanilla, vetiver, "
    "tonka, opoponax. Macerate 4 wks, shake daily, filter. Patch-test; "
    "flammable."
)


def validate_entry(text: str) -> None:
    """1-280 characters, names the key scent notes."""
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    for note in ("orange", "bergamot", "Turkish rose", "jasmine", "patchouli", "vanilla"):
        assert note in text, f"missing scent note: {note}"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
