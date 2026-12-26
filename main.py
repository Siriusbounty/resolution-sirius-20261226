"""Resolution one-liner entry: writes the line to /output/entry.txt."""
import os

LINE = (
    "I resolved to cut my screen time, then broke it before midnight "
    "googling whether breaking it before midnight counted."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
