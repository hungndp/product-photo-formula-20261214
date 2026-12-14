"""Write the product-photo prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
from pathlib import Path

ENTRY = (
    'Swap only brackets: "Product photo: [product], [colour/material], '
    '[detail], centred 80%, 3/4 view, camera 20° above, 85mm f/8 ISO100. '
    'Seamless #FFFFFF, 5500K softbox 45° upper-left, key:fill 3:1, '
    'bounce right, soft shadow lower-right, true colour, 1:1 2048px. '
    'No hands/props/text/watermark/blur/distortion." '
    'Example: "Product photo: 350ml mug, matte sage ceramic, '
    'speckled glaze, C-handle right, centred 80%, 3/4 view, '
    'camera 20° above, 85mm f/8 ISO100. Seamless #FFFFFF, '
    '5500K softbox 45° upper-left, key:fill 3:1, bounce right, '
    'soft shadow lower-right, true colour, 1:1 2048px. '
    'No hands/props/text/watermark/blur/distortion." '
    'QC reject: cropped/warped/soft/colour-shifted/blown highlights/grey bg.'
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
