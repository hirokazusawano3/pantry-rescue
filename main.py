"""Midnight Pantry Rescue: a multi-line recipe card for peanut-chili noodles."""

ENTRY = """MIDNIGHT PEANUT-CHILI NOODLES (serves 1, 12 minutes)
INGREDIENTS: 100 g dried noodles; 2 tbsp peanut butter; 1 tbsp soy sauce; 1 tsp sugar; 1 tsp vinegar; 1/2 tsp chili flakes; 1 garlic clove (or 1/2 tsp garlic powder); 2 tbsp frozen peas; 1 spring onion, sliced; 300 ml water.
SAUCE RATIO: peanut butter : soy : sugar : vinegar = 6:3:2:2, by teaspoon.
METHOD:
1. Boil the noodles in the 300 ml water for 2 minutes less than the packet says; drop in the peas for the last minute.
2. Meanwhile whisk peanut butter, soy, sugar, vinegar, chili and garlic with 4 tbsp of the hot noodle water until glossy.
3. Drain, saving 2 tbsp water. Off the heat, toss noodles through the sauce for 60 seconds until every strand shines; loosen with the saved water.
4. Shower with spring onion and extra chili; eat straight from the pan.
PRO TIP: Stand the peanut butter jar in the hot noodle water for 1 minute first - it spoons out clean and whisks lump-free."""


def _self_check() -> bool:
    # Construction notes: the card is built for a tired cook at midnight -
    # one pan, water measured once at 300 ml and reused as sauce liquid,
    # and the sauce given as a 6:3:2:2 teaspoon ratio so it scales.
    # The pro tip comes last because it only matters before whisking.
    return 600 <= len(ENTRY) <= 1000 and "PRO TIP" in ENTRY


def main() -> None:
    assert _self_check()
    print(ENTRY)
    try:
        from pathlib import Path

        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
