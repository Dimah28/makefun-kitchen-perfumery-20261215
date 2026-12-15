"""Write a beginner DIY perfume recipe inspired by La Vie Est Belle's public notes."""

import os
from pathlib import Path

ENTRY = (
    "La Vie-inspired kitchen perfume, 30 g (original blend from the public notes; "
    "use fragrance oils)\n"
    "Top: blackcurrant 0.6 g, pear 0.6 g. Heart: iris 0.7 g, jasmine 0.8 g, "
    "orange blossom 0.7 g. Base: praline 0.9 g, vanilla 0.8 g, patchouli 0.4 g, "
    "tonka bean 0.5 g. Perfumer's alcohol 24.0 g.\n"
    "1) On a 0.1 g scale, weigh the base oils into a clean glass bottle, then the "
    "heart, then the top; swirl 30 seconds.\n"
    "2) Add the alcohol, cap, and shake gently for 1 minute.\n"
    "3) Macerate 14 days in a dark cupboard, shaking once daily the first week; "
    "the praline-vanilla base rounds out as the bright pear settles.\n"
    "4) Rest 2 more days, then decant into a spray bottle.\n"
    "Patch test: dab a drop inside your elbow, wait 24 hours, and do not wear it "
    "if the skin reddens or itches."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
