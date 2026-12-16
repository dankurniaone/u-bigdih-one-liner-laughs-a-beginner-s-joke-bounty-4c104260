import os

TEXT = (
    "My umbrella flipped inside out at the bus stop and collected 40 cents "
    "before I could explain it wasn't busking."
)


def main():
    assert 1 <= len(TEXT) <= 200 and "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
