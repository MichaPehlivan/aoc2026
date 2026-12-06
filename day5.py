import math


def part1():
    with open("inputs/day5.txt", "r") as file:
        input = file.read()
    buttons = input.split(" ")

    reachable = set()
    previous_reached = set([0])
    next_reached = set()

    for _ in range(3):
        for button in buttons:
            for current in previous_reached:
                next_reached.add(press_button(current, button))
        for value in next_reached:
            reachable.add(value)
        previous_reached = next_reached
        next_reached = set()

    return sum(reachable)


def press_button(current, button):
    if button == "[bksp]":
        if len(str(current)) == 1:
            return 0
        else:
            return int(str(current)[:-1])
    elif button == "[oct]":
        return int(oct(current)[2:])
    elif "->" in button:
        return int(str(current).replace(button[1], button[-2]))
    elif "/" in button:
        return math.floor(current / int(button[-2]))
    elif "*" in button:
        return current * int(button[-2])
    else:
        return int(str(current) + button[-2])


def part2():
    with open("inputs/day5.txt", "r") as file:
        input = file.read()
    buttons = input.split(" ")

    reachable = set()
    previous_reached = set([0])
    next_reached = set()

    while True:
        for button in buttons:
            for current in previous_reached:
                new_value = press_button(current, button)
                if len(str(new_value)) < 5:
                    next_reached.add(new_value)
        curr_reach_len = len(reachable)
        for value in next_reached:
            reachable.add(value)
        if len(reachable) == curr_reach_len:
            break
        previous_reached = next_reached
        next_reached = set()

    return sum(reachable)
