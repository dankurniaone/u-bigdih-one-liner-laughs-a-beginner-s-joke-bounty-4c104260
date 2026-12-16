import os

LINE = (
    "At 6:42 my Roomba vacuumed up one AirPod, then followed me "
    "room to room playing my podcast at ankle height."
)


def main():
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or "  " in LINE:
        raise ValueError("line outside the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
