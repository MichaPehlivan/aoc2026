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

    accs = []
    for (instruction, inum), conditional in instructions:
        pass
    return 0
