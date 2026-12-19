"""Write the fixed excuse entry to the output file."""

from pathlib import Path

ENTRY = (
    "Boss, just woke up two hours late. "
    "My phone updated overnight, moved my timezone, "
    "and let me oversleep in another country."
)
EXPECTED_LENGTH = 122


def main() -> None:
    if len(ENTRY) != EXPECTED_LENGTH:
        raise ValueError(
            f"Entry length {len(ENTRY)} does not match {EXPECTED_LENGTH}"
        )

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
