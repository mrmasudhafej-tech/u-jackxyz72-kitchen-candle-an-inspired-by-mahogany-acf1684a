"""Kitchen candle recipe: original inspired-by Mahogany Teakwood blend.

Writes one recipe card (1-1000 characters) to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable locally.
"""

from pathlib import Path

# Fragrance split in grams; the woods lead, frosted lavender is the cool lift.
MAHOGANY_G = 6.0
TEAKWOOD_G = 4.5
OAK_G = 3.0
LAVENDER_G = 1.5
WAX_G = 185.0

TEXT = """Frosted Mahogany Kitchen Candle - original inspired-by blend from public notes only, not the proprietary formula
For one 220 ml, 75 mm-wide heatproof jar (200 g fill): 185 g soy wax flakes; 15 g fragrance (8.1% of wax): 6 g rich mahogany, 4.5 g black teakwood, 3 g dark oak, 1.5 g frosted lavender oils; one pre-tabbed CD-12 cotton wick (about 2 g).
1. Stick the wick dead-centre and warm the jar. Keep lavender smallest: it should cool the woods, not turn soapy.
2. Melt wax in a bain-marie to 75C, stirring; never use direct flame. Off the heat, cool to 65C.
3. Add all fragrance and stir slowly for 2 minutes to bind it without whipping in air.
4. At 55-60C, pour slowly down the jar side, centre the wick with a peg, and tap out bubbles.
5. Cool undisturbed 24 hours, lid it, and cure 14 days before the first burn; soy needs the wait for scent throw.
Safety: trim the wick to 5 mm before every burn, burn at most 4 hours, never leave it unattended, and stop with 10 mm of wax left.
"""


def check(text: str) -> None:
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry must not be only whitespace"
    for note in ("rich mahogany", "black teakwood", "dark oak", "frosted lavender"):
        assert note in text, note
    fragrance = MAHOGANY_G + TEAKWOOD_G + OAK_G + LAVENDER_G
    assert fragrance == 15.0
    assert WAX_G + fragrance == 200.0  # fills the jar
    assert round(100 * fragrance / WAX_G, 1) == 8.1  # stated load


def main() -> None:
    check(TEXT)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    print(TEXT, end="")
    print(f"[{len(TEXT)} characters -> {out}]")


if __name__ == "__main__":
    main()
