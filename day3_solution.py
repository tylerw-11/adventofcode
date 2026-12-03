import sys
from exception_wrapper import wrap_all_functions

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{3}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Counts the number of grid-aligned squares in the data
# AI generated, my code was awful with O(n^3) time complexity
def part1(data: str) -> int:
    points = [
        (r, c)
        for r, row in enumerate(data.splitlines())
        for c, ch in enumerate(row)
        if ch == "#"
    ]
    point_set = set(points)
    squares = 0
    num_points = len(points)

    for idx1 in range(num_points):
        r1, c1 = points[idx1]
        for idx2 in range(idx1 + 1, num_points):
            r2, c2 = points[idx2]
            dc = c2 - c1

            if r1 == r2 and dc > 0 and (r1 + dc, c1) in point_set and (r2 + dc, c2) in point_set:
                squares += 1
    return squares

# Counts the number of squares in the data
# AI generated, my code was awful with O(n^4) time complexity
def part2(data: str) -> int:
    points = [
        (r, c)
        for r, row in enumerate(data.splitlines())
        for c, ch in enumerate(row)
        if ch == "#"
    ]
    point_set = set(points)
    squares = 0
    num_points = len(points)

    for idx1 in range(num_points):
        r1, c1 = points[idx1]
        for idx2 in range(idx1 + 1, num_points):
            r2, c2 = points[idx2]
            dr = r2 - r1
            dc = c2 - c1

            # Enforce a single canonical orientation (edge goes down-right or straight down)
            # This guarantees each square is counted exactly once without needing a set
            if dr > 0 and dc >= 0:
                if (r1 + dc, c1 - dr) in point_set and (r2 + dc, c2 - dr) in point_set:
                    squares += 1
    return squares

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