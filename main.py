import os

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the competition entry to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("I didn't eat your sock. I promoted it. One sock per load is the toll for the lint dimension, and it went willingly - it was tired of living as a pair.\n")


if __name__ == "__main__":
    main()
