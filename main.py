import os

ENTRY = (
    "At checkout the cashier asked, \"Find everything okay?\" "
    "I said, \"Emotionally, no.\" She nodded and pointed me to aisle 7."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
