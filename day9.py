import sys


def part1():
    grid = []
    with open("inputs/day9.txt", "r") as file:
        for line in file:
            grid.append(list(line.strip()))

    while True:
        grid_changed = False
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == ".":
                    grid[y][x] = find_replacement(grid, x, y, True)
                    if grid[y][x] != ".":
                        grid_changed = True

        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == ".":
                    grid[y][x] = find_replacement(grid, x, y, False)
                    if grid[y][x] != ".":
                        grid_changed = True

        if not grid_changed:
            break

    return get_cost(grid)


def find_replacement(grid, x, y, allow_damaged):
    left = False
    right = False
    top = False
    bottom = False
    if x - 1 >= 0 and (
        grid[y][x - 1] in ["-", "F", "L"] or (allow_damaged and grid[y][x - 1] == ".")
    ):
        left = True
    if x + 1 < len(grid[0]) and (
        grid[y][x + 1] in ["-", "7", "J"] or (allow_damaged and grid[y][x + 1] == ".")
    ):
        right = True
    if y - 1 >= 0 and (
        grid[y - 1][x] in ["|", "F", "7"] or (allow_damaged and grid[y - 1][x] == ".")
    ):
        top = True
    if y + 1 < len(grid) and (
        grid[y + 1][x] in ["|", "L", "J"] or (allow_damaged and grid[y + 1][x] == ".")
    ):
        bottom = True

    if sum([left, right, top, bottom]) == 2:
        if top and bottom:
            return "|"
        elif left and right:
            return "-"
        elif bottom and right:
            return "F"
        elif bottom and left:
            return "7"
        elif top and right:
            return "L"
        else:
            return "J"
    return "."


def get_cost(grid):
    total_cost = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            base = 0
            if grid[y][x] == "|":
                base = 2
            elif grid[y][x] == "-":
                base = 3
            elif grid[y][x] == "F":
                base = 5
            elif grid[y][x] == "7":
                base = 7
            elif grid[y][x] == "L":
                base = 11
            elif grid[y][x] == "J":
                base = 13
            total_cost += base * (1 + y + x * 1000)
    return total_cost


def part2():
    sys.setrecursionlimit(10**6)
    grid = []
    obstruction_count = 0
    with open("inputs/day9.txt", "r") as file:
        for line in file:
            grid.append(list(line.strip()))
            obstruction_count += line.count("#")

    while True:
        grid_changed = False
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == ".":
                    grid[y][x] = find_replacement(grid, x, y, True)
                    if grid[y][x] != ".":
                        grid_changed = True

        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == ".":
                    grid[y][x] = find_replacement(grid, x, y, False)
                    if grid[y][x] != ".":
                        grid_changed = True

        if not grid_changed:
            break

    adj = build_adjacency(grid)
    start = (0, 0)
    path = [(-1, -1)] * len(adj)
    path[0] = start
    visited = {start}
    for end in adj[start]:
        if hamiltonian_cycle(adj, path, visited, 0, len(path), end):
            break
    else:
        return "No cycle found!"

    build_complete_circuit(grid, path)

    return get_cost(grid)


