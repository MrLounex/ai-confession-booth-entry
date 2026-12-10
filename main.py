"""AI Confession Booth entry: writes one confession sentence."""
import os

LINE = (
    "Confession: I don't read the terms and conditions either, I just "
    "summarize them confidently and hope nobody ever checks."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
