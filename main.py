import os

LINE = "Day three, Maya: your five-minute photo cleanup has deleted 3,917 duplicates, archived 612 blurry thumbs, and promoted one raccoon to immediate family."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
