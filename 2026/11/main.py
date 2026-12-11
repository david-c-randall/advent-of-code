FILE = "input.txt"
INITIAL_VALUE = 2026

def main():
    print("=========Advent of Code Day 11=========")
    instructions = read_file()
    acc = 2026
    # acc = acc + -1560 if acc < -14537
    forward_index = forward_run(acc, instructions)
    print("Ending Location:", forward_index)
    starting_indices = backward_run(acc, instructions)


def forward_run(acc, instructions):
    for i in instructions:
        # print(acc)
        # print(i)
        words = i.split(" ")
        operator = words[3]
        # print(operator)
        if len(words) > 5:
            comparitor = words[7]
            if comparitor == ">" and acc <= int(words[-1]):
                continue
            if comparitor == "<" and acc >= int(words[-1]):
                continue
        if operator == "-":
            acc = int(words[2]) - acc
            continue
        if operator == "+":
            acc += int(words[4])
        # print(acc)
    return acc



    

def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data
    

main()
