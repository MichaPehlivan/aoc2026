def part1():
    tree_map = []

    with open("inputs/day3.txt", "r") as file:
        for line in file:
            tree_map.append([(1 if x == "#" else 0) for x in line.strip()])

    square_count = 0
    for y in range(0, len(tree_map)):
        for x in range(0, len(tree_map[0])):
            if tree_map[y][x]:
                for x2 in range(x + 1, len(tree_map[0])):
                    if tree_map[y][x2] and y + (x2 - x) < len(tree_map):
                        if tree_map[y + (x2 - x)][x] and tree_map[y + (x2 - x)][x2]:
                            square_count += 1

    return square_count


def part2():
    tree_map = []

    with open("inputs/day3.txt", "r") as file:
        for line in file:
            tree_map.append([(1 if x == "#" else 0) for x in line.strip()])

    square_count = 0
    for y in range(0, len(tree_map)):
        for x in range(0, len(tree_map[0])):
            if tree_map[y][x]:
                for x2 in range(x + 1, len(tree_map[0])):
                    if tree_map[y][x2] and y + (x2 - x) < len(tree_map):
                        if tree_map[y + (x2 - x)][x] and tree_map[y + (x2 - x)][x2]:
                            square_count += 1
                for y2 in range(y + 1, len(tree_map)):
                    for x2 in range(0, len(tree_map)):
                        if tree_map[y2][x2]:
                            if (
                                x2 > x
                                and x - (y2 - y) >= 0
                                and y2 + (x2 - x) < len(tree_map)
                            ):
                                if (
                                    tree_map[y + (x2 - x)][x - (y2 - y)]
                                    and tree_map[y2 + (x2 - x)][x2 - (y2 - y)]
                                ):
                                    square_count += 1

    return square_count
