import heapq
FILE = "input.txt"

def main():
    print("=========Advent of Code Day 10=========")
    grids = read_file()
    parts = split_by_newline(grids)
    total_product = 1
    for part in parts:
        mazes = split_by_walls(part)
        part_distance = unison_bfs(mazes)
        total_product *= part_distance
        print(part_distance)
    print(total_product)
            


def unison_bfs(mazes):
    starts = []
    distances = []
    for maze in mazes:
        starts.append(find_start(maze))
        # Map out all distances in advance to save time
        d_map = reverse_bfs(maze)
        distances.append(d_map)
    starts = tuple(starts)
    used = set()
    count = 0 # Secondary heuristic to avoid ties
    q = [(0, count, {"loc": starts, "dist": 0})]
    heapq.heapify(q)
    while len(q) > 0:
        curr = heapq.heappop(q)[-1]
        if curr["loc"] in used:
            continue
        used.add(curr["loc"])
        for movement in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            new_locs = []
            curr_distances = []
            all_on_target = True
            for i in range(len(mazes)):
                maze = mazes[i]
                # Update location
                curr_loc = curr["loc"][i]
                potential_loc = (curr_loc[0] + movement[0], curr_loc[1] + movement[1])
                (potential_x, potential_y) = potential_loc
                new_loc = curr_loc if maze[potential_y][potential_x] == '#' else potential_loc
                new_locs.append(new_loc)
                curr_distances.append(distances[i][new_loc])
                if maze[new_loc[1]][new_loc[0]] != 'S':
                    all_on_target = False
            if all_on_target:
                return curr["dist"] + 1
            new_locs = tuple(new_locs)
            count += 1
            heapq.heappush(q, (max(curr_distances) + curr["dist"] + 1, count, {"loc": new_locs, "dist": curr["dist"] + 1}))
    return -1


def reverse_bfs(maze):
    # Do BFS on the maze to find the shortest path
    loc = find_end(maze)
    used = {loc: 0}
    q = [{"loc": loc, "dist": 0}]
    while len(q) > 0:
        curr = q.pop(0)
        (x, y) = curr["loc"]
        for new_loc in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if new_loc in used:
                continue
            new_val = maze[new_loc[1]][new_loc[0]]
            if new_val == '#':
                continue
            used[new_loc] = curr["dist"] + 1
            q.append({"loc": new_loc, "dist": curr["dist"] + 1})
    return used


def split_by_newline(whole):
    parts = []
    curr = []
    for row in whole:
        if len(row) == 0:
            parts.append(curr)
            curr = []
        else:
            curr.append(row)
    if curr:
        parts.append(curr)
    return parts


def split_by_walls(whole):
    parts = []
    indices = []
    for x in range(len(whole[0])):
        indices.append(x)
        # Check for all walls
        for y in range(len(whole)):
            if whole[y][x] != "#":
                indices.pop()
                break
    for i in range(len(indices)-1):
        part = []
        start = indices[i]
        end = indices[i+1]
        for y in range(len(whole)):
            part.append(whole[y][start:end+1 if end < len(whole[0]) -1 else None])
        parts.append(part)
    return parts


def find_start(maze):
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            if maze[y][x] == "@":
                return (x, y)
    return (None, None)


def find_end(maze):
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            if maze[y][x] == "S":
                return (x, y)
    return (None, None)


def display(grid):
    for row in grid:
        for cell in row:
            print(cell, end=" ")
        print()


def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(list(line.strip()))
        return data
    

main()
