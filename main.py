# Cat's Out-of-Office: the auto-reply the cat leaves while its human is away.
# Writes the single entry line to /output/entry.txt (UTF-8, 1-200 chars).
import os

ENTRY = (
    "Thank you for your email. My human is on vacation and I am in charge "
    "now: meetings are cancelled, the houseplant has been dealt with, and "
    "whoever reads this owes me breakfast at 6 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
