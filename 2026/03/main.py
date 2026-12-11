FILE = "input.txt"

def main():
    print("=========Advent of Code Day 3=========")
    forest = read_file()

    print("Orthogonal Squares:", count_orthogonal_squares(forest))
    print("All Squares:", count_all_squares(forest))


def count_orthogonal_squares(forest):
    squares = 0
    for y in range(len(forest)):
        for x in range(len(forest[0])):
            if forest[y][x] == '.':
                continue
            distance = 1
            while x + distance < len(forest[0]) and y + distance < len(forest):
                if forest[y+distance][x] == '.' or forest[y][x+distance] == '.' or forest[y+distance][x+distance] == '.':
                    distance += 1
                    continue
                squares += 1
                distance += 1
    return squares


def count_all_squares(forest):
    squares = 0
    for y in range(len(forest)):
        for x in range(len(forest[0])):
            if forest[y][x] == '.':
                continue
            for distance_x in range(1, len(forest[0]) - x):
                for distance_y in range(0, len(forest) - y):
                    if y-distance_x < 0:
                        continue
                    try:
                        if forest[y-distance_x][x+distance_y] == '#' and forest[y-distance_x+distance_y][x+distance_x+distance_y] == '#' and forest[y+distance_y][x+distance_x] == '#':
                            squares += 1
                    except IndexError: # intentional for overflowing
                        continue
    return squares



def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
    return data

main()