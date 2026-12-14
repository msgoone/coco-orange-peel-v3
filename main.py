import os

ENTRY = """Orange Peel by Syringe - 30 ml batch, 18% oils, 14-day rest.
Measure with a 1 ml syringe into a dark glass bottle:
TOP: 1.3 ml sweet orange, 0.9 bergamot (bergaptene-free), 0.4 mandarin.
HEART: 0.7 Turkish rose, 0.5 jasmine, 0.2 mimosa, 0.1 ylang-ylang.
BASE: 0.5 patchouli, 0.2 vetiver, 0.3 vanilla, 0.2 white musk, 0.1 tonka.
Add 24.6 ml perfumer's alcohol last. Cap, shake 60 seconds.
Rest dark 14 days; shake 10 seconds on days 1, 2, 3 only.
Blotter test day 14 at 0 min, 30 min, 4 hours: citrus first,
rose-jasmine second, patchouli-vanilla-musk last. Too sharp?
Add 0.1 ml vanilla, rest 2 more days. Too flat? Add 0.1 ml orange.
Patch-test skin first; keep off broken skin and out of sunlight."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(len(ENTRY))
