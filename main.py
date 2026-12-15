import os

ENTRY = """FORMULA: Studio e-commerce photo of [product: color+material+finish], centered, fills 70% of square frame, on [surface] against seamless [background] backdrop; [angle: 3/4|front|top-down] view, [lens: 85mm, f/8] tack-sharp, undistorted; [lighting: large softbox upper-left + weak fill right], soft shadow beneath, no glare; true colors, [style: clean minimal], no text/logo/props/hands.
EXAMPLE: Studio e-commerce photo of matte sage glazed ceramic mug, centered, fills 70% of square frame, on pale oak surface against seamless warm-white backdrop; 3/4 view, 85mm, f/8 tack-sharp, undistorted; large softbox upper-left + weak fill right, soft shadow beneath, no glare; true colors, clean minimal style, no text/logo/props/hands."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
