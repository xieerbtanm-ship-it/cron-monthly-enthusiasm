"""Write a one-line cron-job confession to the entry file."""

from pathlib import Path


EXCUSE = (
    "I read 'monthly' in the config, panicked, and decided every minute "
    "was just monthly with enthusiasm."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
