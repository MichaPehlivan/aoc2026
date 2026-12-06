import math


def part1():
    barcodes = []
    with open("inputs/day4.txt", "r") as file:
        for line in file:
            barcodes.append(line.strip())

    instruction_count = 0
    for barcode in barcodes:
        instruction_count += get_minimum_instructions(barcode)

    return instruction_count


def get_minimum_instructions(barcode):
    for i in range(1, len(barcode) + 1):
        substr = barcode[:i]
        pattern_works = True
        for j in range(0, len(barcode)):
            if substr[j % len(substr)] == "?":
                substr = (
                    substr[: (j % len(substr))]
                    + barcode[j]
                    + substr[(j % len(substr) + 1) :]
                )
            elif substr[j % len(substr)] != barcode[j] and barcode[j] != "?":
                pattern_works = False
                break
        if pattern_works:
            return i
    return 99


def part2():
    barcode = ""
    with open("inputs/day4.txt", "r") as file:
        for line in file:
            barcode += line.strip()

    return get_minimum_instructions(barcode)
