import numpy as np


def part1():
    instructions = {}
    with open("inputs/day7.txt", "r") as file:
        for instr in [line.strip().split(" is ", 1) for line in file]:
            instructions[instr[0]] = instr[1]

    coords = find_location("SHOVEL", instructions)
    return f"{int(coords[0])},{int(coords[1])}"


def find_location(target, instructions):
    instruction = instructions[target]
    if "at" in instruction:
        loc_str = instruction[3:].split(",")
        return (int(loc_str[0]), int(loc_str[1]))
    elif "from" in instruction:
        parts = instruction.split(" from ")
        offset_str = parts[0].split(",")
        source = parts[1]
        source_coords = find_location(source, instructions)
        return (
            source_coords[0] + int(offset_str[0]),
            source_coords[1] + int(offset_str[1]),
        )
    elif "between" in instruction:
        parts = instruction[8:].split(" and ")
        loc1 = find_location(parts[0], instructions)
        loc2 = find_location(parts[1], instructions)
        x = (loc1[0] + loc2[0]) / 2
        y = (loc1[1] + loc2[1]) / 2
        return (x, y)
    else:
        print("Unknown instruction")


def part2():
    index = {}
    instructions = []
    with open("inputs/day7.txt", "r") as file:
        for instr in [line.strip().split(" is ", 1) for line in file]:
            instructions.append((instr[0], instr[1]))

            if instr[0] not in index:
                index[instr[0]] = len(index)
            if "from" in instr[1]:
                parts = instr[1].split(" from ")
                if parts[1] not in index:
                    index[parts[1]] = len(index)
            elif "between" in instr[1]:
                parts = instr[1][8:].split(" and ")
                if parts[0] not in index:
                    index[parts[0]] = len(index)
                if parts[1] not in index:
                    index[parts[1]] = len(index)

    ax = np.zeros((len(instructions), len(index)))
    bx = np.zeros((len(instructions), 1))
    ay = np.zeros((len(instructions), len(index)))
    by = np.zeros((len(instructions), 1))

    for i in range(len(instructions)):
        instruction = instructions[i]
        x = instruction[0]
        content = instruction[1]
        if "at" in content:
            coords = content[3:].split(",")
            x_value = int(coords[0])
            y_value = int(coords[1])
            ax[i, index[x]] = 1
            bx[i] = x_value
            ay[i, index[x]] = 1
            by[i] = y_value
        elif "from" in content:
            parts = content.split(" from ")
            coords = parts[0].split(",")
            x_value = int(coords[0])
            y_value = int(coords[1])
            from_point = parts[1]
            ax[i, index[x]] = 1
            ax[i, index[from_point]] = -1
            bx[i] = x_value
            ay[i, index[x]] = 1
            ay[i, index[from_point]] = -1
            by[i] = y_value
        elif "between" in content:
            parts = content[8:].split(" and ")
            part1 = parts[0]
            part2 = parts[1]
            ax[i, index[x]] = 1
            ax[i, index[part1]] = -0.5
            ax[i, index[part2]] = -0.5
            ay[i, index[x]] = 1
            ay[i, index[part1]] = -0.5
            ay[i, index[part2]] = -0.5

    x_solution, _, _, _ = np.linalg.lstsq(ax, bx, rcond=None)
    y_solution, _, _, _ = np.linalg.lstsq(ay, by, rcond=None)

    X_x = x_solution[index["X"]]
    X_y = y_solution[index["X"]]

    return f"{round(X_x[0])},{round(X_y[0])}"
