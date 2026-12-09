"""Write the entry line to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "My boss praised my report in front of everyone. "
    '"Thanks — honestly, I just moved the dates around a bit."'
)


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
