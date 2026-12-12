"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: photograph your parking level, unless you enjoy wandering "
    "past identical concrete pillars at midnight whispering your own "
    "licence plate like a spell."
)


def main():
    if len(TIP.split()) > 25 or len(TIP) > 160:
        raise ValueError("tip exceeds the word or character limit")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
