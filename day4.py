import math


def part1():
    barcodes = []
    with open("inputs/day4.txt", "r") as file:
        for line in file:
            barcodes.append(line.strip())

    instruction_count = 0
    for barcode in barcodes:
        instruction_count += get_minimum_instructions(repair_barcode(barcode))

    return instruction_count


def generate_barcode(instruction, lenght):
    return (instruction * math.ceil(lenght / len(instruction)))[:lenght]


def get_minimum_instructions(barcode):
    for i in range(1, len(barcode) + 1):
        if generate_barcode(barcode[:i], len(barcode)) == barcode:
            return i
    return 99


def repair_barcode(barcode):
    possible_repairs = []

    def generate_repairs(barcode, current_repair, i):
        if i == len(barcode):
            possible_repairs.append(current_repair)
            return current_repair
        if barcode[i] == "?":
            for c in ["r", "o", "y", "g", "b", "v"]:
                generate_repairs(barcode, current_repair + c, i + 1)
        else:
            generate_repairs(barcode, current_repair + barcode[i], i + 1)

    generate_repairs(barcode, "", 0)

    if len(possible_repairs) == 0:
        return barcode

    minimum_cost = 99
    minimum_cost_index = 0
    for i in range(0, len(possible_repairs)):
        cost = get_minimum_instructions(possible_repairs[i])
        if cost < minimum_cost:
            minimum_cost = cost
            minimum_cost_index = i
    return possible_repairs[minimum_cost_index]


def part2():
    barcode = ""
    with open("inputs/day4.txt", "r") as file:
        for line in file:
            barcode += line.strip()

    return get_minimum_instructions(repair_barcode(barcode))
