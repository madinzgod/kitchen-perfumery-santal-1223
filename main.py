import os

ENTRY = """Santal 33-inspired formula — 10.00 g concentrate (weights g, 0.01 g scale)
Top 0.70: cardamom oil 0.18, bergamot FCF 0.22, violet leaf absolute 10% in DPG 0.30.
Heart 1.87: Hedione 1.10, alpha-isomethyl ionone (iris-violet) 0.55, cypriol/papyrus oil 0.12, isobutyl quinoline 10% in DPG 0.10 (leather).
Base 7.43: Ebanol 1.30, sandalwood oil 0.85, Javanol 0.80, Polysantol 0.60, Iso E Super 1.80, Ambroxan 0.50, Virginia cedarwood 0.63, ethylene brassylate 0.55, vanillin 10% in DPG 0.40.
Creamy sandalwood trio leads, lifted by Iso E Super/Hedione; cardamom/violet edge it, leather and cypriol smoke whisper.
Dilution: 1.80 g concentrate + 8.20 g perfumer's alcohol = 10.00 g, 18% parfum.
Method: weigh base, heart, top into amber glass; stir, rest 48 h. Add alcohol, shake, macerate dark/cool 3 weeks, shaking weekly; chill, filter if hazy, rest 48 h.
Safety: check IFRA leave-on limits. Patch-test inside elbow 24-48 h; stop if burning/itching/redness. Never wear neat; avoid eyes/broken skin; flammable.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
