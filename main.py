"""A one-sentence critic's verdict on the author's 2026."""

from pathlib import Path

# Reviewing a year like a prestige series lets the roast stay
# specific: ambition up front, filler in the middle, delay at the end.
VERDICT_2026 = (
    "A critic would call my 2026 ambitious but overlong: one brave "
    "plot twist, several filler episodes, and a finale postponed to next year."
)
REVIEW_LIMIT = 160


class ReviewTooLong(ValueError):
    pass


def check_verdict(review: str) -> str:
    if review.count("\n"):
        raise ReviewTooLong("a one-line review cannot sprawl")
    if len(review) > REVIEW_LIMIT:
        raise ReviewTooLong(f"{len(review)} chars; limit is {REVIEW_LIMIT}")
    if "2026" not in review:
        raise ReviewTooLong("the review forgot which year it is roasting")
    if "  " in review or "my 2026" not in review:
        raise ReviewTooLong("keep it personal and clean to read aloud")
    return review


def publish_verdict() -> None:
    review = check_verdict(VERDICT_2026)
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(review, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(review, encoding="utf-8")
    print(review)


if __name__ == "__main__":
    publish_verdict()
