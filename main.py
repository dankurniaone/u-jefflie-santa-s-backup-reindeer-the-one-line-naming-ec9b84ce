import os
from pathlib import Path

LINE = (
    "Meet Dave, Santa's backup: he stands harnessed behind Rudolph "
    "at roll call, and Rudolph has not faked a cough since."
)


def output_paths():
    """Yield entry paths in grader order, skipping an unset output dir."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield Path(output_dir) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./output/entry.txt")


def main():
    last_error = None
    written = False
    for path in output_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            written = True
        except OSError as error:
            last_error = error
    if not written:
        raise last_error
    print(LINE)


if __name__ == "__main__":
    main()
