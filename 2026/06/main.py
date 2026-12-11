FILE = "input.txt"
ADJ = {}
SCALERS = [1, 1]
OFFSET = [0, 0]

def main():
    print("=========Advent of Code Day 6=========")
    links = read_file()
    for link in links:
        start, ends = link.split('-')
        for e in ends.split(','):
            add_link(start, e)

    grid = []
    # Find a corner
    corner = None
    edge = []
    for cell in ADJ:
        if len(ADJ[cell]) == 2:
            corner = cell
            edge.append(corner)
            break
    # Find adjacent edges
    flag = True
    while(flag):
        for cell in ADJ:
            if cell in ADJ[edge[-1]] and len(ADJ[cell]) <= 3 and cell not in edge:
                edge.append(cell)
                if len(ADJ[cell]) == 2:
                    flag = False
                    break
    grid.append(edge)
    width = len(edge)

    for i in range(width-1):
        row = []
        for j in range(width):
            for cell in ADJ:
                if cell in ADJ[grid[i][j]] and cell not in sum(grid, []):
                    row.append(cell)
                    break
        grid.append(row)
    print("Center:", grid[width//2][width//2])
    
    c1 = find(grid, '1')
    c2 = find(grid, '2')
    c3 = find(grid, '3')
    c_target = find(grid, '2026')

    official1 = (47, 30)
    official2 = (29, 59)
    official3 = (56, 35)

    scaling = dist(official1, official2) / dist(c1, c2)
    for s in SCALERS:
        s *= scaling

    c_dist = ortho_dist(c1, c2)
    official_dist = ortho_dist(official1, official2)
    

    for i in range(len(SCALERS)):
        if c_dist[i] * SCALERS[i] == -1 * official_dist[i]:
            SCALERS[i] = -1 * SCALERS[i]

    # print("Scaling Degree:", SCALERS)
    for i in range(len(OFFSET)):
        OFFSET[i] = official1[i] - (c1[i] * SCALERS[i])

    # Validate against three given points
    # print("Offset:", OFFSET)
    # print("1:", transform(c1))
    # print("2:", transform(c2))
    # print("3:", transform(c3))
    print("2026 Coords:", transform(c_target))


def dist(c1, c2):
    return ((c1[0]-c2[0])**2 + (c1[1]-c2[1])**2)**.5

def ortho_dist(c1, c2):
    return (c1[0]-c2[0], c1[1]-c2[1])

def transform(c):
    target = [None] * len(c)
    for i in range(len(c)):
        target[i] = c[i] * SCALERS[i] + OFFSET[i]
    return target

def find(grid, val):
    for row in grid:
        if val in row:
            return (grid.index(row), row.index(val))


def add_link(a, b):
    if a not in ADJ:
        ADJ[a] = [b]
    else:
        ADJ[a].append(b)
    if b not in ADJ:
        ADJ[b] = [a]
    else:
        ADJ[b].append(a)


def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data


main()