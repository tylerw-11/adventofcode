import sys

# Collects input data
def collect_data(file_path: str) -> str:
    with open(file_path, "r") as f:
        data = f.read().strip()

    return data

# Part 1 solution
def part1():
    pass

# Part 2 solution
def part2():
    pass

# Collect the input data and run the solution in this code block
if __name__ == "__main__":
    data = collect_data(f"input/day{DAY}_input") if DAY else None
    
    print(f"Called {sys.argv[0]} with arguments: {', '.join(sys.argv[1:])}")

    if "1" in sys.argv:
        print("Part 1:", part1())
    if "2" in sys.argv:
        print("Part 2:", part2())
