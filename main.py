"""Write the product-photo prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
from pathlib import Path

ENTRY = (
    'Swap only brackets: "Studio e-commerce photo of [product], '
    '[colour/material], [key detail], front facing camera, centred, '
    'fills 80% of frame, 10% margins, '
    '3/4 view, camera 20° above, 85mm, f/8, ISO100, sharp front-to-back. '
    'Seamless #FFFFFF background/surface, 5500K softbox 45° upper-left, '
    'key:fill 3:1 with white bounce right, soft shadow to lower-right, '
    'neutral white balance, true colour, commercial style, 1:1, 2048px. '
    'No hands, props, text, watermark, harsh reflection, blur or distortion." '
    'Example: 350ml matte sage ceramic mug, speckled glaze, plain front, '
    'C-handle right, same setup. QC: reject if cropped, shape warped, edges '
    'soft, colour shifted, highlights blown or background grey.'
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
