def part1():
    mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    with open("inputs/day2.txt", "r") as file:
        program = file.read()

    traveled = 0
    current_position = 0
    for instruction in program:
        if mapping[instruction] > current_position:
            traveled += mapping[instruction] - current_position
            current_position = mapping[instruction]
        elif mapping[instruction] == current_position:
            traveled += len(mapping)
        else:
            traveled += len(mapping) - current_position + mapping[instruction]
            current_position = mapping[instruction]

    return traveled


def part2():
    mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    with open("inputs/day2.txt", "r") as file:
        program = file.read()

    rearanged_program = sorted(
        [mapping[x] for x in program], key=lambda x: (x == 0, x), reverse=True
    )

    traveled = 0
    current_position = 0
    for instruction in rearanged_program:
        if instruction > current_position:
            traveled += instruction - current_position
            current_position = instruction
        elif instruction == current_position:
            traveled += len(mapping)
        else:
            traveled += len(mapping) - current_position + instruction
            current_position = instruction

    return traveled
