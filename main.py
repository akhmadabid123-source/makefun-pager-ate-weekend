# Three-word outage alert plus parenthetical reason.
import os

ENTRY = (
    "Pager Ate Weekend (the Friday deploy 'couldn't possibly' break "
    "anything, and yet here we all are at 3 AM)"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
