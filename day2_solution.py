import sys
from exception_wrapper import wrap_all_functions

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{2}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Calculates the total distance travelled using the colour codes
def part1(data: str) -> int | None:
    data = "r" + data
    roygbv = ['r', 'o', 'y', 'g', 'b', 'v']
    total = 0
    for i in range(len(data)-1):
        if data[i] in roygbv and data[i+1] in roygbv:
            distance = roygbv.index(data[i+1]) - roygbv.index(data[i])
            if distance <= 0: distance += 6
            total += distance
    return total

# Calculates the longest distance possible by rearranging the colour codes
def part2(data: str) -> int | None:
    roygbv = "rvbgyo"
    return part1("".join(sorted(data, key=roygbv.index)))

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