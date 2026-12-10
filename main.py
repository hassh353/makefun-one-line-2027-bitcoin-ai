"""One Line for 2027: Bitcoin and AI.

A tiny program for the make.fun bounty of the same name. The bounty asks
for a single line, at most 200 characters long, that makes a prediction
about Bitcoin and artificial intelligence in the year 2027.

This module keeps that line in one place, checks its length before
anything is printed, and then prints exactly one line to standard output.
Nothing else is written: no banner, no decoration, no trailing commentary.
"""

# The bounty caps an entry at 200 characters, so the guard below uses
# the same limit instead of a looser, invented one.
MAX_LENGTH = 200


def entry_line() -> str:
    """Return the prediction line exactly as it should be judged.

    The wording pairs a price claim with a behaviour claim: Bitcoin
    stays in six figures, and at least one software agent holds some
    of it from a wallet it controls itself. The closing twist keeps
    the prediction honest about how rare that still is.
    """
    return (
        "By the end of 2027, Bitcoin trades above $100,000 and at least "
        "one AI agent buys and holds it from its own wallet — no human "
        "clicks buy, and most agents still just tweet about it."
    )


def check_length(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the bounty cap."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters; limit is {MAX_LENGTH}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def main() -> None:
    """Validate the entry, then print it as the only line of output."""
    print(check_length(entry_line()))


if __name__ == "__main__":
    main()
