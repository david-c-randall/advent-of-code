import sys
FILE = "input.txt"

sys.setrecursionlimit(20000)

def main():
    print("=========Advent of Code Day 9=========")
    board = read_file()
    # print(board)
    # print_board(board)
    # print(len(board) * len(board[0]))XA

    # y++ -> moving down
    # x++ -> moving right
    while(True):
        start_count = count_empty(board)
        # print(start_count)
        for y in range(len(board)):
            for x in range(len(board[y])):
                cell = board[y][x]
                if cell != ".":
                    continue
                # Check neighbors for requirement
                left = -1 if x==0 else connects_right(board[y][x-1])
                right = -1 if x==len(board[y])-1 else connects_left(board[y][x+1])
                up = -1 if y==0 else connects_down(board[y-1][x])
                down = -1 if y==len(board)-1 else connects_up(board[y+1][x])
                # If two neighbors must connect, do so
                if left == 1 and right == 1: board[y][x] = "-"
                if up == 1 and down == 1: board[y][x] = "|"
                if left == 1 and up == 1: board[y][x] = "J"
                if left == 1 and down == 1: board[y][x] = "7"
                if right == 1 and up == 1: board[y][x] = "L"
                if right == 1 and down == 1: board[y][x] = "F"
                # If two neighbors cannot connect, do the other two
                if left == -1 and right == -1: board[y][x] = "|"
                if up == -1 and down == -1: board[y][x] = "-"
                if left == -1 and up == -1: board[y][x] = "F"
                if left == -1 and down == -1: board[y][x] = "L"
                if right == -1 and up == -1: board[y][x] = "7"
                if right == -1 and down == -1: board[y][x] = "J"
                # Don't run more if you don't have to
                if board[y][x] != ".":
                    continue
                # Literal Death
                # AKA checking for loops
                loop_end = None
                if left == 1:
                    loop_end = follow_loop(x, y, "left", board) 
                if right == 1:
                    loop_end = follow_loop(x, y, "right", board)
                if up == 1:
                    loop_end = follow_loop(x, y, "up", board)
                if down == 1:
                    loop_end = follow_loop(x, y, "down", board)
                if loop_end:
                    if loop_end[0] == x and loop_end[1] == y + 1:
                        down = -1
                    if loop_end[0] == x and loop_end[1] == y - 1:
                        up = -1
                    if loop_end[0] == x + 1 and loop_end[1] == y:
                        right = -1
                    if loop_end[0] == x - 1 and loop_end[1] == y:
                        left = -1
                    # If two neighbors must connect, do so
                    if left == 1 and right == 1: board[y][x] = "-"
                    if up == 1 and down == 1: board[y][x] = "|"
                    if left == 1 and up == 1: board[y][x] = "J"
                    if left == 1 and down == 1: board[y][x] = "7"
                    if right == 1 and up == 1: board[y][x] = "L"
                    if right == 1 and down == 1: board[y][x] = "F"
                    # If two neighbors cannot connect, do the other two
                    if left == -1 and right == -1: board[y][x] = "|"
                    if up == -1 and down == -1: board[y][x] = "-"
                    if left == -1 and up == -1: board[y][x] = "F"
                    if left == -1 and down == -1: board[y][x] = "L"
                    if right == -1 and up == -1: board[y][x] = "7"
                    if right == -1 and down == -1: board[y][x] = "J"
                     
        end_count = count_empty(board)
        if start_count == end_count:
            break
    # print_board(board)  
    # print()
    print("Printing Time:", time_to_print(board))

def connects_up(trace):
    return 1 if trace in ["J", "L", "|"] else 0 if trace == "." else -1

def connects_down(trace):
    return 1 if trace in ["F", "7", "|"] else 0 if trace == "." else -1

def connects_left(trace):
    return 1 if trace in ["7", "J", "-"] else 0 if trace == "." else -1

def connects_right(trace):
    return 1 if trace in ["F", "L", "-"] else 0 if trace == "." else -1

def follow_loop(x, y, dir, board):
    directions = {"left": [-1,0], "right":[1,0], "up": [0,-1], "down":[0,1]}
    x += directions[dir][0]
    y += directions[dir][1]
    new_cell = board[y][x]
    if new_cell == '.':
        return (x,y)
    if connects_up(new_cell) == 1 and dir != "down":
        return follow_loop(x, y, "up", board)
    if connects_down(new_cell) == 1 and dir != "up":
        return follow_loop(x, y, "down", board)
    if connects_left(new_cell) == 1 and dir != "right":
        return follow_loop(x, y, "left", board)
    if connects_right(new_cell) == 1 and dir != "left":
        return follow_loop(x, y, "right", board)
    

def time_to_print(board):
    times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total = 0
    for y in range(len(board)):
        for x in range(len(board[y])):
            cell = board[y][x]
            if cell not in times: continue
            factor = 1 + y + (1000 * x)
            total += times[board[y][x]] * factor
    return total

def count_empty(board):
    count = 0
    for row in board:
        for cell in row:
            if cell == '.': count += 1
    return count

def print_board(board):
    for row in board:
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
