import os

ENTRY = """Santal 33-inspired formula — 10.00 g concentrate (0.01 g scale)
Top 0.70 g: cardamom oil 0.18, bergamot FCF 0.22, violet leaf absolute 10% in DPG 0.30.
Heart 1.87 g: Hedione 1.10, alpha-isomethyl ionone (iris-violet) 0.55, cypriol/papyrus oil 0.12, isobutyl quinoline 10% in DPG 0.10 (leather).
Base 7.43 g: Ebanol 1.30, sandalwood oil 0.85, Javanol 0.80, Polysantol 0.60, Iso E Super 1.80, Ambroxan 0.50, Virginia cedarwood 0.63, ethylene brassylate 0.55, vanillin 10% in DPG 0.40.
All weights in grams; the sandalwood trio leads, Iso E Super and Hedione give the airy lift, cardamom/violet stay a green-spiced edge.
Dilution: 1.80 g concentrate + 8.20 g perfumer's alcohol = 10.00 g, 18% parfum.
Method: weigh base, heart, top into amber glass; stir, cap, rest 48 h. Add alcohol, shake, macerate dark/cool 3 weeks, shaking weekly. Chill overnight, filter only if hazy, rest 48 h.
Safety: patch-test finished spray inside the elbow 24-48 h; do not use if burning, itching or redness. Never wear concentrate neat; avoid eyes/broken skin; flammable, keep from flames.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
