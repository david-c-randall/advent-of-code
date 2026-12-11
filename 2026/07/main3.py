FILE = "input.txt"
from z3 import Real, Solver, sat
s_x = Solver()
s_y = Solver()

def main():
    print("=========Advent of Code Day 7=========")
    instructions = read_file()
    for i in instructions:
        parse_line(s_x, i, 0)
        parse_line(s_y, i, 1)
    if s_x.check() == sat and s_y.check() == sat:
        print("Shovel:", s_x.model()[Real("SHOVEL")], s_y.model()[Real("SHOVEL")])
        print("X:", s_x.model()[Real("X")], s_y.model()[Real("X")])
    else:
        print("oops")


def parse_line(s, line, index):
    words = line.split()
    if words[2] == "at":
        x = Real(words[0])
        value = int(words[-1].split(',')[index])
        s.add(x == value)
        return
    if words[3] == "from":
        start = Real(words[-1])
        end = Real(words[0])
        offset = int(words[2].split(',')[index])
        s.add(start + offset == end)
    if words[2] == "between":
        start = Real(words[-1])
        end = Real(words[-3])
        middle = Real(words[0])
        s.add(start + end == 2 * middle)


def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data


main()