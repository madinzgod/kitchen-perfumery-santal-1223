import os

ENTRY = """Santal 33-inspired kitchen formula (10.00 g concentrate)
Top: cardamom oil 0.20 g, bergamot oil 0.25 g, violet leaf absolute 0.05 g.
Heart: Hedione 1.20 g, alpha-isomethyl ionone 0.60 g, cypriol oil 0.15 g.
Base: sandalwood oil 1.20 g, Ebanol 1.40 g, Javanol 0.70 g, Iso E Super 2.00 g, Ambroxan 0.55 g, Virginia cedarwood 0.80 g, ethylene brassylate 0.90 g.
Total: 10.00 g. Dilute 2.00 g concentrate in 8.00 g perfumer's alcohol (20%).
Mix base, heart, then top in amber glass; stir, rest 24 hours, add alcohol, shake, and macerate in a dark cool place for 2 weeks, shaking weekly.
Patch test: spray once on the inner elbow, wait 24 hours, and do not use if it burns, itches or reddens. Never apply the neat concentrate; keep away from eyes and flames.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
