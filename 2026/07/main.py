FILE = "input.txt"
used_lines = set()
memo = {}
betweens = {}

def main():
    print("=========Advent of Code Day 7=========")
    instructions = read_file()
    shovel_loc = locate("SHOVEL", instructions)
    print("Shovel Location:", shovel_loc)
    print(betweens)
    print(memo)
    x_loc = locate("X", instructions, verbose=True)
    print("X Location:", x_loc)



def locate(val, instructions, verbose=False):
    if val in memo and memo[val] != [0,0]:
        print("memod")
        return memo[val]
    line = None
    if verbose: print(val, "-> ", end=' ')
    for i in instructions:
        if i.split()[0] == val and i not in used_lines:
            used_lines.add(i)
            line = i
            break
    if not line:
        for i in instructions:
            if i.split()[-1] == val and i not in used_lines:
                used_lines.add(i)
                line = i
                break
    if not line:
        for i in instructions:
            if i.split()[3] == val and i not in used_lines:
                used_lines.add(i)
                line = i
                break
    if verbose: print(line)
    if not line:
        print("failed")
        return [0,0]
    words = line.split()
    if words[3] == val:
        if words[2] == "between":
            end = locate(words[-1], instructions, verbose=verbose)
            middle = locate(words[0], instructions, verbose=verbose)
            betweens[words[0]] = [words[3], words[-1]]
            coords = [x[0] + 2 * (x[1] - x[0]) for x in zip(end, middle)]
            memo[val] = coords
            return coords
    if words[-1] == val:
        if words[3] == "from":
            start = locate(words[0], instructions, verbose=verbose)
            offset = [-1 * int(x) for x in words[2].split(',')]
            coords = [sum(x) for x in zip(start, offset)]
            memo[val] = coords
            return coords
        if words[2] == "between":
            start = locate(words[3], instructions, verbose=verbose)
            middle = locate(words[0], instructions, verbose=verbose)
            betweens[words[0]] = [words[3], words[-1]]
            coords = [x[0] + 2 * (x[1] - x[0]) for x in zip(start, middle)]
            memo[val] = coords
            return coords
    if words[0] == val:
        if words[2] == "at":
            coords = [int(x) for x in words[-1].split(',')]
            memo[val] = coords
            return coords
        if words[2] == "between":
            start = locate(words[3], instructions, verbose=verbose)
            end = locate(words[5], instructions, verbose=verbose)
            betweens[words[0]] = [words[3], words[-1]]
            coords = [int(sum(x)/2) for x in zip(start, end)]
            memo[val] = coords
            return coords
        if words[3] == "from":
            start = locate(words[-1], instructions, verbose=verbose)
            offset = [int(x) for x in words[2].split(',')]
            coords = [sum(x) for x in zip(start, offset)]
            memo[val] = coords
            return coords
        


def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data


main()