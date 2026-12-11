"""The Moon's Review of Earth: one line, at most 140 characters.

Entry for make.fun.
"""

LINE = (
    "Four billion years pulling your tides, and the one species that "
    "finally stared back left footprints, floodlit the coast, and "
    "ghosted me."
)


def main() -> None:
    """Print the one line, nothing else."""
    assert len(LINE) <= 140, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
