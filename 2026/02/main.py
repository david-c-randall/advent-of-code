FILE = "input.txt"

def main():
    print("=========Advent of Code Day 2=========")

    moves = read_file()
    standard_travel = standard_distance(moves)
    print("Standard Travel Distance:", standard_travel)
    optimized_travel = optimized_distance(moves)
    print("Optimized Travel Distance:", optimized_travel)


def standard_distance(moves):
    position = 1
    pattern = {"r":1, "o":2, "y":3, "g":4, "b":5, "v":6}
    for move in moves:
        distance = (pattern[move] - position) % 6
        if distance == 0:
            distance = 6
        position += distance

    total_travel = position - 1
    return total_travel

def optimized_distance(moves):
    position = 1
    pattern = {"r":1, "o":2, "y":3, "g":4, "b":5, "v":6}
    for waypoint in "rvbgyo": # waypoints in optimal distance order
        occurances = moves.count(waypoint)
        if occurances == 0:
            continue
        # move up one move normally
        distance = (pattern[waypoint] - position) % 6
        if distance == 0:
            distance = 6
        position += distance

        position += 6 * (occurances - 1) # other moves are trivial

    total_travel = position - 1
    return total_travel


def read_file():
    with open(FILE, 'r') as file:
        data = file.read().strip()
    return data


main()