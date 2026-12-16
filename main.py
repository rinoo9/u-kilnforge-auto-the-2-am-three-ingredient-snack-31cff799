"""Write the three-ingredient 2 AM snack recipe to entry.txt."""

import os

ENTRY = """Gas-Station Nachos, Home Edition
2 cups kettle-cooked potato chips
1/2 cup shredded cheddar
6 dashes hot sauce
Spread chips in one layer on a plate. Scatter cheese to the edges, not just the middle. Microwave 45 seconds, until cheese slumps but chips still snap. Dot with hot sauce. Eat standing at the open fridge, where the light makes it look like a food truck."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
