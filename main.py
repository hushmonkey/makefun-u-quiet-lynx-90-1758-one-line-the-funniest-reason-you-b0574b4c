import os

# One-line late excuse: a senior goose owns the crosswalk until it finishes the sign.
TEXT = "I got stuck behind a goose with seniority at the crosswalk and only passed it once it finished reading the sign."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
