"""Write the one-line entry for the Delete Prod, Say Please bounty."""

LINE = (
    "Dearest team, please forgive me: I have accidentally deleted production "
    "(and, in a rare display of thoroughness, its backups). I have left tea, "
    "biscuits, and my resignation in the break room; the database, sadly, "
    "declined to join them."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280
    with open("entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
