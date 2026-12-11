FILE = "input.txt"

def main():
    print("=========Advent of Code Day 5=========")
    data = read_file()
    command_text = data.split()
   
    commands = []
    for c in command_text:
        commands.append(parse_command(c))
    
    
    three_press_results = recursive_buttons(commands, depth=3)
    three_press_total = 0
    for r in three_press_results:
        three_press_total += r
    print("Sum of Possible Numbers in 3 Presses:", three_press_total)
    
    all_results = recursive_buttons(commands)
    all_total = 0
    for r in all_results:
        all_total += r
    print("Sum of All Possible Numbers:", all_total)

def recursive_buttons(commands, results=[0], depth=-1):
    if depth == 0:
        return results
    count = len(results)
    new_results = results.copy()
    for r in results:
        for comm in commands:
            result = comm(r)
            if result > 9999:
                continue
            if result not in new_results:
                new_results.append(result)
    if len(new_results) == count:
        return new_results
    return recursive_buttons(commands, results=new_results, depth=depth-1)

def parse_command(comm):
    if comm == "[oct]":
        def func(v):
            total = 0
            power = 0
            while v > 0:
                remainder = v % 8
                total += remainder * 10**power
                v = v // 8
                power += 1
            return int(total)
        return func
    if comm == "[bksp]":
        def func(v):
            return v // 10
        return func
    if comm[1] == '*':
        A = comm[2]
        def func(v):
            return v * int(A)
        return func
    if comm[1] == '/':
        A = comm[2]
        def func(v):
            return v // int(A)
        return func
    if len(comm) == 3:
        A = comm[1]
        def func(v):
            return v * 10 + int(A)
        return func
    if comm[2:4] == "->":
        A = comm[1]
        B = comm[4]
        def func(v):
            string_v = str(v)
            string_v = string_v.replace(A, B)
            return int(string_v)
        return func


def read_file():
    with open(FILE, 'r') as file:
        data = file.read().strip()
        return data

main()