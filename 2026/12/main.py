FILE = "input.txt"

def main():
    print("=========Advent of Code Day 12=========")
    contents = read_file()
    layouts = parse_contents(contents)
    mundande_distances = {}
    for layout in layouts:
        mundande_distances[layout] = mundane_bfs(layouts[layout]["mundane"])
    distances = mundande_distances
    for _ in range(8 + 1): # Recursion Depth
        new_distances = {}
        for layout in layouts:
            new_distances[layout] = recursive_bfs(layouts[layout]["recursive"], distances)
        distances = new_distances
    print("Steps Required:", distances["T"]["WE"]-1)


def recursive_bfs(l, d):
    distances = {}
    width = len(l)
    cardinals = {
        "N": (width // 2, 0),
        "S": (width // 2, width - 1),
        "E": (width - 1, width // 2),
        "W": (0, width // 2)
    } 
    for dir_start in cardinals:
        for dir_end in cardinals:
            if dir_start == dir_end:
                continue
            if dir_end + dir_start in distances:
                distances[dir_start + dir_end] = distances[dir_end + dir_start]
                continue
            start = cardinals[dir_start]
            end = cardinals[dir_end]
            distances[dir_start + dir_end] = weighted_bfs(l, d, start, end, dir_start, dir_end)
    return distances


def weighted_bfs(l, d, start, end, dir_start, dir_end):
    used = []
    width = len(l)
    q = [{"loc": start, "dist": 0, "entrance": dir_start}]
    while len(q) > 0:
        curr = q.pop(0)
        (x, y) = curr["loc"]
        curr_distances = d[l[y][x]]
        used.append(curr["loc"])
        if (x, y) == end:
            cell_dist = curr_distances[curr["entrance"] + dir_end]
            return curr["dist"] + cell_dist
        for dir in ["N", "S", "E", "W"]:
            new_loc = None
            if dir == "N":
                new_loc = (x, y-1)
            if dir == "S":
                new_loc = (x, y+1)
            if dir == "E":
                new_loc = (x+1, y)
            if dir == "W":
                new_loc = (x-1, y)
            (new_x, new_y) = new_loc
            if new_x >= width or new_y >= width or new_x < 0 or new_y < 0:
                continue
            if new_loc in used:
                continue
            cell_dist = curr_distances[curr["entrance"] + dir]
            if cell_dist == -1:
                continue
            exit = None
            if dir == "N":
                exit = "S"
            if dir == "S":
                exit = "N"
            if dir == "E":
                exit = "W"
            if dir == "W":
                exit = "E"
            q.append({"loc": new_loc, "dist": curr["dist"] + cell_dist, "entrance": exit})
    return -1


def mundane_bfs(l):
    """
    Gets the mundane layout for a room and finds the distances between each pair of exits
    Returns -1 if no path is possible
    """
    distances = {}
    width = len(l)
    cardinals = {
        "N": (width // 2, 0),
        "S": (width // 2, width - 1),
        "E": (width - 1, width // 2),
        "W": (0, width // 2)
    }
    for dir_start in cardinals:
        for dir_end in cardinals:
            if dir_start == dir_end:
                continue
            if dir_end + dir_start in distances:
                distances[dir_start + dir_end] = distances[dir_end + dir_start]
                continue
            start = cardinals[dir_start]
            end = cardinals[dir_end]
            distances[dir_start + dir_end] = bfs(l, start, end)
    return distances


def bfs(l, start, end):
    used = []
    width = len(l)
    q = [{"loc": start, "dist": 1}]
    while len(q) > 0:
        curr = q.pop(0)
        (x, y) = curr["loc"]
        used.append(curr["loc"])
        for new_loc in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if new_loc in used:
                continue
            (new_x, new_y) = new_loc
            if new_x >= width or new_y >= width or new_x < 0 or new_y < 0:
                continue
            new_val = l[new_y][new_x]
            if new_val == '#':
                continue
            if new_loc == end:
                return curr["dist"] + 1
            q.append({"loc": new_loc, "dist": curr["dist"] + 1})
    return -1


def parse_contents(c: list):
    layouts = {}
    rooms = c.split("\n\n\n")
    for r in rooms:
        room_name = r[6]
        sections = r.split("\n\n")[1:]
        parsed_sections = {}
        parsed_sections["recursive"] = sections[0].split("\n")
        parsed_sections["mundane"] = sections[1].split("\n")

        layouts[room_name] = parsed_sections

    return layouts
            

def read_file():
    with open(FILE, 'r') as file:
        data = file.read()
        return data

main()