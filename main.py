"""Write a brief lunar review for the make.fun bounty."""

import os
from pathlib import Path


def validate_text(text: str) -> None:
    if not text.strip():
        raise ValueError("Entry text must not be blank.")
    if text.splitlines() != [text]:
        raise ValueError("Entry text must be a single line without newline characters.")
    if not 1 <= len(text) <= 120:
        raise ValueError("Entry text must contain between 1 and 120 characters.")


def assemble_review() -> str:
    """Join the review's parts into the required 39-character line."""
    rating = "1 star:"
    observation = "same face"
    duration = "for 4.5 billion years"
    return " ".join((rating, observation, duration))


def main() -> None:
    review = assemble_review()
    validate_text(review)
    configured_directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    # When MAKEFUN_OUTPUT_DIR is unset, default to out beside this script.
    output_directory = (
        Path(configured_directory)
        if configured_directory is not None
        else Path(__file__).resolve().parent / "out"
    )
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(review, encoding="utf-8")


if __name__ == "__main__":
    main()
