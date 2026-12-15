import os
from pathlib import Path

# Writes the 911-character entry text to entry.txt in the output directory.

ENTRY = """Absence list from an attendance grid (Excel 365)
Paste in H2:
=TOCOL(IF(B2:F4="A",A2:A4&" - "&B1:F1,NA()),3)
The 3 tells TOCOL to skip blanks and errors, so every non-A cell vanishes.

Example (names in A, days in row 1, A = absent):
      Mon Tue Wed Thu Fri
Maya    .   .   A   .   .
Leo     A   .   .   .   A
Ana     .   .   .   .   .
Returns, spilling down from H2:
Maya - Wed
Leo - Mon
Leo - Fri

When: month-end HR or class report. Checking 30 names x 22 days = 660 cells by eye, then typing the list, becomes one paste. Ana, with no A, correctly never appears.

Checklist:
- Day headers must be text (Mon, Tue). Real dates concatenate as serial numbers like 46000.
- The mark must be exactly A or a. "A " with a trailing space will not match.
- Widen all three ranges together (B2:F4, A2:A4, B1:F1) or names and days misalign.
- Keep the cells below H2 empty, or Excel shows #SPILL! instead of the list.
"""


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
