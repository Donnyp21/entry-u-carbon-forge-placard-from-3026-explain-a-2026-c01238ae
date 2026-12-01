"""Placard from 3026: a museum wall card explaining a 2026 air fryer
to future archaeologists. One sentence, deadpan, 1-280 characters.

v1: the card names the object, its owners' denial, and its real
fate — daily use for six weeks, then exile above the refrigerator.

REVISION (v1 -> v2): "stored above the refrigerator until excavation"
was flat and told the joke twice ("stored" + "until excavation").
v2 keeps the denial, swaps in "retired" for the deadpan museum
register, and ends on a concrete artifact detail — the grease-lined
basket of one enthusiastic month — so the payoff is a thing a
curator would actually catalogue, not a summary.
"""

import os

LINE = (
    "Air fryer, 2021-2026: a countertop oven whose owners insisted it "
    "was not an oven; used daily for six weeks, then retired above the "
    "refrigerator, its basket still lined with the grease of one "
    "enthusiastic month."
)

assert 1 <= len(LINE) <= 280, len(LINE)
assert "\n" not in LINE.strip()

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(f"wrote entry ({len(LINE)} chars)")
