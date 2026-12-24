import os

LINE = "Standby Steve: sleeps in the harness every Christmas Eve, thermos packed, and has never once been woken."


def main():
    """Write the entry to the first writable output path; never crash."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(os.path.join(".", "output", "entry.txt"))

    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except Exception:
            continue


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
