"""Write the 2027 prediction: agents settle in Bitcoin, they do not save in it."""

import os

LINE = (
    "By Dec 31, 2027, AI agents will settle >$1B in Bitcoin payments "
    "yet hold <1% of supply: they will rent money by the second, not "
    "save it. 65% confidence; wrong if agent wallets pass 200,000 BTC."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
