def part1():
    instructions = []
    with open("inputs/day11.txt", "r") as file:
        for line in file:
            instruction = "+" if "acc +" in line else "-"
            conditional = ">" if ">" in line else "<" if "<" in line else None
            instruction_part = (
                instruction,
                [
                    int(x)
                    for x in line.strip().split(" ")
                    if x.replace("-", "").isdigit()
                ][0],
            )
            if conditional:
                conditional_part = (
                    conditional,
                    [
                        int(x)
                        for x in line.strip().split(" ")
                        if x.replace("-", "").isdigit()
                    ][1],
                )
                instructions.append((instruction_part, conditional_part))
            else:
                instructions.append((instruction_part, None))

    acc = 2026
    for (instruction, inum), conditional in instructions:
        if conditional:
            if (conditional[0] == ">" and acc <= conditional[1]) or (
                conditional[0] == "<" and acc >= conditional[1]
            ):
                continue
        if instruction == "+":
            acc += inum
        else:
            acc = inum - acc

    return acc


def merge(ranges):
    merged = []
    for low, high in ranges:
        if merged and merged[-1][1] == low - 1:
            merged[-1] = (merged[-1][0], high)
        else:
            merged.append((low, high))
    return merged


def part2():
    instructions = []
    with open("inputs/day11.txt", "r") as file:
        for line in file:
            instruction = "+" if "acc +" in line else "-"
            conditional = ">" if ">" in line else "<" if "<" in line else None
            instruction_part = (
                instruction,
                [
                    int(x)
                    for x in line.strip().split(" ")
                    if x.replace("-", "").isdigit()
                ][0],
            )
            if conditional:
                conditional_part = (
                    conditional,
                    [
                        int(x)
                        for x in line.strip().split(" ")
                        if x.replace("-", "").isdigit()
                    ][1],
                )
                instructions.append((instruction_part, conditional_part))
            else:
                instructions.append((instruction_part, None))

    instructions.reverse()

    ranges = [(2026, 2026)]
    for (
        instruction,
        inum,
    ), conditional in instructions:
        new_ranges = []
        for low, high in ranges:
            if conditional == None:
                new_low = low - inum if instruction == "+" else inum - high
                new_high = high - inum if instruction == "+" else inum - low
                new_ranges.append((new_low, new_high))
            elif conditional[0] == ">":
                if instruction == "+":
                    if low <= conditional[1]:
                        new_ranges.append((low, min(high, conditional[1])))
                    if high - inum > conditional[1]:
                        new_ranges.append(
                            (max(low - inum, conditional[1] + 1), high - inum)
                        )
                else:
                    if low <= conditional[1]:
                        new_ranges.append((low, min(high, conditional[1])))
                    if inum - low > conditional[1]:
                        new_ranges.append(
                            (max(inum - high, conditional[1] + 1), inum - low)
                        )
            else:
                if instruction == "+":
                    if high >= conditional[1]:
                        new_ranges.append((max(low, conditional[1]), high))
                    if low - inum < conditional[1]:
                        new_ranges.append(
                            (low - inum, min(high - inum, conditional[1] - 1))
                        )
                else:
                    if high >= conditional[1]:
                        new_ranges.append((max(low, conditional[1]), high))
                    if inum - high < conditional[1]:
                        new_ranges.append(
                            (inum - high, min(inum - low, conditional[1] - 1))
                        )
        ranges = merge(sorted(new_ranges))

    return sum([high - low + 1 for low, high in ranges])
