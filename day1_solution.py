import sys
from exception_wrapper import wrap_all_functions

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{1}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Returns a dictionary of the frequency of each integer in the input data
def create_frequency_dict(data: str) -> dict[int, int]:
    int_list = [int(x) for x in data.splitlines()]

    counts = {}
    for num in int_list:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1
    return counts

# Returns the product of the three most common integer ids in the input data
def part1(data: str) -> int:
    dic = create_frequency_dict(data)
    id1 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id1)
    id2 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id2)
    id3 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]

    return int(id1) * int(id2) * int(id3)

# Returns the product of the three least common integer ids in the input data
def part2(data: str) -> int:
    dic = create_frequency_dict(data)
    id1 = min(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id1)
    id2 = min(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id2)
    id3 = min(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]

    return int(id1) * int(id2) * int(id3)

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