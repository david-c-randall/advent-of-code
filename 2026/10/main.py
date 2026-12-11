FILE = "input.txt"

def main():
    print("=========Advent of Code Day 10=========")
    grids = read_file()
    print(len(grids))
    parts = split_by_newline(grids)
    print(len(parts))
    total_product = 1
    for part in parts:
        part_distance = 0
        mazes = split_by_walls(part)
        print(len(mazes))
        for maze in mazes:
            display(maze)
            dist = bfs(maze)
            print(dist)
            part_distance += dist
        total_product *= part_distance
    print(total_product)
            


def bfs(maze):
    start = find_start(maze)
    print(start)
    # Do BFS on the maze to find the shortest path
    used = [start]
    q = [{"loc": start, "dist": 0}]
    while len(q) > 0:
        curr = q.pop(0)
        (x, y) = curr["loc"]
        for new_loc in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if new_loc in used:
                continue
            new_val = maze[new_loc[1]][new_loc[0]]
            if new_val == '#':
                continue
            if new_val == "S":
                return curr["dist"] + 1
            used.append(new_loc)
            q.append({"loc": new_loc, "dist": curr["dist"] + 1})
    return -1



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
