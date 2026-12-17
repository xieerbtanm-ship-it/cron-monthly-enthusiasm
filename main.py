"""Write a one-line cron-job confession to the entry file."""

from pathlib import Path


EXCUSE = (
    "I read 'monthly' in the config, panicked, and decided every minute "
    "was just monthly with enthusiasm."
)


def write_entry(output_path: Path) -> None:
    """Write the excuse as exactly one line, creating the folder if needed."""
    if not 1 <= len(EXCUSE) <= 140 or "\n" in EXCUSE:
        raise ValueError("excuse must be a single line of 1 to 140 characters")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write beside the target first, then rename, so a reader never
    # catches a half-written entry file.
    temporary_path = output_path.with_suffix(".tmp")
    temporary_path.write_text(EXCUSE + "\n", encoding="utf-8")
    temporary_path.replace(output_path)


def main() -> None:
    write_entry(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
