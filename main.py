import os

LINE = (
    "Sorry, I replied in my head so convincingly that my brain "
    "issued itself a read receipt and clocked out early."
)


def main():
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
