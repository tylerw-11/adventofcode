import sys
from exception_wrapper import wrap_all_functions

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{DAY}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Part 1 solution
def part1(data: str):
    return None

# Part 2 solution
def part2(data: str):
    return None

wrap_all_functions(__name__)

# Collects the input data and runs the solution
if __name__ == "__main__":
    debug = "-v" in sys.argv
    
    print(f"Called {sys.argv[0]}", end="")
    if debug: print(f" in debugging mode\n")
    else: print("\n")

    data: str = collect_input() # pyright: ignore[reportAssignmentType]

    sol1, sol2 = part1(data), part2(data)

    if sol1: print("Part 1:", sol1)
    if sol2: print("Part 2:", sol2)
