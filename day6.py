# PART 1 SLOW, PART 2 DOESN'T WORK


def part1():
    connections = {}
    with open("inputs/day6.txt", "r") as file:
        for s, c in [line.strip().split("-") for line in file]:
            source = int(s)
            connected_to = [int(x) for x in c.split(",")]

            if source not in connections:
                connections[source] = set()
            for light in connected_to:
                if light not in connections:
                    connections[light] = set()

            for light in connected_to:
                connections[source].add(light)
                connections[light].add(source)

    corners = []
    for source in connections:
        if len(connections[source]) == 2:
            corners.append(source)

    print(f"amount of connections: {len(connections)}")
    i = 1
    for light in connections:
        print(i)
        i += 1
        distances_to_corners = []

        for corner in corners:
            queue = [light]
            explored = [light]
            parents = {}
            while len(queue) > 0:
                v = queue.pop(0)
                if v == corner:
                    break
                for w in connections[v]:
                    if w not in explored:
                        explored.append(w)
                        queue.append(w)
                        parents[w] = v

            distance = 0
            node = corner
            while node != light:
                distance += 1
                node = parents[node]
            distances_to_corners.append(distance)

        if len(set(distances_to_corners)) == 1:
            return light

    return 0


def part2():
    connections = {}
    with open("inputs/day6.txt", "r") as file:
        for s, c in [line.strip().split("-") for line in file]:
            source = int(s)
            connected_to = [int(x) for x in c.split(",")]

            if source not in connections:
                connections[source] = set()
            for light in connected_to:
                if light not in connections:
                    connections[light] = set()

            for light in connected_to:
                connections[source].add(light)
                connections[light].add(source)

    coords_1 = (47, 30)
    coords_2 = (29, 59)
    coords_3 = (56, 35)
    target = 2026

    distances_to_points = []
    for point in [1, 2, 3]:
        queue = [target]
        explored = [target]
        parents = {}
        while len(queue) > 0:
            v = queue.pop(0)
            if v == point:
                break
            for w in connections[v]:
                if w not in explored:
                    explored.append(w)
                    queue.append(w)
                    parents[w] = v

        distance = 0
        node = point
        while node != target:
            distance += 1
            node = parents[node]
        distances_to_points.append(distance)

    perimiter_1 = set()
    for x in range(
        coords_1[0] - distances_to_points[0], coords_1[0] + distances_to_points[0] + 1
    ):
        for y in range(
            coords_1[1] - distances_to_points[0],
            coords_1[1] + distances_to_points[0] + 1,
        ):
            if abs(x - coords_1[0]) + abs(y - coords_1[1]) == distances_to_points[0]:
                perimiter_1.add((x, y))

    perimiter_2 = set()
    for x in range(
        coords_2[0] - distances_to_points[1], coords_2[0] + distances_to_points[1] + 1
    ):
        for y in range(
            coords_2[1] - distances_to_points[1],
            coords_2[1] + distances_to_points[1] + 1,
        ):
            if abs(x - coords_2[0]) + abs(y - coords_2[1]) == distances_to_points[1]:
                perimiter_2.add((x, y))

    perimiter_3 = set()
    for x in range(
        coords_3[0] - distances_to_points[2], coords_3[0] + distances_to_points[2] + 1
    ):
        for y in range(
            coords_3[1] - distances_to_points[2],
            coords_3[1] + distances_to_points[2] + 1,
        ):
            if abs(x - coords_3[0]) + abs(y - coords_3[1]) == distances_to_points[2]:
                perimiter_3.add((x, y))

    intersection = perimiter_1.intersection(perimiter_2.intersection(perimiter_3))

    return f"any of {intersection}"
