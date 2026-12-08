import math


def part1():
    input = []
    with open("inputs/day8.txt", "r") as file:
        for line in file:
            input.append(line.strip())

    seed = input[0][6:]
    start = int(input[1][16:])
    lenght = int(input[2][17:])

    n = 1
    while len(seed) < start + lenght:
        slice_to_append = seed[(n - 1) : (2 * n - 1)]
        seed += slice_to_append[::-1]
        n += 1
    return seed[(start - 1) : (start + lenght - 1)]


def part2():
    input = []
    with open("inputs/day8.txt", "r") as file:
        for line in file:
            input.append(line.strip())

    seed = input[0][6:]
    start = int(input[1][16:]) + 100000000000000
    lenght = int(input[2][17:])

    password = ""
    for i in range(start - 1, start + lenght - 1):
        password += get_origin(i, seed)
    return password


def get_origin(p, seed):
    while p >= len(seed):
        n = (1 + math.isqrt(1 - 4 * (2 * len(seed) - 2 * p))) // 2
        offset = p - len(seed) - n * (n - 1) // 2
        p = 2 * n - 2 - offset
    return seed[p]
