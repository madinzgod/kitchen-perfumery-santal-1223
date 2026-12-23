import os

ENTRY = """Santal 33-inspired formula — 10.00 g concentrate, weighed on a 0.01 g scale
Top (0.70 g): cardamom oil 0.18 g, bergamot FCF 0.22 g, violet leaf absolute 10% in DPG 0.30 g.
Heart (1.87 g): Hedione 1.10 g, alpha-isomethyl ionone 0.55 g, cypriol (papyrus) oil 0.12 g, isobutyl quinoline 10% in DPG 0.10 g for the leather facet.
Base (7.43 g): Ebanol 1.30 g, sandalwood oil 0.85 g, Javanol 0.80 g, Polysantol 0.60 g, Iso E Super 1.80 g, Ambroxan 0.50 g, Virginia cedarwood 0.63 g, ethylene brassylate 0.55 g, vanillin 10% in DPG 0.40 g.
Dilution: 1.80 g concentrate + 8.20 g perfumer's alcohol = 10.00 g at 18%.
Method: weigh base, heart, then top into amber glass; stir, cap and rest 48 hours. Add alcohol, shake, macerate dark and cool 3 weeks, shaking weekly; chill, filter only if hazy, rest 48 hours more.
Patch test the finished spray on the inner elbow for 24-48 hours; stop if burning, itching or redness appears. Never wear concentrate neat; avoid eyes and broken skin; keep from flames.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
