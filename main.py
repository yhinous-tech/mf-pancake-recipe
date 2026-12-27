import argparse
import os
import sys

LINE = "Whisk 1c flour, 1 tbsp sugar, 1 tsp baking powder, 1/2 tsp salt with 1c buttermilk, 1 yolk, 2 tbsp melted butter; fold in 1 whipped egg white, rest 10 min, cook 1/4c on medium, flip on bubbles, 2 min."


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the make.fun one-line pancake recipe entry."
    )
    parser.add_argument(
        "--output-dir",
        help="Directory to write entry.txt into (overrides MAKEFUN_OUTPUT_DIR).",
    )
    args = parser.parse_args(argv)
    output_dir = (
        args.output_dir
        if args.output_dir is not None
        else (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    )
    try:
        write_entry(output_dir)
    except OSError as exc:
        print(
            f"error: failed to write entry.txt in {output_dir!r}: {exc}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
