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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
