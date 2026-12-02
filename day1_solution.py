import sys

# Returns a dictionary of the frequency of each integer in the input data
def create_frequency_dict(data: list[int]) -> dict[int, int]:
    counts = {}
    for num in data:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1
    return counts

# Returns the product of the three most common integer ids in the input data
def part1(data: list[int]) -> int:
    dic = create_frequency_dict(data)
    id1 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id1)
    id2 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id2)
    id3 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]

    return int(id1) * int(id2) * int(id3)

# Returns the product of the three least common integer ids in the input data
def part2(data: list[int]) -> int:
    dic = create_frequency_dict(data)
    id1 = min(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id1)
    id2 = min(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id2)
    id3 = min(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]

    return int(id1) * int(id2) * int(id3)

if __name__ == "__main__":   
    with open("input/day1_input.txt", "r") as f:
        data = [int(x) for x in f.read().strip().splitlines()]

    print(f"Called {sys.argv[0]} with arguments: {', '.join(sys.argv[1:])}")

    if "1" in sys.argv:
        print("Part 1:", part1(data))
    if "2" in sys.argv:
        print("Part 2:", part2(data))