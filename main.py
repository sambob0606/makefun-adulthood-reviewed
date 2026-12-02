"""Write the adulthood review entry for the make.fun program harness."""

from pathlib import Path

REVIEW = (
    "Would not recommend: you pay rent to store laundry you're too "
    "tired to fold, then hurt your back by sleeping wrong."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
