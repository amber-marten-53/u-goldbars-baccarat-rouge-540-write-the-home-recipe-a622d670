"""Write the home recipe to /output/entry.txt (gate: 1-1000 chars, not blank)."""
import os

ENTRY = """INSPIRED-BY BR540 — 10 ml concentrate, worn at 20%

Notes: saffron, jasmine; ambroxan-amberwood heart; fir balsam, cedar, sugar cane, oakmoss. Own blend, not the formula.

From Perfumer's Apprentice; first dilute in alcohol: Ambroxan, saffron, jasmine, ethyl maltol, vanillin at 10%, oakmoss at 1%.

10.0 ml in a 15 ml amber bottle, by syringe:
3.0 Ambroxan 10% · 1.6 ISO E Super · 1.0 hedione · 1.0 jasmine 10% · 0.9 Virginia cedarwood · 0.6 saffron 10% · 0.4 fir balsam · 0.4 oakmoss 1% · 0.7 ethyl maltol 10% · 0.4 vanillin 10%

Resins and woods first, florals and saffron next, sugar and oakmoss last; swirl, no shake.

Macerate 4 weeks dark at 18 °C, swirl weekly; chill 24 h, filter. Saffron darkening is normal.

Dilute 1:4 in alcohol (20%), rest 48 h, filter into a 10–30 ml sprayer.

2 sprays on neck and cloth; it blooms with heat, go light. Store dark, under 25 °C.

Ready when saffron's metallic edge rounds off and it reads as one accord; sharp at 4 weeks: 2 more."""

MIN_CHARS, MAX_CHARS = 1, 1000


def main():
    text = ENTRY.strip()
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    assert not text.isspace(), "the gate refuses blank text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.encode())} bytes")


if __name__ == "__main__":
    main()
