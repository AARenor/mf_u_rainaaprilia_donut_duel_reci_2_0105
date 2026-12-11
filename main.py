"""Write the donut-duel entry for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "My mother used the back of the flour tin. I wrote this there: 250 g flour, 25 g sugar, 7 g yeast, 5 g salt, 120 ml warm milk, 50 g butter, 1 egg. Knead 8 min, rise 1 h, cut, prove 30 min, fry at 175°C 2 min a side. Dip in 150 g icing sugar and 30 ml milk."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
