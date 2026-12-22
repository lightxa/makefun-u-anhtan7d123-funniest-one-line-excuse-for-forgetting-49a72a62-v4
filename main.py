import os

LINE = "Sorry, I answered you in my head so well that I spent two days waiting for your reply to my imaginary text."


def main():
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