def get_possible_neigbours(grid, x, y):
    if grid[y][x] == ".":
        return [
            (a, b)
            for (a, b) in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
            if a >= 0
            and a < len(grid[0])
            and b >= 0
            and b < len(grid)
            and grid[b][a] != "#"
        ]
    elif grid[y][x] == "|":
        return [
            (a, b)
            for (a, b) in [(x, y - 1), (x, y + 1)]
            if a >= 0
            and a < len(grid[0])
            and b >= 0
            and b < len(grid)
            and grid[b][a] != "#"
        ]
    elif grid[y][x] == "-":
        return [
            (a, b)
            for (a, b) in [(x - 1, y), (x + 1, y)]
            if a >= 0
            and a < len(grid[0])
            and b >= 0
            and b < len(grid)
            and grid[b][a] != "#"
        ]
    elif grid[y][x] == "F":
        return [
            (a, b)
            for (a, b) in [(x + 1, y), (x, y + 1)]
            if a >= 0
            and a < len(grid[0])
            and b >= 0
            and b < len(grid)
            and grid[b][a] != "#"
        ]
    elif grid[y][x] == "7":
        return [
            (a, b)
            for (a, b) in [(x - 1, y), (x, y + 1)]
            if a >= 0
            and a < len(grid[0])
            and b >= 0
            and b < len(grid)
            and grid[b][a] != "#"
        ]
    elif grid[y][x] == "L":
        return [
            (a, b)
            for (a, b) in [(x + 1, y), (x, y - 1)]
            if a >= 0
            and a < len(grid[0])
            and b >= 0
            and b < len(grid)
            and grid[b][a] != "#"
        ]
    elif grid[y][x] == "J":
        return [
            (a, b)
            for (a, b) in [(x - 1, y), (x, y - 1)]
            if a >= 0
            and a < len(grid[0])
            and b >= 0
            and b < len(grid)
            and grid[b][a] != "#"
        ]


def build_adjacency(grid):
    adj = {}
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != "#":
                adj[(x, y)] = [
                    d
                    for d in get_possible_neigbours(grid, x, y)
                    if (x, y) in get_possible_neigbours(grid, d[0], d[1])
                ]
    return adj


def free_links(adj, cell, visited, head, start, end):
    # The start cell's remaining connection is reserved for `end`.
    return sum(
        1
        for d in adj[cell]
        if d not in visited or d == head or (d == start and cell == end)
    )


def creates_dead_end(adj, cur, head, visited, start, end):
    # Only cells linked to cur lose an option when cur becomes an inner cell of the path.
    for d in adj[cur]:
        if d not in visited and free_links(adj, d, visited, head, start, end) < 2:
            return True
    return False


def candidate_moves(adj, cur, visited, start, end, last_step):
    moves = [d for d in adj[cur] if d not in visited and (d != end or last_step)]
    forced = [d for d in moves if free_links(adj, d, visited, cur, start, end) == 2]
    if len(forced) > 1:
        return []
    return forced or moves


def remaining_connected(adj, visited, head, remaining):
    seen = {head}
    stack = [head]
    reached = 0
    while stack:
        c = stack.pop()
        for d in adj[c]:
            if d not in visited and d not in seen:
                seen.add(d)
                reached += 1
                stack.append(d)
    return reached == remaining


def hamiltonian_cycle(adj, path, visited, pos, n, end):
    print(pos)
    cur = path[pos]
    if pos == n - 1:
        return cur == end

    moves = candidate_moves(adj, cur, visited, path[0], end, pos + 1 == n - 1)

    # Flood-fill only at real choices; forced corridors can't cause exponential blowup.
    if len(moves) > 1 and not remaining_connected(adj, visited, cur, n - pos - 1):
        return False

    for nxt in moves:
        path[pos + 1] = nxt
        visited.add(nxt)
        if not creates_dead_end(
            adj, cur, nxt, visited, path[0], end
        ) and hamiltonian_cycle(adj, path, visited, pos + 1, n, end):
            return True
        path[pos + 1] = (-1, -1)
        visited.remove(nxt)

    return False


def build_complete_circuit(grid, path):
    for i in range(len(path)):
        cx, cy = path[i]
        px, py = path[i - 1]
        nx, ny = path[0 if i == (len(path) - 1) else i + 1]

        if px == nx:
            grid[cy][cx] = "|"
        elif py == ny:
            grid[cy][cx] = "-"
        elif (py > cy and nx > cx) or (px > cx and ny > cy):
            grid[cy][cx] = "F"
        elif (py > cy and nx < cx) or (px < cx and ny > cy):
            grid[cy][cx] = "7"
        elif (py < cy and nx > cx) or (px > cx and ny < cy):
            grid[cy][cx] = "L"
        else:
            grid[cy][cx] = "J"
