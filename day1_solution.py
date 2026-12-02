import sys

# Returns the product of the three most common integers in the input data
def part1(data: list[int]) -> int:
    dic: dict[int, int] = {}
    
    for x in data:
        if x not in dic:
            dic[x] = 1
        else:
            dic[x] += 1
    
    id1 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id1)
    id2 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]
    dic.pop(id2)
    id3 = max(dic, key=dic.get) # pyright: ignore[reportArgumentType, reportCallIssue]

    return int(id1) * int(id2) * int(id3)

def part2(data: list[int]):
    pass

if __name__ == "__main__":   
    with open("day1_input.txt", "r") as f:
        data = [int(x) for x in f.read().strip().splitlines()]

    print(f"Called {sys.argv[0]} with arguments: {', '.join(sys.argv[1:])}")

    if "1" in sys.argv:
        print("Part 1:", part1(data))
    if "2" in sys.argv:
        print("Part 2:", part2(data))