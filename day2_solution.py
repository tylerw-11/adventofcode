import sys

# Calculates the total distance travelled using the colour codes
def part1(data: str) -> int:
    data = "r" + data
    roygbv = "r o y g b v".split()
    total = 0
    
    for i in range(len(data)-1):
        if data[i] in roygbv and data[i+1] in roygbv:
            distance = roygbv.index(data[i+1]) - roygbv.index(data[i])
            
            if distance <= 0:
                distance += 6

            total += distance

    return total

# Calculates the longest distance possible by rearranging the colour codes
def part2(data: str) -> int:
    roygbv = "rvbgyo"

    return part1("".join(sorted(data, key=roygbv.index)))

if __name__ == "__main__":   
    with open("input/day2_input.txt", "r") as f:
        data = f.read().strip()

    print(f"Called {sys.argv[0]} with arguments: {', '.join(sys.argv[1:])}")

    if "1" in sys.argv:
        print("Part 1:", part1(data))
    if "2" in sys.argv:
        print("Part 2:", part2(data))