"""Midnight Pantry Rescue Recipe card, round-4 entry.

Three original candidates drafted in-session:
1. Burnt-honey cheese toast with a pickle-salt crust. Rejected: grilled
   cheese is familiar but the field is full of cheese toasts, and the
   pickle-brine crust reads fiddly to a tired cook at 2 a.m.
2. Spanish potato omelette rebuilt from a bag of plain crisps (chosen).
   A half-finished bag of crisps and four eggs are true pantry odds and
   ends, the ratios are exact, one pan and nine minutes, and the trick
   (crisps rehydrate in egg and turn back into potato) is a discovery a
   hungry person would screenshot. Crisp edges against a custardy,
   still-wobbling middle give the texture contrast judges reward.
3. Smoky baked-bean and cheese-crisp toasts. Rejected: craveable, but
   beans on toast is the most obvious pantry answer there is and the
   card would read generic next to plainer neighbours.

The card runs 600-950 characters across several lines with ingredients,
exact ratios, a numbered method and one pro tip, per the brief.
"""

import os

CARD = """Spanish Potato Omelette from a Bag of Crisps
Serves 1 hungry person, 9 minutes, 1 small pan.
You need: 60g plain salted crisps (half a big bag), 4 eggs, 1/2 onion
sliced thin, 40g frozen peas, 1 tbsp olive oil, black pepper, and a
pinch of smoked paprika if you have it.
1. Whisk eggs with pepper and paprika. Crush the crisps in their bag
to thumbnail pieces, fold in, rest 3 minutes: they drink the egg and
turn back into potato.
2. Soften the onion and peas in the oil over medium heat, 2 minutes.
Pour in the eggy crisps and shake the pan level.
3. Cook low for 3 minutes, until the edges set and the centre still
wobbles. Slide it onto a plate, flip it back in, give it 60 seconds.
Pro tip: add no salt, the crisps season everything; mayo plus hot
sauce on the side makes it taste fried all afternoon.
Cut it thick and eat warm: crisp golden edges, a custardy middle,
and nobody believes the potatoes came out of a bag."""


def main() -> None:
    assert 600 <= len(CARD) <= 950, f"card is {len(CARD)} chars, brief wants 600-950"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CARD + "\n")
    print(CARD)


if __name__ == "__main__":
    main()
