import os

# Advice you can act on today, sized for a hard morning: pride wants a
# grand relaunch, but proof beats plans when you are starting over, and
# one tiny finished thing is the proof. 113 characters, gate is 120.
LINE = (
    "Start smaller than pride wants: make the bed, walk one block, "
    "and let one tiny finished thing prove you've begun."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
