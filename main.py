import os

ENTRY = """FORMULA: Studio e-commerce photo of [product: color+material], centered on [surface] against seamless [background color] backdrop, [angle: 3/4|front|top-down] view, [lens: 85mm f/8] tack-sharp, [lighting: softbox left + fill right], soft natural shadow, true colors, clean minimal style, no text/logo/props/hands, square crop, high detail.
EXAMPLE: Studio e-commerce photo of matte sage ceramic mug, centered on pale oak surface against seamless warm-white backdrop, 3/4 view, 85mm f/8 tack-sharp, softbox left + fill right, soft natural shadow, true colors, clean minimal style, no text/logo/props/hands, square crop, high detail."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
