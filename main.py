import os

TEXT = "2026, reviewed: a low-budget sequel where the hero's superpower was almost replying to emails - critics called it 'bravely unfinished.'"


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
