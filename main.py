"""Write the midnight pantry rescue recipe card to /output/entry.txt."""

from pathlib import Path

CARD = """SMOKY CHICKPEA-TOMATO COUSCOUS — 1 cook, 12 min, 1 pan
No chopping, no shop: smoky, jammy, spoonable stew-meets-pilaf.

NEED: 15ml (1 Tbsp) olive oil; 2g (1 tsp) smoked paprika; 1g (1/2 tsp) cumin; 1/2 tsp garlic powder; pinch chilli; 240g drained chickpeas (400g tin); 200g canned tomatoes (1/2 tin); 3g salt; 4g sugar; 100g couscous; 120ml boiling water; 5ml vinegar/lemon juice.

1. Medium heat: oil + spices, 30 seconds, brick-red and smoky, not brown.
2. Add chickpeas, tomatoes, salt, sugar; simmer 6 min, stir twice, till jammy, oil beading at edges.
3. Fork-mash ~80g chickpeas against the pan; stir back: creamy sauce, no cream.
4. Off heat: couscous + 120ml boiling water in, lid on 5 min exactly. Fork-fluff: grains separate, sauce clings.
5. Vinegar last. Flat? Pinch of salt. Dull? 3 drops vinegar. Harsh? Pinch of sugar.

PRO TIP: Any canned bean swaps gram-for-gram (240g drained, same timing); black beans want +1/2 tsp vinegar."""


def deliver(text):
    targets = [Path("/output/entry.txt"),
               Path(__file__).resolve().parent / "entry.txt"]
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    return None


if __name__ == "__main__":
    deliver(CARD)
