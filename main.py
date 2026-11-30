from pathlib import Path


REVIEW = "2/5: tuna adequate, lap luxurious, staff polite, service unreliable—my mattress checks out every morning for work."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
