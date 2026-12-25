"""Funniest One-Line World Prediction for 2030 — make.fun entry.

Writes one plain-text prediction (max 180 characters) to entry.txt
in the output directory the grader provides.
"""

import os

PREDICTION = (
    "In 2030 your landlord charges $4 to unlock the bathroom after "
    "2 a.m., and you pay gladly, since the toilet just rated your "
    "last visit 3 stars."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
