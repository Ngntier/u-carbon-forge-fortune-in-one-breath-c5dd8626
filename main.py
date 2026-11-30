"""Fortune in One Breath — writes one fortune-cookie line to entry.txt."""

import os

FORTUNE = "Your feed will never end, so pick one thing worth finishing today."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
