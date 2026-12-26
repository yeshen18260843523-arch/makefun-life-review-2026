"""A one-line review, screened like a tiny premiere."""

from pathlib import Path

MARQUEE_LIMIT = 160
PROJECTION_PATH = Path("/output/entry.txt")

# The whole 2026 season, compressed into a single review card.
REVIEW_CARD = (
    "Two stars: the lead checked his bank app like plot twists, "
    "but the only jump scare was rent day arriving early every month."
)


class ProjectionistError(RuntimeError):
    """Raised when the review card cannot be shown as written."""


def inspect_the_card(card: str) -> str:
    """Check the card the way a projectionist checks a reel."""
    if not isinstance(card, str):
        raise ProjectionistError("the review card must be text")
    trimmed = card.strip()
    if not trimmed:
        raise ProjectionistError("the review card is blank")
    if "\n" in trimmed or "\r" in trimmed:
        raise ProjectionistError("the review must stay on one line")
    if "\t" in trimmed:
        raise ProjectionistError("the review card has a stray tab")
    if len(trimmed) > MARQUEE_LIMIT:
        raise ProjectionistError(
            f"the review runs {len(trimmed)} characters, "
            f"past the {MARQUEE_LIMIT}-character marquee"
        )
    return trimmed


def roll_the_reel(destination: Path = PROJECTION_PATH) -> str:
    """Write the checked review to the output reel and show it."""
    final_cut = inspect_the_card(REVIEW_CARD)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(final_cut + "\n", encoding="utf-8")
    print(final_cut)
    return final_cut


if __name__ == "__main__":
    roll_the_reel()
