def part1():
    ids = {}

    with open("inputs/day1.txt", "r") as file:
        for line in [int(x.strip()) for x in file]:
            if line in ids:
                ids[line] += 1
            else:
                ids[line] = 1
    counts = [x[0] for x in sorted(ids.items(), key=lambda x: x[1], reverse=True)]

    return counts[0] * counts[1] * counts[2]


def part2():
    ids = {}

    with open("inputs/day1.txt", "r") as file:
        for line in [int(x.strip()) for x in file]:
            if line in ids:
                ids[line] += 1
            else:
                ids[line] = 1
    counts = [x[0] for x in sorted(ids.items(), key=lambda x: x[1])]

    return counts[0] * counts[1] * counts[2]
