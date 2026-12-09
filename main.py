"""One-line entry: the commit message after a 'small refactor'."""

from pathlib import Path

LINE = (
    "chore: tiny cleanup, no behavior change (214 files, "
    "+12,847 −12,844; tests updated to agree with whatever this does now)"
)


def main() -> None:
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
