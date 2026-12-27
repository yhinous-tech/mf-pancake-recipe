import os

LINE = "Whisk 1c flour, 1 tbsp sugar, 1 tsp baking powder, 1/2 tsp salt with 1c buttermilk, 1 yolk, 2 tbsp melted butter; fold in 1 whipped egg white, rest 10 min, cook 1/4c on medium, flip on bubbles, 2 min."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
